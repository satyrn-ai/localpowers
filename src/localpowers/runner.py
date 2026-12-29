"""Run fixed-order evaluation slots with preflight identity checks."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
from datetime import UTC, datetime
from pathlib import Path
from typing import TYPE_CHECKING, cast

if TYPE_CHECKING:
    from collections.abc import Sequence

_BLOCK_ID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*$")


def _object(value: object) -> dict[str, object] | None:
    return cast("dict[str, object]", value) if isinstance(value, dict) else None


def _text(value: object) -> str | None:
    return value if isinstance(value, str) else None


def _now() -> str:
    return datetime.now(UTC).isoformat()


def _write_json(path: Path, value: dict[str, object]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(
        json.dumps(value, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    temporary.replace(path)


def _run_command(
    argv: Sequence[str], cwd: Path, timeout: int | None
) -> subprocess.CompletedProcess[str]:
    if not argv or any(not item for item in argv):
        raise ValueError("A slot command must be a non-empty list of strings")
    return subprocess.run(  # noqa: S603 - the plan owns the command list
        list(argv),
        cwd=cwd,
        capture_output=True,
        text=True,
        timeout=timeout,
        check=False,
    )


def _preflight(
    slot: dict[str, object], cwd: Path, timeout: int | None
) -> dict[str, object]:
    command = slot.get("preflight")
    if not isinstance(command, list) or not all(
        isinstance(item, str) for item in command
    ):
        raise ValueError("Slot preflight must be a list of strings")
    completed = _run_command(cast("list[str]", command), cwd, timeout)
    if completed.returncode != 0:
        message = completed.stderr.strip() or completed.stdout.strip() or "no output"
        raise RuntimeError(
            f"preflight failed with exit {completed.returncode}: {message}"
        )
    raw = completed.stdout.strip()
    if not raw:
        raise RuntimeError("preflight returned no identity")
    try:
        parsed = json.loads(raw)
    except json.JSONDecodeError as error:
        raise RuntimeError(f"preflight returned invalid JSON: {error}") from error
    identity = _object(parsed)
    if identity is None:
        raise RuntimeError("preflight identity must be a JSON object")
    return identity


def _result_path(stdout: str) -> Path:
    lines = [line.strip() for line in stdout.splitlines() if line.strip()]
    if not lines:
        raise RuntimeError("run command printed no record path")
    try:
        decoded = json.loads(lines[-1])
    except json.JSONDecodeError as error:
        raise RuntimeError(
            f"run command printed invalid record path JSON: {error}"
        ) from error
    path = _text(decoded)
    if path is None or path == "":
        raise RuntimeError("run command did not print a record path")
    return Path(path)


def _identity_errors(
    record: dict[str, object],
    result_path: Path,
    expected: dict[str, object],
) -> list[str]:
    errors: list[str] = []
    expected_case = _text(expected.get("case"))
    if expected_case is not None and _text(record.get("case")) != expected_case:
        errors.append("case id mismatch")
    for key in ("case_sha256",):
        expected_value = _text(expected.get(key))
        if expected_value is not None and _text(record.get(key)) != expected_value:
            errors.append(f"{key} mismatch")
    configuration = _object(record.get("configuration")) or {}
    for key in ("command_sha256", "inputs_sha256"):
        expected_value = _text(expected.get(key))
        if (
            expected_value is not None
            and _text(configuration.get(key)) != expected_value
        ):
            errors.append(f"{key} mismatch")
    expected_arm = _text(expected.get("arm"))
    if expected_arm is not None and _text(configuration.get("arm")) != expected_arm:
        errors.append("arm mismatch")
    expected_agent = _object(expected.get("agent")) or {}
    agent = _object(record.get("agent")) or {}
    for key in ("name", "version", "model", "reasoning"):
        expected_value = _text(expected_agent.get(key))
        if expected_value is not None and _text(agent.get(key)) != expected_value:
            errors.append(f"agent {key} mismatch")
    expected_model = _text(expected.get("model"))
    if expected_model is not None and _text(record.get("model")) != expected_model:
        errors.append("model mismatch")
    expected_instruction = _text(expected.get("instruction_sha256"))
    instruction = result_path.parent / "instruction.md"
    if expected_instruction is not None:
        if not instruction.is_file():
            errors.append("instruction artifact missing")
        elif (
            hashlib.sha256(instruction.read_bytes()).hexdigest() != expected_instruction
        ):
            errors.append("instruction artifact hash mismatch")
    return errors


def _slot_plan(plan: dict[str, object]) -> tuple[str, list[dict[str, object]], Path]:
    block_id = _text(plan.get("block_id"))
    if block_id is None or _BLOCK_ID.fullmatch(block_id) is None:
        raise ValueError("Plan block_id must be a safe non-empty identifier")
    raw_slots = plan.get("slots")
    if not isinstance(raw_slots, list) or not raw_slots:
        raise ValueError("Plan slots must be a non-empty list")
    slots: list[dict[str, object]] = []
    seen: set[int] = set()
    for raw in raw_slots:
        slot = _object(raw)
        if slot is None:
            raise ValueError("Each slot must be an object")
        number = slot.get("slot")
        if isinstance(number, bool) or not isinstance(number, int) or number < 1:
            raise ValueError("Each slot needs a positive integer slot number")
        if number in seen:
            raise ValueError(f"Duplicate slot number: {number}")
        seen.add(number)
        arm = _text(slot.get("arm"))
        if arm is None or not arm.strip():
            raise ValueError(f"Slot {number} needs a non-empty arm")
        run_command = slot.get("run")
        if not isinstance(run_command, list) or not all(
            isinstance(item, str) and item for item in run_command
        ):
            raise ValueError(f"Slot {number} needs a run command list")
        slots.append(slot)
    working = plan.get("working_directory")
    if working is None:
        cwd = Path.cwd()
    elif isinstance(working, str) and working:
        cwd = Path(working).expanduser().resolve()
    else:
        raise ValueError("working_directory must be a non-empty path")
    return block_id, slots, cwd


def run_plan(
    plan: dict[str, object],
    state_dir: Path,
    *,
    timeout_seconds: int | None = None,
) -> dict[str, object]:
    """Run all unstarted slots in order and write durable per-slot state."""
    block_id, slots, cwd = _slot_plan(plan)
    state_dir.mkdir(parents=True, exist_ok=True)
    block_state = state_dir / block_id
    block_state.mkdir(parents=True, exist_ok=True)
    outcomes: list[dict[str, object]] = []
    halted = False
    halt_reason: str | None = None
    for slot in slots:
        number = cast("int", slot["slot"])
        arm = cast("str", slot.get("arm"))
        state_path = block_state / f"slot-{number:03d}.json"
        if state_path.exists():
            prior = _object(json.loads(state_path.read_text(encoding="utf-8"))) or {}
            outcomes.append(
                {
                    "slot": number,
                    "arm": arm,
                    "status": "skipped_started",
                    "prior_status": _text(prior.get("status")),
                }
            )
            continue
        state: dict[str, object] | None = None
        try:
            expected = _preflight(slot, cwd, timeout_seconds)
            state = {
                "block_id": block_id,
                "slot": number,
                "arm": arm,
                "status": "started",
                "expected": expected,
                "started_at": _now(),
            }
            _write_json(state_path, state)
            completed = _run_command(
                cast("list[str]", slot["run"]), cwd, timeout_seconds
            )
            result_path = _result_path(completed.stdout)
            record = json.loads(result_path.read_text(encoding="utf-8"))
        except Exception as error:  # noqa: BLE001 - record every slot fault
            if state is not None:
                state.update(
                    {
                        "status": "runner_error",
                        "error": str(error),
                        "finished_at": _now(),
                    }
                )
                _write_json(state_path, state)
            outcomes.append(
                {
                    "slot": number,
                    "arm": arm,
                    "status": "runner_error",
                    "error": str(error),
                }
            )
            halted = True
            halt_reason = f"slot {number} runner error: {error}"
            break
        record_object = _object(record)
        if record_object is None:
            record_object = {}
        errors = _identity_errors(record_object, result_path, expected)
        mechanical = _text(record_object.get("mechanical_status"))
        outcome = _text(record_object.get("status"))
        if errors:
            assert state is not None
            state.update(
                {
                    "status": "configuration_mismatch",
                    "errors": errors,
                    "run_exit_code": completed.returncode,
                    "record_path": str(result_path),
                    "finished_at": _now(),
                }
            )
            _write_json(state_path, state)
            outcomes.append(
                {
                    "slot": number,
                    "arm": arm,
                    "status": "configuration_mismatch",
                    "errors": errors,
                }
            )
            halted = True
            halt_reason = f"slot {number} configuration mismatch: {'; '.join(errors)}"
            break
        assert state is not None
        state.update(
            {
                "status": "completed",
                "run_exit_code": completed.returncode,
                "record_path": str(result_path),
                "mechanical_status": mechanical,
                "outcome": outcome,
                "finished_at": _now(),
            }
        )
        _write_json(state_path, state)
        outcomes.append(
            {
                "slot": number,
                "arm": arm,
                "status": "completed",
                "mechanical_status": mechanical,
                "outcome": outcome,
            }
        )
    summary: dict[str, object] = {
        "block_id": block_id,
        "slots": outcomes,
        "halted": halted,
        "halt_reason": halt_reason,
    }
    _write_json(state_dir / f"{block_id}-summary.json", summary)
    return summary


def _load_plan(path: Path) -> dict[str, object]:
    parsed = json.loads(path.read_text(encoding="utf-8"))
    plan = _object(parsed)
    if plan is None:
        raise ValueError("Plan must be a JSON object")
    return plan


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="localpowers-runner")
    parser.add_argument("plan", type=Path)
    parser.add_argument("--state-dir", required=True, type=Path)
    parser.add_argument("--timeout-seconds", type=int)
    args = parser.parse_args(argv)
    try:
        summary = run_plan(
            _load_plan(args.plan),
            args.state_dir,
            timeout_seconds=args.timeout_seconds,
        )
    except Exception as error:  # noqa: BLE001 - the CLI boundary reports any fault
        print(f"localpowers-runner: {error}")
        return 1
    print(json.dumps(summary, sort_keys=True))
    return 2 if summary.get("halted") is True else 0


if __name__ == "__main__":
    raise SystemExit(main())
