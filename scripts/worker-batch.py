#!/usr/bin/env python3
"""Run fast, unattended worker setup and evidence retrieval over SSH.

This script handles pods that the operator has already provisioned. It never
creates, stops, or deletes pods. For each worker it:

1. rejects hosts without mounted cgroup v2 before uploading anything;
2. uploads the clean code archive, tree manifest, fast bootstrap, and pinned
   canonical native library and ABI manifest;
3. runs the fast bootstrap (no per-worker CUDA rebuild);
4. runs qualification and configured validation smokes;
5. runs the configured slots with a pod-lifetime deadline;
6. archives and retrieves evidence, verifies its SHA-256, and writes a summary.

The Runpod lifecycle stays with the operator or MCP tool until Satyrn Evals
provides a pod controller. Record the printed pod ids for termination.

Config JSON schema (paths are local unless noted):
{
  "evidence_root": "/abs/path/to/localpowers-evidence/block-name",
  "ssh": {"identity": "/abs/path/id_rsa", "known_hosts": "/abs/path/known_hosts"},
  "bundle": {
    "code_archive": "/abs/path/code.tgz",
    "code_archive_sha256": "<optional expected>",
    "tree_manifest": "/abs/path/tree-manifest.json",
    "setup_script": "/abs/path/scripts/worker-setup-fast.sh",
    "canonical_lib": "/abs/path/libds4.so.gz",
    "canonical_abi": "/abs/path/libds4.abi.json",
    "lib_sha256": "<raw lib sha256>",
    "abi_sha256": "<abi sha256>",
    "host_profile_sha256": "<expected remote>",
    "model_profile_sha256": "<expected remote>"
  },
  "qualify_cases": ["agentclinic-medium-r2-feature-easy"],
  "validation": {"case": "lpe7-case", "arm": "validation", "agent": "satyrn-agent-pax",
                 "tool_allowlist": "read_file,write_file,edit_file,shell",
                 "prompt_limit": 1, "request_limit": 40, "timeout_seconds": 300},
  "agent": "satyrn-agent-pax",
  "tool_allowlist": "read_file,write_file,edit_file,shell",
  "max_pod_hours": 2.0,
  "workers": [
    {"id": "W1", "pod_id": "pod-id", "host": "1.2.3.4", "port": 22022,
     "created_at": "2026-12-30T04:00:00Z", "evidence": "worker-1",
     "slots": [{"id": "F1", "case": "case-id", "arm": "arm label",
                "require_verification": false, "acceptance_goal": false,
                "timeout_seconds": 1200, "env": {}}]}
  ]
}

Set a worker's "slots" to [] to run setup, qualification, and the
validation smoke only, then archive evidence without running a counted slot.
"""

from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import shlex
import shutil
import subprocess
import threading
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from datetime import UTC, datetime, timedelta
from pathlib import Path
from typing import cast

REMOTE_DIR = "/tmp/satyrn-worker"  # noqa: S108 - fixed remote worker directory
EVALS_DIR = "/root/m01/satyrn/satyrn-evals/.worktrees/integration-agentclinic"
PRINT_LOCK = threading.Lock()
MIN_SLOT_SECONDS = 5


@dataclass(frozen=True)
class SshConfig:
    identity: Path
    known_hosts: Path


@dataclass(frozen=True)
class BundleConfig:
    code_archive: Path
    code_archive_sha256: str | None
    tree_manifest: Path
    setup_script: Path
    canonical_lib: Path
    canonical_abi: Path
    lib_sha256: str
    abi_sha256: str
    host_profile_sha256: str | None
    model_profile_sha256: str | None


@dataclass(frozen=True)
class ValidationConfig:
    case: str
    arm: str
    agent: str
    tool_allowlist: str
    prompt_limit: int = 1
    request_limit: int = 40
    timeout_seconds: int = 300


@dataclass(frozen=True)
class SlotConfig:
    id: str
    case: str
    arm: str
    require_verification: bool = False
    acceptance_goal: bool = False
    timeout_seconds: int = 1200
    env: tuple[tuple[str, str], ...] = ()


@dataclass(frozen=True)
class WorkerConfig:
    id: str
    pod_id: str
    host: str
    port: int
    created_at: datetime
    evidence: str
    slots: tuple[SlotConfig, ...]


@dataclass(frozen=True)
class BatchConfig:
    evidence_root: Path
    ssh: SshConfig
    bundle: BundleConfig
    qualify_cases: tuple[str, ...]
    validation: ValidationConfig
    agent: str
    tool_allowlist: str
    max_pod_hours: float
    workers: tuple[WorkerConfig, ...]


def _mapping(value: object, label: str) -> dict[str, object]:
    if not isinstance(value, dict):
        raise SystemExit(f"config: {label} must be an object")
    return cast("dict[str, object]", value)


def _string(raw: dict[str, object], key: str, label: str) -> str:
    value = raw.get(key)
    if not isinstance(value, str) or not value:
        raise SystemExit(f"config: {label}.{key} must be a non-empty string")
    return value


def _bool(raw: dict[str, object], key: str, label: str) -> bool:
    value = raw.get(key, False)
    if not isinstance(value, bool):
        raise SystemExit(f"config: {label}.{key} must be a boolean")
    return value


def _optional_positive_int(
    raw: dict[str, object], key: str, label: str, *, default: int
) -> int:
    value = raw.get(key)
    if value is None:
        return default
    if isinstance(value, bool) or not isinstance(value, int) or value < 1:
        raise SystemExit(f"config: {label}.{key} must be a positive integer")
    return value


def _optional_string(raw: dict[str, object], key: str, label: str) -> str | None:
    value = raw.get(key)
    if value is None:
        return None
    if not isinstance(value, str) or not value:
        raise SystemExit(f"config: {label}.{key} must be null or a non-empty string")
    return value


def _path(raw: dict[str, object], key: str, label: str) -> Path:
    return Path(_string(raw, key, label)).expanduser().resolve()


def _strings(raw: dict[str, object], key: str, label: str) -> tuple[str, ...]:
    value = raw.get(key)
    if (
        not isinstance(value, list)
        or not value
        or not all(isinstance(item, str) and item for item in value)
    ):
        raise SystemExit(f"config: {label}.{key} must be a non-empty string list")
    return tuple(cast("list[str]", value))


def _slot_env(raw: dict[str, object], label: str) -> tuple[tuple[str, str], ...]:
    value = raw.get("env", {})
    if not isinstance(value, dict):
        raise SystemExit(f"config: {label}.env must be an object")
    env: list[tuple[str, str]] = []
    for key, item in value.items():
        if not isinstance(key, str) or not key.isidentifier():
            raise SystemExit(
                f"config: {label}.env keys must be environment identifiers"
            )
        if not isinstance(item, str):
            raise SystemExit(f"config: {label}.env.{key} must be a string")
        env.append((key, item))
    return tuple(sorted(env))


def _parse_time(value: str) -> datetime:
    return datetime.fromisoformat(value)


def load_config(path: Path) -> BatchConfig:
    raw = _mapping(json.loads(path.read_text()), "root")
    ssh_raw = _mapping(raw.get("ssh"), "ssh")
    bundle_raw = _mapping(raw.get("bundle"), "bundle")
    validation_raw = _mapping(raw.get("validation"), "validation")
    max_pod_hours = raw.get("max_pod_hours", 2.0)
    if not isinstance(max_pod_hours, (int, float)) or isinstance(max_pod_hours, bool):
        raise SystemExit("config: max_pod_hours must be a number")
    workers_raw = raw.get("workers")
    if not isinstance(workers_raw, list) or not workers_raw:
        raise SystemExit("config: workers must be a non-empty list")
    workers: list[WorkerConfig] = []
    for index, item in enumerate(workers_raw):
        worker_raw = _mapping(item, f"workers[{index}]")
        slots_raw = worker_raw.get("slots")
        if not isinstance(slots_raw, list):
            raise SystemExit(f"config: workers[{index}].slots must be a list")
        slots: list[SlotConfig] = []
        for slot_index, slot_item in enumerate(slots_raw):
            slot_raw = _mapping(slot_item, f"workers[{index}].slots[{slot_index}]")
            slots.append(
                SlotConfig(
                    id=_string(slot_raw, "id", f"workers[{index}].slots[{slot_index}]"),
                    case=_string(
                        slot_raw, "case", f"workers[{index}].slots[{slot_index}]"
                    ),
                    arm=_string(
                        slot_raw, "arm", f"workers[{index}].slots[{slot_index}]"
                    ),
                    require_verification=_bool(
                        slot_raw,
                        "require_verification",
                        f"workers[{index}].slots[{slot_index}]",
                    ),
                    acceptance_goal=_bool(
                        slot_raw,
                        "acceptance_goal",
                        f"workers[{index}].slots[{slot_index}]",
                    ),
                    timeout_seconds=_optional_positive_int(
                        slot_raw,
                        "timeout_seconds",
                        f"workers[{index}].slots[{slot_index}]",
                        default=1200,
                    ),
                    env=_slot_env(
                        slot_raw,
                        f"workers[{index}].slots[{slot_index}]",
                    ),
                )
            )
        port = worker_raw.get("port")
        if not isinstance(port, int) or isinstance(port, bool) or port < 1:
            raise SystemExit(f"config: workers[{index}].port must be an integer")
        workers.append(
            WorkerConfig(
                id=_string(worker_raw, "id", f"workers[{index}]"),
                pod_id=_string(worker_raw, "pod_id", f"workers[{index}]"),
                host=_string(worker_raw, "host", f"workers[{index}]"),
                port=port,
                created_at=_parse_time(
                    _string(worker_raw, "created_at", f"workers[{index}]")
                ),
                evidence=_string(worker_raw, "evidence", f"workers[{index}]"),
                slots=tuple(slots),
            )
        )
    return BatchConfig(
        evidence_root=_path(raw, "evidence_root", "root"),
        ssh=SshConfig(
            identity=_path(ssh_raw, "identity", "ssh"),
            known_hosts=_path(ssh_raw, "known_hosts", "ssh"),
        ),
        bundle=BundleConfig(
            code_archive=_path(bundle_raw, "code_archive", "bundle"),
            code_archive_sha256=_optional_string(
                bundle_raw, "code_archive_sha256", "bundle"
            ),
            tree_manifest=_path(bundle_raw, "tree_manifest", "bundle"),
            setup_script=_path(bundle_raw, "setup_script", "bundle"),
            canonical_lib=_path(bundle_raw, "canonical_lib", "bundle"),
            canonical_abi=_path(bundle_raw, "canonical_abi", "bundle"),
            lib_sha256=_string(bundle_raw, "lib_sha256", "bundle"),
            abi_sha256=_string(bundle_raw, "abi_sha256", "bundle"),
            host_profile_sha256=_optional_string(
                bundle_raw, "host_profile_sha256", "bundle"
            ),
            model_profile_sha256=_optional_string(
                bundle_raw, "model_profile_sha256", "bundle"
            ),
        ),
        qualify_cases=_strings(raw, "qualify_cases", "root"),
        validation=ValidationConfig(
            case=_string(validation_raw, "case", "validation"),
            arm=_string(validation_raw, "arm", "validation"),
            agent=_string(validation_raw, "agent", "validation"),
            tool_allowlist=_string(validation_raw, "tool_allowlist", "validation"),
            prompt_limit=_optional_positive_int(
                validation_raw, "prompt_limit", "validation", default=1
            ),
            request_limit=_optional_positive_int(
                validation_raw, "request_limit", "validation", default=40
            ),
            timeout_seconds=_optional_positive_int(
                validation_raw, "timeout_seconds", "validation", default=300
            ),
        ),
        agent=_string(raw, "agent", "root"),
        tool_allowlist=_string(raw, "tool_allowlist", "root"),
        max_pod_hours=float(max_pod_hours),
        workers=tuple(workers),
    )


def _sha256(path: Path, *, decompress: bool = False) -> str:
    digest = hashlib.sha256()
    if decompress:
        with gzip.open(path, "rb") as stream:
            for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                digest.update(chunk)
    else:
        with path.open("rb") as stream:
            for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                digest.update(chunk)
    return digest.hexdigest()


def verify_bundle(bundle: BundleConfig) -> None:
    paths = (
        bundle.code_archive,
        bundle.tree_manifest,
        bundle.setup_script,
        bundle.canonical_lib,
        bundle.canonical_abi,
    )
    for path in paths:
        if not path.is_file():
            raise SystemExit(f"bundle file not found: {path}")
    if bundle.code_archive_sha256:
        actual = _sha256(bundle.code_archive)
        if actual != bundle.code_archive_sha256:
            raise SystemExit(f"code archive hash mismatch: {actual}")
    lib_actual = _sha256(
        bundle.canonical_lib, decompress=bundle.canonical_lib.suffix == ".gz"
    )
    if lib_actual != bundle.lib_sha256:
        raise SystemExit(f"canonical library hash mismatch: {lib_actual}")
    abi_actual = _sha256(
        bundle.canonical_abi, decompress=bundle.canonical_abi.suffix == ".gz"
    )
    if abi_actual != bundle.abi_sha256:
        raise SystemExit(f"canonical ABI hash mismatch: {abi_actual}")


def _executable(name: str) -> str:
    path = shutil.which(name)
    if path is None:
        raise SystemExit(f"required executable not found: {name}")
    return path


def _ssh_options(cfg: BatchConfig, worker: WorkerConfig) -> list[str]:
    return [
        "-i",
        str(cfg.ssh.identity),
        "-o",
        "BatchMode=yes",
        "-o",
        "StrictHostKeyChecking=no",
        "-o",
        f"UserKnownHostsFile={cfg.ssh.known_hosts}",
        "-o",
        "ConnectTimeout=8",
        "-p",
        str(worker.port),
    ]


def _run(
    args: list[str], *, timeout: float | None = None
) -> subprocess.CompletedProcess[str]:
    try:
        return subprocess.run(  # noqa: S603 - fixed local paths and trusted config
            args,
            capture_output=True,
            text=True,
            timeout=timeout,
            check=False,
        )
    except subprocess.TimeoutExpired as error:
        return subprocess.CompletedProcess(
            args,
            124,
            error.stdout if isinstance(error.stdout, str) else "",
            f"local timeout after {timeout}s: {error.stderr or ''}",
        )


def _ssh(
    cfg: BatchConfig,
    worker: WorkerConfig,
    command: str,
    *,
    timeout: float | None = None,
) -> subprocess.CompletedProcess[str]:
    return _run(
        [
            _executable("ssh"),
            *_ssh_options(cfg, worker),
            f"root@{worker.host}",
            command,
        ],
        timeout=timeout,
    )


def _scp(
    cfg: BatchConfig, worker: WorkerConfig, local: Path, remote: str
) -> subprocess.CompletedProcess[str]:
    return _run(
        [
            _executable("scp"),
            "-i",
            str(cfg.ssh.identity),
            "-o",
            "BatchMode=yes",
            "-o",
            "StrictHostKeyChecking=no",
            "-o",
            f"UserKnownHostsFile={cfg.ssh.known_hosts}",
            "-o",
            "ConnectTimeout=8",
            "-P",
            str(worker.port),
            str(local),
            f"root@{worker.host}:{remote}",
        ]
    )


def _log(log_path: Path, lines: list[str], message: str) -> None:
    lines.append(message)
    with log_path.open("a", encoding="utf-8") as stream:
        stream.write(message + "\n")


def _summary(  # noqa: PLR0913
    cfg: BatchConfig,
    worker: WorkerConfig,
    status: str,
    *,
    setup_rc: int | None = None,
    qualify: list[dict[str, object]] | None = None,
    validation: dict[str, object] | None = None,
    slots: list[dict[str, object]] | None = None,
    archive: dict[str, object] | None = None,
    error: str | None = None,
) -> dict[str, object]:
    return {
        "worker": worker.id,
        "pod_id": worker.pod_id,
        "host": worker.host,
        "port": worker.port,
        "created_at": worker.created_at.isoformat(),
        "evidence": worker.evidence,
        "evidence_root": str(cfg.evidence_root / worker.evidence),
        "status": status,
        "setup_rc": setup_rc,
        "qualify": qualify or [],
        "validation": validation,
        "slots": slots or [],
        "archive": archive,
        "error": error,
        "terminated": False,
    }


def _upload_inputs(
    cfg: BatchConfig, worker: WorkerConfig, log_path: Path, lines: list[str]
) -> tuple[bool, str]:
    prepare = _ssh(cfg, worker, f"mkdir -p {shlex.quote(REMOTE_DIR)}")
    if prepare.returncode != 0:
        return False, f"remote mkdir failed: {prepare.stderr.strip()}"
    bundle = cfg.bundle
    lib_remote = (
        f"{REMOTE_DIR}/libds4.so.gz"
        if bundle.canonical_lib.suffix == ".gz"
        else f"{REMOTE_DIR}/libds4.so"
    )
    abi_remote = (
        f"{REMOTE_DIR}/libds4.abi.json.gz"
        if bundle.canonical_abi.suffix == ".gz"
        else f"{REMOTE_DIR}/libds4.abi.json"
    )
    uploads = (
        (bundle.code_archive, f"{REMOTE_DIR}/code.tgz"),
        (bundle.tree_manifest, f"{REMOTE_DIR}/tree-manifest.json"),
        (bundle.setup_script, f"{REMOTE_DIR}/worker-setup-fast.sh"),
        (bundle.canonical_lib, lib_remote),
        (bundle.canonical_abi, abi_remote),
    )
    for local, remote in uploads:
        result = _scp(cfg, worker, local, remote)
        _log(
            log_path,
            lines,
            f"upload {local.name} -> {remote}: rc={result.returncode}",
        )
        if result.returncode != 0:
            return False, f"upload failed for {local.name}: {result.stderr.strip()}"
    return True, f"{lib_remote} {abi_remote}"


def _run_worker(  # noqa: C901, PLR0911, PLR0912, PLR0915
    cfg: BatchConfig, worker: WorkerConfig
) -> dict[str, object]:
    evidence_dir = cfg.evidence_root / worker.evidence
    if evidence_dir.exists():
        raise SystemExit(f"evidence directory already exists: {evidence_dir}")
    evidence_dir.mkdir(parents=True)
    log_path = evidence_dir / "worker-run.log"
    lines: list[str] = []
    try:
        preflight = _ssh(
            cfg,
            worker,
            "hostname; cat /proc/self/cgroup; mount | grep cgroup2 || true",
        )
        _log(
            log_path,
            lines,
            f"preflight rc={preflight.returncode}:\n{preflight.stdout}{preflight.stderr}",
        )
        if preflight.returncode != 0 or "type cgroup2" not in preflight.stdout:
            _log(log_path, lines, "rejected: host does not expose cgroup v2")
            return _summary(
                cfg, worker, "rejected_cgroup_v2", error="cgroup v2 not mounted"
            )
        hostname = (
            preflight.stdout.splitlines()[0].strip() if preflight.stdout else "unknown"
        )
        _log(log_path, lines, f"accepted host {hostname}")
        uploaded, detail = _upload_inputs(cfg, worker, log_path, lines)
        if not uploaded:
            return _summary(cfg, worker, "upload_failed", error=detail)
        lib_remote, abi_remote = detail.split()
        bundle = cfg.bundle
        env = {
            "SATYRN_CODE_ARCHIVE": f"{REMOTE_DIR}/code.tgz",
            "SATYRN_TREE_MANIFEST": f"{REMOTE_DIR}/tree-manifest.json",
            "SATYRN_CANONICAL_LIB": lib_remote,
            "SATYRN_CANONICAL_ABI": abi_remote,
            "SATYRN_EXPECTED_LIB_SHA256": bundle.lib_sha256,
            "SATYRN_EXPECTED_ABI_SHA256": bundle.abi_sha256,
        }
        if bundle.code_archive_sha256:
            env["SATYRN_EXPECTED_CODE_ARCHIVE_SHA256"] = bundle.code_archive_sha256
        if bundle.host_profile_sha256:
            env["SATYRN_EXPECTED_HOST_PROFILE_SHA256"] = bundle.host_profile_sha256
        if bundle.model_profile_sha256:
            env["SATYRN_EXPECTED_MODEL_PROFILE_SHA256"] = bundle.model_profile_sha256
        setup_command = " ".join(
            f"{key}={shlex.quote(value)}" for key, value in env.items()
        )
        setup_command += f" bash {REMOTE_DIR}/worker-setup-fast.sh"
        setup = _ssh(cfg, worker, setup_command, timeout=1800)
        (evidence_dir / "setup.out").write_text(setup.stdout, encoding="utf-8")
        if setup.stderr:
            (evidence_dir / "setup.err").write_text(setup.stderr, encoding="utf-8")
        _log(log_path, lines, f"setup rc={setup.returncode}")
        if setup.returncode != 0:
            return _summary(cfg, worker, "setup_failed", setup_rc=setup.returncode)
        qualify: list[dict[str, object]] = []
        for case_id in cfg.qualify_cases:
            command = (
                f"cd {EVALS_DIR} && uv run --frozen satyrn-evals qualify "
                f"--case {shlex.quote(case_id)} "
                "--host-profile /root/m01/host-profile.json"
            )
            result = _ssh(cfg, worker, command, timeout=300)
            (evidence_dir / f"qualify-{case_id}.log").write_text(
                result.stdout + result.stderr, encoding="utf-8"
            )
            qualify.append({"case": case_id, "rc": result.returncode})
            _log(log_path, lines, f"qualify {case_id} rc={result.returncode}")
            if result.returncode != 0:
                return _summary(
                    cfg,
                    worker,
                    "qualification_failed",
                    setup_rc=setup.returncode,
                    qualify=qualify,
                )
        validation_cmd = cfg.validation
        validation_options = (
            f"--prompt-limit {validation_cmd.prompt_limit} "
            f"--request-limit {validation_cmd.request_limit} "
            f"--timeout-seconds {validation_cmd.timeout_seconds} "
        )
        validation_remote_timeout = validation_cmd.timeout_seconds + 240
        validation_command = (
            f"rm -rf /root/m01/validate-fast && cd {EVALS_DIR} && "
            f"timeout {validation_remote_timeout} uv run --frozen satyrn-evals run "
            f"--case {shlex.quote(validation_cmd.case)} --provider nono "
            f"--agent {shlex.quote(validation_cmd.agent)} "
            f"--arm {shlex.quote(validation_cmd.arm)} "
            f"--tool-allowlist {shlex.quote(validation_cmd.tool_allowlist)} "
            f"{validation_options}"
            "--host-profile /root/m01/host-profile.json "
            "--model-profile /root/m01/model-profile.json "
            "--run-root /root/m01/validate-fast"
        )
        validation_result = _ssh(
            cfg, worker, validation_command, timeout=validation_remote_timeout + 60
        )
        (evidence_dir / "validation.out").write_text(
            validation_result.stdout + validation_result.stderr, encoding="utf-8"
        )
        validation_summary = {
            "case": validation_cmd.case,
            "prompt_limit": validation_cmd.prompt_limit,
            "request_limit": validation_cmd.request_limit,
            "timeout_seconds": validation_cmd.timeout_seconds,
            "rc": validation_result.returncode,
        }
        _log(log_path, lines, f"validation rc={validation_result.returncode}")
        if validation_result.returncode != 0:
            return _summary(
                cfg,
                worker,
                "validation_failed",
                setup_rc=setup.returncode,
                qualify=qualify,
                validation=validation_summary,
            )
        slot_summaries: list[dict[str, object]] = []
        deadline = (
            worker.created_at
            + timedelta(hours=cfg.max_pod_hours)
            - timedelta(seconds=180)
        )
        for slot in worker.slots:
            remaining = int((deadline - datetime.now(UTC)).total_seconds())
            if remaining <= MIN_SLOT_SECONDS:
                slot_summaries.append(
                    {"slot": slot.id, "rc": 124, "remaining": remaining}
                )
                _log(log_path, lines, f"slot {slot.id} skipped: deadline reached")
                continue
            gate_flags = ""
            if slot.require_verification:
                gate_flags += " --require-verification"
            if slot.acceptance_goal:
                gate_flags += " --acceptance-goal"
            env_prefix = "".join(
                f"export {key}={shlex.quote(value)}; " for key, value in slot.env
            )
            slot_command = (
                f"{env_prefix}"
                f"rm -rf /root/transfer/{shlex.quote(slot.id)}; mkdir -p /root/transfer; "
                f"cd {EVALS_DIR} && timeout {remaining} uv run --frozen satyrn-evals run "
                f"--case {shlex.quote(slot.case)} --provider nono "
                f"--agent {shlex.quote(cfg.agent)} "
                f"--arm {shlex.quote(slot.arm)} "
                f"--tool-allowlist {shlex.quote(cfg.tool_allowlist)}"
                f"{gate_flags} "
                f"--timeout-seconds {slot.timeout_seconds} "
                "--host-profile /root/m01/host-profile.json "
                "--model-profile /root/m01/model-profile.json "
                f"--run-root /root/transfer/{shlex.quote(slot.id)}"
            )
            result = _ssh(cfg, worker, slot_command, timeout=remaining + 120)
            (evidence_dir / f"slot-{slot.id}.out").write_text(
                result.stdout + result.stderr, encoding="utf-8"
            )
            slot_summaries.append(
                {"slot": slot.id, "case": slot.case, "rc": result.returncode}
            )
            _log(log_path, lines, f"slot {slot.id} rc={result.returncode}")
        archive_command = (
            "cd /root && mkdir -p /root/transfer && tar "
            "--exclude='m01/satyrn' --exclude='m01/grader-venv' "
            "--exclude='m01/ds4cuda' --exclude='*.kv' --exclude='*/.venv' "
            "--exclude='*/scratch' --exclude='*/agent-venv' --exclude='*/.ds4' "
            "--exclude='*/__pycache__' --exclude='*/.cache' "
            f"-czf {REMOTE_DIR}/evidence.tgz m01 transfer"
        )
        archive_result = _ssh(cfg, worker, archive_command, timeout=300)
        _log(log_path, lines, f"archive rc={archive_result.returncode}")
        if archive_result.returncode != 0:
            return _summary(
                cfg,
                worker,
                "archive_failed",
                setup_rc=setup.returncode,
                qualify=qualify,
                validation=validation_summary,
                slots=slot_summaries,
                error=archive_result.stderr.strip(),
            )
        local_archive = evidence_dir / "archive.tgz"
        fetch = _fetch(cfg, worker, f"{REMOTE_DIR}/evidence.tgz", local_archive)
        _log(log_path, lines, f"fetch archive rc={fetch.returncode}")
        if fetch.returncode != 0:
            return _summary(
                cfg,
                worker,
                "fetch_failed",
                setup_rc=setup.returncode,
                qualify=qualify,
                validation=validation_summary,
                slots=slot_summaries,
                error=fetch.stderr.strip(),
            )
        archive_sha = _sha256(local_archive)
        archive_summary = {"path": str(local_archive), "sha256": archive_sha}
        return _summary(
            cfg,
            worker,
            "completed",
            setup_rc=setup.returncode,
            qualify=qualify,
            validation=validation_summary,
            slots=slot_summaries,
            archive=archive_summary,
        )
    except Exception as error:  # noqa: BLE001 - keep a per-worker record
        _log(log_path, lines, f"unexpected error: {error}")
        return _summary(cfg, worker, "error", error=str(error))


def _fetch(
    cfg: BatchConfig, worker: WorkerConfig, remote: str, local: Path
) -> subprocess.CompletedProcess[str]:
    return _run(
        [
            _executable("scp"),
            "-i",
            str(cfg.ssh.identity),
            "-o",
            "BatchMode=yes",
            "-o",
            "StrictHostKeyChecking=no",
            "-o",
            f"UserKnownHostsFile={cfg.ssh.known_hosts}",
            "-o",
            "ConnectTimeout=8",
            "-P",
            str(worker.port),
            f"root@{worker.host}:{remote}",
            str(local),
        ]
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, required=True)
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--sequential", action="store_true")
    parser.add_argument("--worker", action="append", dest="worker_ids")
    args = parser.parse_args()
    cfg = load_config(args.config)
    verify_bundle(cfg.bundle)
    workers = list(cfg.workers)
    if args.worker_ids:
        selected = set(cast("list[str]", args.worker_ids))
        workers = [worker for worker in workers if worker.id in selected]
        missing = selected - {worker.id for worker in workers}
        if missing:
            raise SystemExit(f"unknown worker ids: {sorted(missing)}")
    if args.dry_run:
        for worker in workers:
            print(
                json.dumps(
                    {
                        "worker": worker.id,
                        "pod_id": worker.pod_id,
                        "host": worker.host,
                        "port": worker.port,
                        "evidence": str(cfg.evidence_root / worker.evidence),
                        "slots": [slot.id for slot in worker.slots],
                        "action": "preflight cgroup v2, upload, fast setup, validate, slots, archive",
                    },
                    sort_keys=True,
                )
            )
        return 0
    cfg.evidence_root.mkdir(parents=True, exist_ok=True)
    if args.sequential or len(workers) == 1:
        results = [_run_worker(cfg, worker) for worker in workers]
    else:
        with ThreadPoolExecutor(max_workers=len(workers)) as pool:
            results = list(pool.map(lambda worker: _run_worker(cfg, worker), workers))
    for result in results:
        evidence_name = result.get("evidence")
        if isinstance(evidence_name, str):
            worker_summary = cfg.evidence_root / evidence_name / "worker-summary.json"
            if worker_summary.parent.is_dir():
                worker_summary.write_text(
                    json.dumps(result, indent=2, sort_keys=True) + "\n"
                )
    summary_path = cfg.evidence_root / "worker-batch-summary.json"
    summary_path.write_text(json.dumps(results, indent=2, sort_keys=True) + "\n")
    for result in results:
        print(
            f"{result['worker']} status={result['status']} "
            f"pod={result['pod_id']} terminate_after_evidence=true"
        )
    print(f"summary={summary_path}")
    return 0 if all(result["status"] == "completed" for result in results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
