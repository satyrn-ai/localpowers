"""Small fixtures for public record and reporting CLI tests."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import cast

CASE_A = "agentclinic-workshop-01-complaints-board"
CASE_B = "agentclinic-workshop-01-complaints-board-lpe7"
CASE_SHA_A = "a" * 64
CASE_SHA_B = "b" * 64
INSTRUCTION_BYTES = b"instruction\n"
INSTRUCTION_SHA = hashlib.sha256(INSTRUCTION_BYTES).hexdigest()
MODEL_ID = "satyrn-local/ternary-bonsai-2-9b"
WEIGHTS_SHA = "7" * 64
HOST_SHA = "8" * 64
NATIVE_SHA = "9" * 64
SOURCES_SHA = "a" * 64
COMMAND_SHA = "c" * 64
INPUTS_SHA = "d" * 64
EFFECTIVE_SHA = "e" * 64
AGENT = {
    "name": "satyrn-agent",
    "version": "0.1.0",
    "model": MODEL_ID,
    "reasoning": "off",
}
SAMPLING = {
    "context_window": 20480,
    "max_output_tokens": 4096,
    "seed": 1,
    "temperature": 0.0,
    "top_p": 1.0,
    "top_k": 0,
    "min_p": 0.0,
    "presence_penalty": 0.0,
    "thinking": "off",
}
MODEL_PROFILE = {
    "schema_version": 1,
    "model": {
        "id": "ternary-bonsai-2-9b",
        "path": "/absolute/path/to/model.gguf",
        "sha256": WEIGHTS_SHA,
        **SAMPLING,
    },
}
PROFILE_BYTES = (
    json.dumps(MODEL_PROFILE, sort_keys=True, separators=(",", ":")) + "\n"
).encode()
PROFILE_SHA = hashlib.sha256(PROFILE_BYTES).hexdigest()


def check_ids(total: int = 13) -> list[str]:
    return [
        f"grader_tests/test_phase2_complaints.py::test_check_{index:03d}"
        for index in range(1, total + 1)
    ]


def contract_digest(ids: list[str]) -> str:
    payload = json.dumps(sorted(ids), separators=(",", ":")).encode()
    return hashlib.sha256(payload).hexdigest()


def expected_identity(
    *,
    case: str = CASE_A,
    case_sha256: str = CASE_SHA_A,
    arm: str = "arm-1",
    sampling: dict[str, object] | None = None,
    **overrides: object,
) -> dict[str, object]:
    identity: dict[str, object] = {
        "case": case,
        "case_sha256": case_sha256,
        "instruction_sha256": INSTRUCTION_SHA,
        "arm": arm,
        "command_sha256": COMMAND_SHA,
        "inputs_sha256": INPUTS_SHA,
        "effective_sha256": EFFECTIVE_SHA,
        "model": MODEL_ID,
        "agent": dict(AGENT),
        "weights_sha256": WEIGHTS_SHA,
        "host_profile_sha256": HOST_SHA,
        "model_profile_sha256": PROFILE_SHA,
        "native_library_sha256": NATIVE_SHA,
        "installed_sources_sha256": SOURCES_SHA,
        "effective_tools": ["read_file", "write_file"],
        "sampling": dict(SAMPLING) if sampling is None else dict(sampling),
    }
    identity.update(overrides)
    if "model_sha256" in identity and "weights_sha256" not in overrides:
        identity["weights_sha256"] = identity["model_sha256"]
    return identity


def _checks(total: int, passed: int) -> dict[str, dict[str, object]]:
    result: dict[str, dict[str, object]] = {}
    for index, check_id in enumerate(check_ids(total)):
        status = "passed" if index < passed else "failed"
        result[check_id] = {
            "status": status,
            "exit_code": 0 if status == "passed" else 1,
        }
    return result


def write_trial(
    run_root: Path,
    run_id: str,
    *,
    identity: dict[str, object] | None = None,
    arm: str = "arm-1",
    case: str = CASE_A,
    case_sha256: str = CASE_SHA_A,
    checks_total: int = 13,
    checks_passed: int = 13,
    mechanical: str = "valid",
    status: str = "passed",
    tokens_total: int = 1000,
    turns: int = 10,
    tool_calls: int = 20,
    failed_tool_calls: int = 1,
    followups: int | str | None = 0,
    compactions: int | str = 0,
    duration: float = 60.0,
    observed_arm: str | None = None,
    observed_command_sha: str | None = None,
    observed_inputs_sha: str | None = None,
    observed_effective_sha: str | None = None,
    observed_weights_sha: str | None = None,
    observed_host_sha: str | None = None,
    observed_model_profile_sha: str | None = None,
    observed_native_sha: str | None = None,
    observed_sources_sha: str | None = None,
    observed_tools: object = ...,
    observed_sampling: dict[str, object] | None = None,
    instruction_bytes: bytes | None = INSTRUCTION_BYTES,
    profile_bytes: bytes | None = PROFILE_BYTES,
    error: dict[str, object] | None = None,
    record_overrides: dict[str, object] | None = None,
    check_ids_override: list[str] | None = None,
) -> tuple[Path, dict[str, object]]:
    expected = (
        expected_identity(case=case, case_sha256=case_sha256, arm=arm)
        if identity is None
        else identity
    )
    trial_dir = run_root / "runs" / run_id
    trial_dir.mkdir(parents=True, exist_ok=True)
    ids = check_ids_override or check_ids(checks_total)
    checks = {
        check_id: {
            "status": "passed" if index < checks_passed else "failed",
            "exit_code": 0 if index < checks_passed else 1,
        }
        for index, check_id in enumerate(ids)
    }
    if not checks:
        check_status = "incomplete"
    elif all(value["status"] == "passed" for value in checks.values()):
        check_status = "passed"
    else:
        check_status = "failed"
    tools = (
        cast("list[str]", expected.get("effective_tools"))
        if observed_tools is ...
        else observed_tools
    )
    sampling = (
        cast("dict[str, object]", expected.get("sampling"))
        if observed_sampling is None
        else observed_sampling
    )
    metrics: dict[str, object] = {
        "trace": "measured",
        "turns": turns,
        "tool_calls": tool_calls,
        "failed_tool_calls": failed_tool_calls,
        "tokens": {
            "input": tokens_total * 2 // 3,
            "output": tokens_total - tokens_total * 2 // 3,
            "total": tokens_total,
        },
        "tokens_per_second": "missing",
        "budget": "missing",
        "compactions": {
            "count": compactions,
            "exercised": isinstance(compactions, int) and compactions > 0,
        },
        "capability_ids": ["local_workspace", "Shell", "DS4Shell"],
    }
    if followups is not None:
        metrics["followups"] = followups
    record: dict[str, object] = {
        "schema_version": 5,
        "case": case,
        "case_sha256": case_sha256,
        "engine": "pydantic-evals",
        "run_id": run_id,
        "status": status,
        "mechanical_status": mechanical,
        "check_status": check_status,
        "agent": dict(cast("dict[str, object]", expected.get("agent"))),
        "model": expected.get("model"),
        "model_sha256": (
            expected.get("weights_sha256")
            if observed_weights_sha is None
            else observed_weights_sha
        ),
        "agent_exit_code": 0 if mechanical == "valid" else 1,
        "checks": checks,
        "layout": {"created": [], "modified": [], "out_of_layout": []},
        "sandbox": {
            "provider": "nono",
            "package_revision": "0.16.0",
            "inference_package_revision": (
                "b9190+b64739ea393b3c9d07cc9907e0a611f707838051"
            ),
            "agent_profile_sha256": "1" * 64,
            "verifier_profile_sha256": "2" * 64,
            "inference_profile_sha256": "3" * 64,
            "host_profile_sha256": (
                expected.get("host_profile_sha256")
                if observed_host_sha is None
                else observed_host_sha
            ),
            "model_profile_sha256": (
                expected.get("model_profile_sha256")
                if observed_model_profile_sha is None
                else observed_model_profile_sha
            ),
            "platform": "Linux",
            "architecture": "x86_64",
            "hardware": {
                "requested": True,
                "qualified": True,
                "offload_evidence": "cuda; test GPU; offload full",
            },
            "preflight": {"qualified": True, "capabilities": ["cuda"]},
            "cleanup": {"complete": True, "error": None},
        },
        "artifacts": {
            "root": f"runs/{run_id}",
            "trace": "agent.trace.jsonl",
            "stderr": "agent.stderr.log",
            "grader": "grader.json",
            "model_profile": "model-profile.json",
        },
        "timing": {
            "started_at": "2026-12-30T00:00:00+00:00",
            "finished_at": "2026-12-30T00:01:00+00:00",
            "duration_seconds": duration,
        },
        "metrics": metrics,
        "configuration": {
            "arm": arm if observed_arm is None else observed_arm,
            "command_sha256": (
                expected.get("command_sha256")
                if observed_command_sha is None
                else observed_command_sha
            ),
            "inputs_sha256": (
                expected.get("inputs_sha256")
                if observed_inputs_sha is None
                else observed_inputs_sha
            ),
            "effective_sha256": (
                expected.get("effective_sha256")
                if observed_effective_sha is None
                else observed_effective_sha
            ),
            "runtime": {
                "remediations": "minimum",
                "context_files": False,
                "skills": False,
                "skill_paths": [],
                "extension_paths": [],
                "tool_allowlist": tools,
                "model_profile": sampling,
            },
        },
    }
    if error is not None:
        record["error"] = error
    if record_overrides is not None:
        record.update(record_overrides)
    if instruction_bytes is not None:
        (trial_dir / "instruction.md").write_bytes(instruction_bytes)
    if profile_bytes is not None:
        (trial_dir / "model-profile.json").write_bytes(profile_bytes)
    evidence = {
        "native_library_sha256": (
            expected.get("native_library_sha256")
            if observed_native_sha is None
            else observed_native_sha
        ),
        "installed_sources_sha256": (
            expected.get("installed_sources_sha256")
            if observed_sources_sha is None
            else observed_sources_sha
        ),
    }
    (trial_dir / "identity-evidence.json").write_text(
        json.dumps(evidence) + "\n", encoding="utf-8"
    )
    (trial_dir / "result.json").write_text(
        json.dumps(record, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    return trial_dir / "result.json", record


def make_slot(
    number: int,
    arm: str,
    *,
    run_id: str | None = None,
    case: str = CASE_A,
    case_sha256: str = CASE_SHA_A,
    lesson: str | None = "LPE1",
    variant: str | None = "C",
    comparison: str | None = None,
    qualified_task: str | None = "task-a",
    grading_contract: str | None = None,
    checks_total: int = 13,
    expected: dict[str, object] | None = None,
    mechanisms: list[dict[str, object]] | None = None,
    worker: str = "worker-1",
    **extra: object,
) -> dict[str, object]:
    identity = (
        expected_identity(case=case, case_sha256=case_sha256, arm=arm)
        if expected is None
        else expected
    )
    run_command = ["satyrn-evals", "run", "--case", case]
    if mechanisms is not None:
        run_command.append("--completion-followups")
    slot: dict[str, object] = {
        "slot": number,
        "arm": arm,
        "run": run_command,
        "worker": worker,
        "expected": identity,
    }
    if lesson is not None:
        slot["lesson"] = lesson
    if variant is not None:
        slot["variant"] = variant
    if comparison is not None:
        slot["comparison"] = comparison
    if qualified_task is not None:
        slot["qualified_task"] = qualified_task
    slot["grading_contract"] = (
        contract_digest(check_ids(checks_total))
        if grading_contract is None
        else grading_contract
    )
    if run_id is not None:
        slot["run_id"] = run_id
    if mechanisms is not None:
        slot["mechanisms"] = mechanisms
    slot.update(extra)
    return slot


def make_plan(
    block_id: str,
    slots: list[dict[str, object]],
    *,
    comparisons: list[dict[str, object]] | None = None,
    **extra: object,
) -> dict[str, object]:
    plan: dict[str, object] = {"block_id": block_id, "slots": slots}
    if comparisons is not None:
        plan["comparisons"] = comparisons
    plan.update(extra)
    return plan


def write_plan(directory: Path, worker: str, plan: dict[str, object]) -> Path:
    path = directory / f"plan-worker-{worker}.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(plan) + "\n", encoding="utf-8")
    return path
