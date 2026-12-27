"""Export sanitized per-trial scorecard entries from Satyrn Evals records."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import TYPE_CHECKING, cast

if TYPE_CHECKING:
    from collections.abc import Sequence

ENTRY_SCHEMA_VERSION: int = 1
"""The schema version of one Localpowers scorecard entry."""


def _object(value: object) -> dict[str, object] | None:
    if isinstance(value, dict):
        return cast("dict[str, object]", value)
    return None


def _text(value: object) -> str | None:
    return value if isinstance(value, str) else None


def _int(value: object) -> int | None:
    if isinstance(value, bool) or not isinstance(value, int):
        return None
    return value


def _float(value: object) -> float | None:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return None
    return float(value)


def _list_of_text(value: object) -> list[str]:
    if not isinstance(value, list):
        return []
    return sorted(item for item in value if isinstance(item, str))


def _load_record(path: Path) -> dict[str, object]:
    raw = json.loads(path.read_text(encoding="utf-8"))
    record = _object(raw)
    if record is None:
        raise ValueError(f"Record is not an object: {path}")
    return record


def entry_from_record(record: dict[str, object], run_id: str) -> dict[str, object]:
    """Return one sanitized scorecard entry from a public trial record."""
    agent = _object(record.get("agent")) or {}
    checks = _object(record.get("checks")) or {}
    failed_checks = sorted(
        check_id
        for check_id, value in checks.items()
        if (_object(value) or {}).get("status") == "failed"
    )
    passed_checks = sum(
        1
        for value in checks.values()
        if (_object(value) or {}).get("status") == "passed"
    )
    metrics = _object(record.get("metrics")) or {}
    tokens = _object(metrics.get("tokens")) or {}
    compactions = _object(metrics.get("compactions")) or {}
    timing = _object(record.get("timing")) or {}
    layout = _object(record.get("layout")) or {}
    sandbox = _object(record.get("sandbox")) or {}
    hardware = _object(sandbox.get("hardware")) or {}
    error = _object(record.get("error"))
    started_at = _text(timing.get("started_at")) or ""
    out_of_layout = _list_of_text(layout.get("out_of_layout"))
    out_of_layout_model = [
        path for path in out_of_layout if not path.startswith(".pydantic-ai-harness/")
    ]
    mechanical_status = _text(record.get("mechanical_status")) or "unknown"
    status = _text(record.get("status")) or "unknown"
    return {
        "schema_version": ENTRY_SCHEMA_VERSION,
        "id": run_id,
        "date": started_at[:10],
        "case": _text(record.get("case")) or "unknown",
        "case_sha256": _text(record.get("case_sha256")),
        "agent_name": _text(agent.get("name")),
        "agent_version": _text(agent.get("version")),
        "agent_model": _text(agent.get("model")),
        "agent_reasoning": _text(agent.get("reasoning")),
        "model": _text(record.get("model")),
        "model_sha256": _text(record.get("model_sha256")),
        "status": status,
        "mechanical_status": mechanical_status,
        "valid": mechanical_status == "valid",
        "passed": mechanical_status == "valid" and status == "passed",
        "checks_passed": passed_checks,
        "checks_total": len(checks),
        "failed_checks": failed_checks,
        "turns": _int(metrics.get("turns")),
        "tool_calls": _int(metrics.get("tool_calls")),
        "tool_errors": _int(metrics.get("failed_tool_calls")),
        "wall_seconds": _float(timing.get("duration_seconds")),
        "tokens_input": _int(tokens.get("input")),
        "tokens_output": _int(tokens.get("output")),
        "tokens_total": _int(tokens.get("total")),
        "compactions": _int(compactions.get("count")),
        "out_of_layout": out_of_layout,
        "out_of_layout_model": out_of_layout_model,
        "hardware_qualified": hardware.get("qualified")
        if isinstance(hardware.get("qualified"), bool)
        else None,
        "trace": _text(metrics.get("trace")),
        "agent_exit_code": _int(record.get("agent_exit_code")),
        "error_stage": _text(error.get("stage")) if error is not None else None,
    }


def export_scorecard(run_root: Path, output_dir: Path) -> tuple[Path, ...]:
    """Write one JSON entry per trial record below a Satyrn Evals run root."""
    records = sorted(run_root.glob("runs/*/result.json"))
    output_dir.mkdir(parents=True, exist_ok=True)
    written: list[Path] = []
    for path in records:
        record = _load_record(path)
        run_id = _text(record.get("run_id")) or path.parent.name
        entry = entry_from_record(record, run_id)
        destination = output_dir / f"{run_id}.json"
        destination.write_text(
            json.dumps(entry, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )
        written.append(destination)
    return tuple(written)


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="python -m localpowers.scorecard",
        description="Export sanitized scorecard entries from one Satyrn Evals run root.",
    )
    parser.add_argument(
        "command",
        choices=("export",),
        help="Export one JSON entry per trial record.",
    )
    parser.add_argument(
        "--run-root",
        required=True,
        type=Path,
        help="The Satyrn Evals run root that holds runs/*/result.json.",
    )
    parser.add_argument(
        "--output-dir",
        required=True,
        type=Path,
        help="The scorecard entries directory.",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Run the scorecard entry exporter and return an exit code."""
    args = _parser().parse_args(argv)
    written = export_scorecard(args.run_root, args.output_dir)
    print(json.dumps({"entries": len(written), "output_dir": str(args.output_dir)}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
