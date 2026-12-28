"""Export sanitized per-trial scorecard entries from Satyrn Evals records."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import TYPE_CHECKING, cast

if TYPE_CHECKING:
    from collections.abc import Sequence

ENTRY_SCHEMA_VERSION: int = 4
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


def _optional_list_of_text(value: object) -> list[str] | None:
    if not isinstance(value, list):
        return None
    return [item for item in value if isinstance(item, str)]


def _bool(value: object) -> bool | None:
    return value if isinstance(value, bool) else None


def _load_record(path: Path) -> dict[str, object]:
    raw = json.loads(path.read_text(encoding="utf-8"))
    record = _object(raw)
    if record is None:
        raise ValueError(f"Record is not an object: {path}")
    return record


def entry_from_record(
    record: dict[str, object], run_id: str, *, arm: str
) -> dict[str, object]:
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
    configuration = _object(record.get("configuration")) or {}
    runtime = _object(configuration.get("runtime")) or {}
    runtime_model_profile = _object(runtime.get("model_profile"))
    runtime_completion_followups = _object(runtime.get("completion_followups"))
    runtime_acceptance_verification = _object(runtime.get("acceptance_verification"))
    record_arm = _text(configuration.get("arm"))
    effective_arm = record_arm if record_arm not in (None, "") else arm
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
        "arm": effective_arm,
        "case": _text(record.get("case")) or "unknown",
        "case_sha256": _text(record.get("case_sha256")),
        "effective_configuration_sha256": _text(configuration.get("effective_sha256")),
        "command_sha256": _text(configuration.get("command_sha256")),
        "inputs_sha256": _text(configuration.get("inputs_sha256")),
        "runtime_remediations": _text(runtime.get("remediations")),
        "runtime_context_files": _bool(runtime.get("context_files")),
        "runtime_skills": _bool(runtime.get("skills")),
        "runtime_model_profile": runtime_model_profile,
        "runtime_completion_followups": runtime_completion_followups,
        "runtime_acceptance_verification": runtime_acceptance_verification,
        "host_profile_sha256": _text(sandbox.get("host_profile_sha256")),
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
        "guard_blocks": _int(metrics.get("guard_blocks")),
        "guard_replacements": _int(metrics.get("guard_replacements")),
        "timeout_replacements": _int(metrics.get("timeout_replacements")),
        "capability_registrations": _int(metrics.get("capability_registrations")),
        "capability_ids": _optional_list_of_text(metrics.get("capability_ids")),
        "wall_seconds": _float(timing.get("duration_seconds")),
        "tokens_input": _int(tokens.get("input")),
        "tokens_output": _int(tokens.get("output")),
        "tokens_total": _int(tokens.get("total")),
        "compactions": _int(compactions.get("count")),
        "followups": _int(metrics.get("followups")),
        "empty_turns": _int(metrics.get("empty_turns")),
        "refused_finishes": _int(metrics.get("refused_finishes")),
        "question_turns": _int(metrics.get("question_turns")),
        "verification_redirects": _int(metrics.get("verification_redirects")),
        "completion_unverified": _int(metrics.get("completion_unverified")),
        "acceptance_checks": _int(metrics.get("acceptance_checks")),
        "acceptance_check_failures": _int(metrics.get("acceptance_check_failures")),
        "acceptance_check_timeouts": _int(metrics.get("acceptance_check_timeouts")),
        "goal_accepts": _int(metrics.get("goal_accepts")),
        "goal_rejections": _int(metrics.get("goal_rejections")),
        "goal_exhaustions": _int(metrics.get("goal_exhaustions")),
        "out_of_layout": out_of_layout,
        "out_of_layout_model": out_of_layout_model,
        "hardware_qualified": hardware.get("qualified")
        if isinstance(hardware.get("qualified"), bool)
        else None,
        "trace": _text(metrics.get("trace")),
        "agent_exit_code": _int(record.get("agent_exit_code")),
        "error_stage": _text(error.get("stage")) if error is not None else None,
    }


def export_scorecard(
    run_root: Path,
    output_dir: Path,
    *,
    arm: str,
    case: str | None = None,
    host_profile_sha256: str | None = None,
) -> tuple[Path, ...]:
    """Write one JSON entry per selected trial record below a run root."""
    records = sorted(run_root.glob("runs/*/result.json"))
    output_dir.mkdir(parents=True, exist_ok=True)
    written: list[Path] = []
    for path in records:
        record = _load_record(path)
        if case is not None and _text(record.get("case")) != case:
            continue
        if host_profile_sha256 is not None:
            sandbox = _object(record.get("sandbox")) or {}
            if _text(sandbox.get("host_profile_sha256")) != host_profile_sha256:
                continue
        run_id = _text(record.get("run_id")) or path.parent.name
        entry = entry_from_record(record, run_id, arm=arm)
        destination = output_dir / f"{run_id}.json"
        destination.write_text(
            json.dumps(entry, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )
        written.append(destination)
    return tuple(written)


def _entry_text(entry: dict[str, object], key: str, default: str = "n/a") -> str:
    value = _text(entry.get(key))
    return value if value not in (None, "") else default


def _number(entry: dict[str, object], key: str) -> int | None:
    return _int(entry.get(key))


def _seconds(value: object) -> str:
    number = _float(value)
    return "n/a" if number is None else f"{number:.1f}s"


def _count(value: object) -> str:
    number = _int(value)
    return "n/a" if number is None else f"{number:,}"


def _sum_metric(group: list[dict[str, object]], key: str) -> str:
    values = [number for item in group if (number := _int(item.get(key))) is not None]
    if not values:
        return "n/a"
    return f"{sum(values):,}"


def load_entries(entries_dir: Path) -> tuple[dict[str, object], ...]:
    """Read all scorecard entry files from one directory in sorted order."""
    entries: list[dict[str, object]] = []
    for path in sorted(entries_dir.glob("*.json")):
        entry = _object(json.loads(path.read_text(encoding="utf-8")))
        if entry is None:
            raise ValueError(f"Scorecard entry is not an object: {path}")
        entries.append(entry)
    return tuple(entries)


def _short_check(check_id: str) -> str:
    return check_id.rsplit("::", maxsplit=1)[-1]


def _short_hash(value: object) -> str:
    text = _text(value)
    return "n/a" if text is None or text == "" else text[:12]


def _rate(group: list[dict[str, object]], *, all_trials: bool) -> str:
    selected = (
        group if all_trials else [item for item in group if item.get("valid") is True]
    )
    total = sum(_number(item, "checks_total") or 0 for item in selected)
    if total == 0:
        return "n/a"
    passed = sum(_number(item, "checks_passed") or 0 for item in selected)
    return f"{passed}/{total} ({passed / total:.1%})"


def render_scorecard(entries: Sequence[dict[str, object]]) -> str:
    """Render the public scorecard page from scorecard entries."""
    lines = [
        "# Scorecard",
        "",
        "One record per trial from the retained Satyrn Evals trials. The entries",
        "are generated from public records and kept under `scorecards/entries/`.",
        "Raw evidence stays in the local evidence store. Invalid trials stay in",
        "the record. This page makes no comparative claim.",
        "",
        "## Summary",
        "",
        "Rows are separated by arm, case revision, effective configuration, agent",
        "version, model, and host profile. Valid check rate includes valid trials",
        "only. All-trial check rate includes invalid trials.",
        "",
    ]
    groups: dict[tuple[str, ...], list[dict[str, object]]] = {}
    for entry in entries:
        key = (
            _entry_text(entry, "arm", "unlabelled"),
            _entry_text(entry, "case"),
            _entry_text(entry, "case_sha256"),
            _entry_text(entry, "effective_configuration_sha256"),
            _entry_text(entry, "agent_name"),
            _entry_text(entry, "agent_version"),
            _entry_text(entry, "model"),
            _entry_text(entry, "host_profile_sha256"),
        )
        groups.setdefault(key, []).append(entry)
    lines += [
        "| Arm | Case | Case hash | Effective config | Agent | Version | Model | Host profile | Passed / runs | Valid | Invalid | Valid check rate | All-trial check rate | Guard blocks | Guard replacements | Timeout replacements | Verification redirects | Goal accepts | Goal rejections | Goal exhaustions | Capabilities | Best pass turns | Best pass wall |",
        "| --- | --- | --- | --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    for key, group in sorted(groups.items()):
        (
            arm,
            case,
            case_hash,
            effective_hash,
            agent,
            version,
            model,
            host_hash,
        ) = key
        runs = len(group)
        valid = sum(1 for item in group if item.get("valid") is True)
        passed = sum(1 for item in group if item.get("passed") is True)
        passing = [item for item in group if item.get("passed") is True]
        best = min(
            passing,
            key=lambda item: (
                _number(item, "turns")
                if _number(item, "turns") is not None
                else 1 << 30,
                _float(item.get("wall_seconds"))
                if _float(item.get("wall_seconds")) is not None
                else 1e18,
            ),
            default=None,
        )
        best_turns = "n/a" if best is None else _count(best.get("turns"))
        best_wall = "n/a" if best is None else _seconds(best.get("wall_seconds"))
        lines.append(
            "| "
            + " | ".join(
                [
                    arm,
                    f"`{case}`",
                    f"`{_short_hash(case_hash)}`",
                    f"`{_short_hash(effective_hash)}`",
                    agent,
                    version,
                    f"`{model}`",
                    f"`{_short_hash(host_hash)}`",
                    f"{passed}/{runs}",
                    str(valid),
                    str(runs - valid),
                    _rate(group, all_trials=False),
                    _rate(group, all_trials=True),
                    _sum_metric(group, "guard_blocks"),
                    _sum_metric(group, "guard_replacements"),
                    _sum_metric(group, "timeout_replacements"),
                    _sum_metric(group, "verification_redirects"),
                    _sum_metric(group, "goal_accepts"),
                    _sum_metric(group, "goal_rejections"),
                    _sum_metric(group, "goal_exhaustions"),
                    _sum_metric(group, "capability_registrations"),
                    best_turns,
                    best_wall,
                ]
            )
            + " |"
        )
    lines += [
        "",
        "## Full records",
        "",
        "Every trial, newest first. A failed result is distinct from an invalid",
        "trial; the `Outcome` column and `Mechanical` column show both.",
        "",
        "| Date | Run | Arm | Effective config | Case | Agent | Model | Outcome | Mechanical | Checks | Failed checks | Turns | Wall | Tokens | Compactions | Tool errors | Guard blocks | Guard replacements | Timeout replacements | Verification redirects | Goal accepts | Goal rejections | Goal exhaustions | Capabilities |",
        "| --- | --- | --- | --- | --- | --- | --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    ordered = sorted(
        entries,
        key=lambda item: (_entry_text(item, "date"), _entry_text(item, "id")),
        reverse=True,
    )
    for entry in ordered:
        failed = entry.get("failed_checks")
        failed_names = (
            ", ".join(_short_check(item) for item in failed if isinstance(item, str))
            if isinstance(failed, list)
            else ""
        )
        checks = (
            f"{_count(entry.get('checks_passed'))}/{_count(entry.get('checks_total'))}"
        )
        lines.append(
            "| "
            + " | ".join(
                [
                    _entry_text(entry, "date"),
                    f"`{_entry_text(entry, 'id')}`",
                    _entry_text(entry, "arm", "unlabelled"),
                    f"`{_short_hash(entry.get('effective_configuration_sha256'))}`",
                    f"`{_entry_text(entry, 'case')}`",
                    _entry_text(entry, "agent_name"),
                    f"`{_entry_text(entry, 'model')}`",
                    _entry_text(entry, "status"),
                    _entry_text(entry, "mechanical_status"),
                    checks,
                    failed_names or "-",
                    _count(entry.get("turns")),
                    _seconds(entry.get("wall_seconds")),
                    _count(entry.get("tokens_total")),
                    _count(entry.get("compactions")),
                    _count(entry.get("tool_errors")),
                    _count(entry.get("guard_blocks")),
                    _count(entry.get("guard_replacements")),
                    _count(entry.get("timeout_replacements")),
                    _count(entry.get("verification_redirects")),
                    _count(entry.get("goal_accepts")),
                    _count(entry.get("goal_rejections")),
                    _count(entry.get("goal_exhaustions")),
                    _count(entry.get("capability_registrations")),
                ]
            )
            + " |"
        )
    return "\n".join(lines) + "\n"


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="python -m localpowers.scorecard",
        description="Export and render Localpowers scorecard entries.",
    )
    parser.add_argument(
        "command",
        choices=("export", "render"),
        help="Export trial records or render the public scorecard page.",
    )
    parser.add_argument(
        "--run-root",
        type=Path,
        help="The Satyrn Evals run root that holds runs/*/result.json.",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        help="The scorecard entries directory.",
    )
    parser.add_argument(
        "--arm",
        help="The experimental arm label for exported entries.",
    )
    parser.add_argument(
        "--case",
        help="Only export records for this case id.",
    )
    parser.add_argument(
        "--host-profile-sha256",
        help="Only export records with this host profile hash.",
    )
    parser.add_argument(
        "--entries-dir",
        type=Path,
        help="The scorecard entries directory to render.",
    )
    parser.add_argument(
        "--output",
        type=Path,
        help="The generated scorecard Markdown page.",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Run the scorecard exporter or renderer and return an exit code."""
    args = _parser().parse_args(argv)
    if args.command == "export":
        if args.run_root is None or args.output_dir is None or args.arm is None:
            raise SystemExit("export requires --run-root, --output-dir, and --arm")
        written = export_scorecard(
            args.run_root,
            args.output_dir,
            arm=args.arm,
            case=args.case,
            host_profile_sha256=args.host_profile_sha256,
        )
        print(json.dumps({"entries": len(written), "output_dir": str(args.output_dir)}))
        return 0
    if args.entries_dir is None or args.output is None:
        raise SystemExit("render requires --entries-dir and --output")
    entries = load_entries(args.entries_dir)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(render_scorecard(entries), encoding="utf-8")
    print(json.dumps({"entries": len(entries), "page": str(args.output)}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
