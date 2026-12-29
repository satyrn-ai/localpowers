"""Prove the fixed-slot runner keeps identity, order, and resume state."""

from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path
from typing import cast

import pytest

from localpowers.identity import design_digest
from localpowers.runner import run_plan
from reporting_fixtures import (
    PROFILE_BYTES,
    expected_identity,
)


def _command(script: Path, *arguments: str) -> list[str]:
    return [sys.executable, str(script), *arguments]


def _write_helpers(tmp_path: Path) -> tuple[Path, Path, Path]:
    log = tmp_path / "commands.log"
    preflight = tmp_path / "preflight.py"
    preflight.write_text(
        "import json, sys\n"
        "open(sys.argv[1], 'a').write('preflight ' + sys.argv[2] + '\\n')\n"
        "print(open(sys.argv[3]).read())\n",
        encoding="utf-8",
    )
    run = tmp_path / "run.py"
    run.write_text(
        "import hashlib, json, pathlib, sys\n"
        "log, result_path, identity_path, instruction_path, status, mechanical, exit_code, mismatch = sys.argv[1:]\n"
        "open(log, 'a').write('run ' + result_path + '\\n')\n"
        "identity = json.loads(pathlib.Path(identity_path).read_text())\n"
        "result = pathlib.Path(result_path)\n"
        "result.parent.mkdir(parents=True, exist_ok=True)\n"
        "pathlib.Path(instruction_path).write_text('instruction\\n')\n"
        "profile_bytes = __PROFILE_BYTES__\n"
        "(result.parent / 'model-profile.json').write_bytes(profile_bytes)\n"
        "evidence = {\n"
        "  'native_library_sha256': identity['native_library_sha256'],\n"
        "  'installed_sources_sha256': identity['installed_sources_sha256'],\n"
        "}\n"
        "(result.parent / 'identity-evidence.json').write_text(json.dumps(evidence))\n"
        "checks = {'c1': {'status': 'passed', 'exit_code': 0}}\n"
        "check_status = 'passed'\n"
        "if status == 'failed':\n"
        "    checks = {'c1': {'status': 'failed', 'exit_code': 1}}\n"
        "    check_status = 'failed'\n"
        "sampling = dict(identity['sampling'])\n"
        "tools = identity['effective_tools']\n"
        "weights = identity['weights_sha256']\n"
        "case_sha = identity['case_sha256']\n"
        "host = identity['host_profile_sha256']\n"
        "profile_sha = identity['model_profile_sha256']\n"
        "command_sha = identity['command_sha256']\n"
        "inputs_sha = identity['inputs_sha256']\n"
        "native_sha = identity['native_library_sha256']\n"
        "sources_sha = identity['installed_sources_sha256']\n"
        "if mismatch == 'case_sha256':\n"
        "    case_sha = 'b' * 64\n"
        "elif mismatch == 'weights_sha256':\n"
        "    weights = 'b' * 64\n"
        "elif mismatch == 'host_profile_sha256':\n"
        "    host = 'b' * 64\n"
        "elif mismatch == 'model_profile_sha256':\n"
        "    profile_sha = 'b' * 64\n"
        "elif mismatch == 'native_library_sha256':\n"
        "    native_sha = 'b' * 64\n"
        "elif mismatch == 'installed_sources_sha256':\n"
        "    sources_sha = 'b' * 64\n"
        "elif mismatch == 'sampling':\n"
        "    sampling['seed'] = 2\n"
        "elif mismatch == 'effective_tools':\n"
        "    tools = ['read_file']\n"
        "elif mismatch == 'command_sha256':\n"
        "    command_sha = 'b' * 64\n"
        "elif mismatch == 'inputs_sha256':\n"
        "    inputs_sha = 'b' * 64\n"
        "elif mismatch == 'instruction':\n"
        "    pathlib.Path(instruction_path).write_text('other\\n')\n"
        "record = {\n"
        "  'schema_version': 5, 'case': identity['case'], 'case_sha256': case_sha,\n"
        "  'run_id': result.parent.name, 'status': status,\n"
        "  'mechanical_status': mechanical, 'check_status': check_status,\n"
        "  'model': identity['model'], 'model_sha256': weights,\n"
        "  'agent': identity['agent'], 'agent_exit_code': int(exit_code),\n"
        "  'checks': checks, 'layout': {'created': [], 'modified': [], 'out_of_layout': []},\n"
        "  'sandbox': {\n"
        "    'host_profile_sha256': host, 'model_profile_sha256': profile_sha,\n"
        "  },\n"
        "  'timing': {'duration_seconds': 1.0},\n"
        "  'metrics': {'trace': 'measured', 'followups': 0,\n"
        "              'tokens': {'input': 1, 'output': 1, 'total': 2},\n"
        "              'compactions': {'count': 0},\n"
        "              'turns': 1, 'tool_calls': 1, 'failed_tool_calls': 0},\n"
        "  'configuration': {\n"
        "    'arm': identity['arm'], 'command_sha256': command_sha,\n"
        "    'inputs_sha256': inputs_sha, 'effective_sha256': identity['effective_sha256'],\n"
        "    'runtime': {'model_profile': sampling, 'tool_allowlist': tools},\n"
        "  },\n"
        "}\n"
        "evidence = {\n"
        "  'native_library_sha256': native_sha,\n"
        "  'installed_sources_sha256': sources_sha,\n"
        "}\n"
        "(result.parent / 'identity-evidence.json').write_text(json.dumps(evidence))\n"
        "(result.parent / 'result.json').write_text(json.dumps(record) + '\\n')\n"
        "print(json.dumps(str(result)))\n"
        "raise SystemExit(int(exit_code))\n".replace(
            "__PROFILE_BYTES__", repr(PROFILE_BYTES)
        ),
        encoding="utf-8",
    )
    return log, preflight, run


def _slot(
    tmp_path: Path,
    preflight: Path,
    run: Path,
    number: int,
    arm: str,
    *,
    status: str = "passed",
    mechanical: str = "valid",
    exit_code: int = 0,
    mismatch: str = "-",
    identity_mutation: dict[str, object] | None = None,
) -> dict[str, object]:
    identity = expected_identity(arm=arm)
    if identity_mutation is not None:
        identity.update(identity_mutation)
    identity_path = tmp_path / f"identity-{number}.json"
    identity_path.write_text(json.dumps(identity) + "\n", encoding="utf-8")
    result_path = tmp_path / "runs" / f"slot-{number}" / "result.json"
    return {
        "slot": number,
        "arm": arm,
        "worker": "worker-1",
        "preflight": _command(
            preflight, str(tmp_path / "commands.log"), arm, str(identity_path)
        ),
        "run": _command(
            run,
            str(tmp_path / "commands.log"),
            str(result_path),
            str(identity_path),
            str(result_path.with_name("instruction.md")),
            status,
            mechanical,
            str(exit_code),
            mismatch or "-",
        ),
    }


def _plan(tmp_path: Path, slots: list[dict[str, object]]) -> dict[str, object]:
    return {
        "block_id": "e04-test-block",
        "working_directory": str(tmp_path),
        "slots": slots,
    }


def test_runner_runs_in_order_and_resumes_only_unstarted_slots(tmp_path: Path) -> None:
    log, preflight, run = _write_helpers(tmp_path)
    plan = _plan(
        tmp_path,
        [
            _slot(tmp_path, preflight, run, 1, "A"),
            _slot(tmp_path, preflight, run, 2, "B"),
        ],
    )

    first = run_plan(plan, tmp_path / "state", timeout_seconds=10)
    second = run_plan(plan, tmp_path / "state", timeout_seconds=10)

    assert first["halted"] is False
    assert [
        slot["status"] for slot in cast("list[dict[str, object]]", first["slots"])
    ] == [
        "completed",
        "completed",
    ]
    assert [
        slot["status"] for slot in cast("list[dict[str, object]]", second["slots"])
    ] == [
        "skipped_started",
        "skipped_started",
    ]
    assert log.read_text().count("\n") == 4
    freeze = json.loads(
        (tmp_path / "state" / "e04-test-block" / "design-freeze.json").read_text()
    )
    assert freeze["design_sha256"] == design_digest(plan)
    assert freeze["schema_version"] == 1
    assert freeze["frozen_at"]
    assert (tmp_path / "state" / "e04-test-block" / "slot-001.json").is_file()
    assert (tmp_path / "state" / "e04-test-block" / "slot-002.json").is_file()


def test_runner_preserves_an_invalid_result_and_continues(tmp_path: Path) -> None:
    log, preflight, run = _write_helpers(tmp_path)
    plan = _plan(
        tmp_path,
        [
            _slot(
                tmp_path,
                preflight,
                run,
                1,
                "A",
                status="agent_failed",
                mechanical="invalid",
                exit_code=1,
            ),
            _slot(tmp_path, preflight, run, 2, "B"),
        ],
    )

    summary = run_plan(plan, tmp_path / "state", timeout_seconds=10)

    assert summary["halted"] is False
    slots = cast("list[dict[str, object]]", summary["slots"])
    assert slots[0]["mechanical_status"] == "invalid"
    assert slots[0]["outcome"] == "agent_failed"
    assert slots[1]["status"] == "completed"
    assert log.read_text().count("\n") == 4


def test_runner_halts_on_identity_mismatch_and_does_not_rerun_started_slot(
    tmp_path: Path,
) -> None:
    log, preflight, run = _write_helpers(tmp_path)
    plan = _plan(
        tmp_path,
        [
            _slot(tmp_path, preflight, run, 1, "A"),
            _slot(tmp_path, preflight, run, 2, "B", mismatch="case_sha256"),
            _slot(tmp_path, preflight, run, 3, "C"),
        ],
    )

    first = run_plan(plan, tmp_path / "state", timeout_seconds=10)
    second = run_plan(plan, tmp_path / "state", timeout_seconds=10)

    assert first["halted"] is True
    slots = cast("list[dict[str, object]]", first["slots"])
    assert [slot["status"] for slot in slots] == [
        "completed",
        "configuration_mismatch",
    ]
    assert any(
        "case_sha256 mismatch" in error
        for error in cast("list[str]", slots[1]["errors"])
    )
    assert second["halted"] is False
    assert [
        slot["status"] for slot in cast("list[dict[str, object]]", second["slots"])
    ] == [
        "skipped_started",
        "skipped_started",
        "completed",
    ]
    assert log.read_text().count("\n") == 6


@pytest.mark.parametrize(
    ("mismatch", "expected_message"),
    [
        ("weights_sha256", "weights_sha256 mismatch"),
        ("host_profile_sha256", "host_profile_sha256 mismatch"),
        ("model_profile_sha256", "model_profile_sha256 mismatch"),
        ("native_library_sha256", "native_library_sha256 mismatch"),
        ("installed_sources_sha256", "installed_sources_sha256 mismatch"),
        ("sampling", "seed mismatch"),
        ("effective_tools", "effective_tools mismatch"),
        ("command_sha256", "command_sha256 mismatch"),
        ("inputs_sha256", "inputs_sha256 mismatch"),
        ("instruction", "instruction artifact hash mismatch"),
    ],
)
def test_runner_halts_on_observed_identity_mismatch(
    tmp_path: Path, mismatch: str, expected_message: str
) -> None:
    log, preflight, run = _write_helpers(tmp_path)
    plan = _plan(
        tmp_path,
        [_slot(tmp_path, preflight, run, 1, "A", mismatch=mismatch)],
    )

    summary = run_plan(plan, tmp_path / "state", timeout_seconds=10)

    assert summary["halted"] is True
    slots = cast("list[dict[str, object]]", summary["slots"])
    assert slots[0]["status"] == "configuration_mismatch"
    errors = cast("list[str]", slots[0]["errors"])
    assert any(expected_message in error for error in errors), errors
    assert log.read_text().count("\n") == 2


def test_runner_preflight_failure_does_not_mark_the_slot_started(
    tmp_path: Path,
) -> None:
    log, preflight, run = _write_helpers(tmp_path)
    slot = _slot(tmp_path, preflight, run, 1, "A")
    slot["preflight"] = [sys.executable, "-c", "raise SystemExit(2)"]
    plan = _plan(tmp_path, [slot])

    summary = run_plan(plan, tmp_path / "state", timeout_seconds=10)

    assert summary["halted"] is True
    assert not (tmp_path / "state" / "e04-test-block" / "slot-001.json").exists()
    assert not log.exists() or log.read_text() == ""


def test_runner_preflight_fails_when_required_identity_evidence_is_missing(
    tmp_path: Path,
) -> None:
    _log, preflight, run = _write_helpers(tmp_path)
    identity = expected_identity(arm="A")
    del identity["host_profile_sha256"]
    identity_path = tmp_path / "identity-1.json"
    identity_path.write_text(json.dumps(identity) + "\n", encoding="utf-8")
    result_path = tmp_path / "runs" / "slot-1" / "result.json"
    slot: dict[str, object] = {
        "slot": 1,
        "arm": "A",
        "preflight": _command(
            preflight, str(tmp_path / "commands.log"), "A", str(identity_path)
        ),
        "run": _command(
            run,
            str(tmp_path / "commands.log"),
            str(result_path),
            str(identity_path),
            str(result_path.with_name("instruction.md")),
            "passed",
            "valid",
            "0",
            "-",
        ),
    }
    plan = _plan(tmp_path, [slot])

    summary = run_plan(plan, tmp_path / "state", timeout_seconds=10)

    assert summary["halted"] is True
    assert not (tmp_path / "state" / "e04-test-block" / "slot-001.json").exists()
    assert "host_profile_sha256" in cast("str", summary["halt_reason"])


def test_runner_refuses_a_changed_design_digest(tmp_path: Path) -> None:
    log, preflight, run = _write_helpers(tmp_path)
    plan = _plan(tmp_path, [_slot(tmp_path, preflight, run, 1, "A")])
    run_plan(plan, tmp_path / "state", timeout_seconds=10)
    changed = _plan(
        tmp_path,
        [_slot(tmp_path, preflight, run, 1, "A") | {"arm": "A2"}],
    )

    with pytest.raises(ValueError, match="design digest changed"):
        run_plan(changed, tmp_path / "state", timeout_seconds=10)
    assert log.read_text().count("\n") == 2


def test_runner_requires_a_dated_exception_when_the_freeze_is_absent(
    tmp_path: Path,
) -> None:
    _log, preflight, run = _write_helpers(tmp_path)
    plan = _plan(
        tmp_path,
        [
            _slot(tmp_path, preflight, run, 1, "A"),
            _slot(tmp_path, preflight, run, 2, "B"),
        ],
    )
    first = run_plan(plan, tmp_path / "state", timeout_seconds=10)
    assert first["halted"] is False
    freeze = tmp_path / "state" / "e04-test-block" / "design-freeze.json"
    freeze.unlink()

    with pytest.raises(ValueError, match="proof_exception"):
        run_plan(plan, tmp_path / "state", timeout_seconds=10)

    dated = {
        **plan,
        "proof_exception": {
            "date": "2026-12-30",
            "reason": "The original freeze file did not survive the host copy.",
        },
    }
    summary = run_plan(dated, tmp_path / "state", timeout_seconds=10)

    assert summary["halted"] is False
    recorded = json.loads(freeze.read_text())
    assert recorded["exception"] == dated["proof_exception"]
    assert recorded["date"] == "2026-12-30"


def test_runner_design_digest_ignores_working_directory_and_exception(
    tmp_path: Path,
) -> None:
    plan = _plan(tmp_path, [{"slot": 1, "arm": "A", "run": ["run"]}])
    changed = {
        **plan,
        "working_directory": str(tmp_path / "other"),
        "proof_exception": {
            "date": "2026-12-30",
            "reason": "Proof was unavailable.",
        },
    }
    assert design_digest(plan) == design_digest(changed)
    assert hashlib.sha256(
        json.dumps(
            {"block_id": "e04-test-block", "slots": plan["slots"]},
            sort_keys=True,
            separators=(",", ":"),
        ).encode()
    ).hexdigest() == design_digest(plan)
