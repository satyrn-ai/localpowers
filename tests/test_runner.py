"""Prove the fixed-slot runner keeps identity, order, and resume state."""

from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path
from typing import cast

from localpowers.runner import run_plan


def _identity(arm: str) -> dict[str, object]:
    return {
        "case": "alpha",
        "case_sha256": "a" * 64,
        "instruction_sha256": hashlib.sha256(b"instruction\n").hexdigest(),
        "arm": arm,
        "command_sha256": "c" * 64,
        "inputs_sha256": "d" * 64,
        "model": "model-id",
        "agent": {
            "name": "agent-name",
            "version": "0.1.0",
            "model": "model-id",
            "reasoning": "off",
        },
    }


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
        "import json, pathlib, sys\n"
        "log, result_path, identity_path, instruction_path, status, mechanical, exit_code, mismatch = sys.argv[1:]\n"
        "open(log, 'a').write('run ' + result_path + '\\n')\n"
        "identity = json.loads(pathlib.Path(identity_path).read_text())\n"
        "result = pathlib.Path(result_path)\n"
        "result.parent.mkdir(parents=True, exist_ok=True)\n"
        "pathlib.Path(instruction_path).write_text('instruction\\n')\n"
        "record = {\n"
        "  'case': identity['case'],\n"
        "  'case_sha256': 'b' * 64 if mismatch == '1' else identity['case_sha256'],\n"
        "  'status': status,\n"
        "  'mechanical_status': mechanical,\n"
        "  'model': identity['model'],\n"
        "  'agent': identity['agent'],\n"
        "  'configuration': {\n"
        "    'arm': identity['arm'],\n"
        "    'command_sha256': identity['command_sha256'],\n"
        "    'inputs_sha256': identity['inputs_sha256'],\n"
        "  },\n"
        "}\n"
        "result.write_text(json.dumps(record) + '\\n')\n"
        "print(json.dumps(str(result)))\n"
        "raise SystemExit(int(exit_code))\n",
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
    mismatch: bool = False,
) -> dict[str, object]:
    identity_path = tmp_path / f"identity-{number}.json"
    identity_path.write_text(json.dumps(_identity(arm)) + "\n", encoding="utf-8")
    result_path = tmp_path / "runs" / f"slot-{number}" / "result.json"
    return {
        "slot": number,
        "arm": arm,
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
            "1" if mismatch else "0",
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
            _slot(tmp_path, preflight, run, 2, "B", mismatch=True),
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
    assert "case_sha256 mismatch" in cast("list[str]", slots[1]["errors"])
    assert second["halted"] is False
    assert [
        slot["status"] for slot in cast("list[dict[str, object]]", second["slots"])
    ] == [
        "skipped_started",
        "skipped_started",
        "completed",
    ]
    assert log.read_text().count("\n") == 6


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
