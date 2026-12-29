"""Reconcile frozen trial schedules with worker summaries and report on them."""

from __future__ import annotations

import argparse
import json
import math
import statistics
from pathlib import Path
from typing import TYPE_CHECKING, cast

if TYPE_CHECKING:
    from collections.abc import Sequence

SCHEMA_VERSION: int = 1
"""The schema version of one Localpowers audit or report document."""

WEIGHTS: tuple[float, ...] = (0.25, 0.5, 0.75)
"""The token weights of the budget index sensitivity check."""

DEFAULT_WEIGHT: float = 0.5
"""The equal exploration weight of tokens and turns."""

CONTROL_INDEX: float = 100.0
"""The index of the control condition, by definition."""

MIN_CORRELATION_POINTS: int = 3
"""The fewest paired measurements that give a correlation."""

MIN_DISTINCT_VALUES: int = 2
"""The fewest distinct values that give a correlation."""

MEASURES: tuple[tuple[str, str], ...] = (
    ("tokens_input", "tokens"),
    ("tokens_output", "tokens"),
    ("tokens_total", "tokens"),
    ("turns", "turns"),
    ("tool_calls", "tool calls"),
    ("failed_tool_calls", "failed tool calls"),
    ("followups", "followups"),
    ("compactions", "compactions"),
    ("duration_seconds", "seconds"),
)
"""Each reported measurement and its unit."""

INDEX_MEASURES: tuple[str, ...] = ("tokens_total", "turns")
"""The two measurements of the budget index."""

LIMITATIONS: tuple[str, ...] = (
    (
        "The CLI reads design plans and counted summaries only. It does not "
        "open a public record, so it trusts the summary fields."
    ),
    (
        "Plan files that share a block_id merge into one block. The CLI cannot "
        "prove that two such files describe one block."
    ),
    "Arms are never joined across blocks by their arm label.",
    (
        "The budget index has no monetary unit. It applies to a complete "
        "matched pair only, and it uses all recorded trials, including invalid "
        "trials."
    ),
    (
        "Quality, invalid rate, context safety, and cost limits stay outside "
        "the budget index."
    ),
    (
        "Blocks hold small samples. The CLI gives no tail percentile, no "
        "significance claim, and no causal claim."
    ),
)


def _object(value: object) -> dict[str, object] | None:
    return cast("dict[str, object]", value) if isinstance(value, dict) else None


def _text(value: object) -> str | None:
    return value if isinstance(value, str) else None


def _num(value: object) -> float | None:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return None
    if not math.isfinite(value) or value < 0:
        return None
    return value


def _texts(value: object) -> list[str]:
    if not isinstance(value, list):
        return []
    return [item for item in value if isinstance(item, str)]


def _finding(code: str, message: str, **where: object) -> dict[str, object]:
    severity = "warning" if code in _WARNINGS else "error"
    finding: dict[str, object] = {
        "code": code,
        "severity": severity,
        "message": message,
        "block_id": where.get("block_id"),
        "slot": where.get("slot"),
    }
    return finding


_WARNINGS: frozenset[str] = frozenset(
    {"missing_case_id", "invalid_pass_claim", "missing_measurement"}
)


def _group_fields(entry: dict[str, object]) -> tuple[str | None, str | None]:
    """Return the lesson and variant of a slot, in either schedule schema."""
    lesson = _text(entry.get("lesson"))
    if lesson is None:
        lesson = _text(entry.get("cell"))
    variant = _text(entry.get("variant"))
    if variant is None and _text(entry.get("arm")) in {"C", "T"}:
        variant = _text(entry.get("arm"))
    return lesson or None, variant or None


def _case_from_run(run: object) -> str | None:
    for index, item in enumerate(_texts(run)):
        if item == "--case":
            following = _texts(run)
            return following[index + 1] if index + 1 < len(following) else None
        if item.startswith("--case="):
            return item.split("=", maxsplit=1)[1] or None
    return None


def _run_id(record_path: object) -> str | None:
    text = _text(record_path)
    if text in (None, ""):
        return None
    parent = Path(text).parent.name
    return parent or None


def _plan_worker(path: Path) -> str | None:
    name = path.name
    if name.startswith("plan-worker-") and name.endswith(".json"):
        return f"worker-{name.removeprefix('plan-worker-').removesuffix('.json')}"
    return None


def _summary_worker(path: Path) -> str | None:
    parent = path.parent.name
    if path.name == "counted-summary.json" and parent.startswith("worker-"):
        return parent
    return None


def _design_files(design: Path) -> list[Path]:
    if design.is_dir():
        return sorted(design.glob("plan-worker-*.json"))
    if design.is_file():
        return [design]
    raise ValueError(f"design path not found: {design.name}")


def _summary_files(run_root: Path) -> list[Path]:
    if run_root.is_dir():
        found = sorted(run_root.glob("worker-*/counted-summary.json"))
        if found:
            return found
        direct = run_root / "counted-summary.json"
        return [direct] if direct.is_file() else []
    if run_root.is_file():
        return [run_root]
    raise ValueError(f"run root not found: {run_root.name}")


def _read_json(path: Path) -> object:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        raise ValueError(f"cannot read {path.name}: {error}") from error


def _load_plans(
    files: Sequence[Path], findings: list[dict[str, object]]
) -> list[dict[str, object]]:
    planned: list[dict[str, object]] = []
    seen: set[tuple[str, int]] = set()
    for path in files:
        try:
            raw = _read_json(path)
        except ValueError as error:
            findings.append(_finding("invalid_plan", str(error)))
            continue
        plan = _object(raw)
        block_id = _text(plan.get("block_id")) if plan is not None else None
        slots = plan.get("slots") if plan is not None else None
        if plan is None or block_id is None or not isinstance(slots, list):
            findings.append(
                _finding(
                    "invalid_plan",
                    "a design plan must be an object with block_id and slots",
                    block_id=block_id,
                )
            )
            continue
        declared = _text(plan.get("worker")) or _plan_worker(path)
        for raw_slot in slots:
            slot = _object(raw_slot)
            if slot is None:
                findings.append(
                    _finding(
                        "invalid_plan",
                        "each planned slot must be an object",
                        block_id=block_id,
                    )
                )
                continue
            number = slot.get("slot")
            if isinstance(number, bool) or not isinstance(number, int):
                findings.append(
                    _finding(
                        "invalid_plan",
                        "each planned slot needs an integer slot number",
                        block_id=block_id,
                    )
                )
                continue
            if (block_id, number) in seen:
                findings.append(
                    _finding(
                        "duplicate_plan_slot",
                        f"block {block_id} plans slot {number} more than once",
                        block_id=block_id,
                        slot=number,
                    )
                )
                continue
            seen.add((block_id, number))
            planned.append(_planned_slot(block_id, number, slot, declared, findings))
    return planned


def _planned_slot(
    block_id: str,
    number: int,
    slot: dict[str, object],
    declared: str | None,
    findings: list[dict[str, object]],
) -> dict[str, object]:
    lesson, variant = _group_fields(slot)
    case = _case_from_run(slot.get("run"))
    if case is None:
        findings.append(
            _finding(
                "missing_case_id",
                f"planned slot {number} has no case id after --case",
                block_id=block_id,
                slot=number,
            )
        )
    return {
        "block_id": block_id,
        "slot": number,
        "arm": _text(slot.get("arm")) or "unlabelled",
        "case": case,
        "lesson": lesson,
        "variant": variant,
        "worker": _text(slot.get("worker")) or declared,
    }


def _resource(value: object) -> tuple[float | None, bool]:
    """Return a finite non-negative measurement and whether it was invalid."""
    if value is None:
        return None, False
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return None, False
    if not math.isfinite(value) or value < 0:
        return None, True
    return value, False


def _measurements(
    entry: dict[str, object],
    findings: list[dict[str, object]],
    block_id: str,
    number: int,
) -> tuple[dict[str, float | None], list[str]]:
    compactions = entry.get("compactions")
    count: object = None
    if isinstance(compactions, dict):
        count = cast("dict[str, object]", compactions).get("count")
    else:
        count = compactions
    raw: dict[str, object] = {
        "tokens_input": entry.get("tokens_input"),
        "tokens_output": entry.get("tokens_output"),
        "tokens_total": entry.get("tokens_total"),
        "turns": entry.get("turns"),
        "tool_calls": entry.get("tool_calls"),
        "failed_tool_calls": entry.get("failed_tool_calls"),
        "followups": entry.get("followups"),
        "compactions": count,
        "duration_seconds": entry.get("duration_seconds"),
    }
    measurements: dict[str, float | None] = {}
    invalid: list[str] = []
    for name, _ in MEASURES:
        value, bad = _resource(raw.get(name))
        if bad:
            invalid.append(name)
        measurements[name] = value
    if invalid:
        findings.append(
            _finding(
                "invalid_measurement",
                f"slot {number} has a negative or non-finite measurement for "
                f"{', '.join(invalid)}; it does not contribute",
                block_id=block_id,
                slot=number,
            )
        )
    return measurements, invalid


def _load_summaries(
    files: Sequence[Path], findings: list[dict[str, object]]
) -> list[dict[str, object]]:
    entries: list[dict[str, object]] = []
    for path in files:
        try:
            raw = _read_json(path)
        except ValueError as error:
            findings.append(_finding("invalid_summary", str(error)))
            continue
        summary = _object(raw)
        block_id = _text(summary.get("block_id")) if summary is not None else None
        slots = summary.get("slots") if summary is not None else None
        if summary is None or block_id is None or not isinstance(slots, list):
            findings.append(
                _finding(
                    "invalid_summary",
                    "a worker summary must be an object with block_id and slots",
                    block_id=block_id,
                )
            )
            continue
        worker = _text(summary.get("worker")) or _summary_worker(path)
        for raw_slot in slots:
            slot = _object(raw_slot)
            number = slot.get("slot") if slot is not None else None
            if slot is None or isinstance(number, bool) or not isinstance(number, int):
                findings.append(
                    _finding(
                        "invalid_summary",
                        "each summary slot needs an integer slot number",
                        block_id=block_id,
                    )
                )
                continue
            entries.append(_summary_entry(block_id, number, slot, worker, findings))
    return entries


def _count(value: object) -> tuple[int | None, bool]:
    if value is None:
        return None, False
    if isinstance(value, bool) or not isinstance(value, int) or value < 0:
        return None, True
    return value, False


def _summary_entry(
    block_id: str,
    number: int,
    slot: dict[str, object],
    worker: str | None,
    findings: list[dict[str, object]],
) -> dict[str, object]:
    lesson, variant = _group_fields(slot)
    mechanical = _text(slot.get("mechanical_status"))
    run_id = _run_id(slot.get("record_path"))
    if run_id is not None and mechanical not in {"valid", "invalid"}:
        message = (
            f"slot {number} is recorded but has no mechanical_status"
            if mechanical is None
            else f"slot {number} has unknown mechanical_status {mechanical!r}"
        )
        findings.append(
            _finding(
                "invalid_mechanical_status",
                message,
                block_id=block_id,
                slot=number,
            )
        )
    checks_passed, passed_bad = _count(slot.get("checks_passed"))
    checks_total, total_bad = _count(slot.get("checks_total"))
    checks_ok = not passed_bad and not total_bad
    if (
        checks_ok
        and checks_passed is not None
        and checks_total is not None
        and checks_passed > checks_total
    ):
        checks_ok = False
    if not checks_ok:
        findings.append(
            _finding(
                "invalid_checks",
                f"slot {number} has invalid check counts; they must be "
                "non-negative integers with passed at most total",
                block_id=block_id,
                slot=number,
            )
        )
        checks_passed = None
        checks_total = None
    measurements, invalid = _measurements(slot, findings, block_id, number)
    return {
        "block_id": block_id,
        "slot": number,
        "arm": _text(slot.get("arm")) or "unlabelled",
        "case": _text(slot.get("case")),
        "lesson": lesson,
        "variant": variant,
        "worker": worker,
        "run_id": run_id,
        "status": _text(slot.get("status")),
        "valid": mechanical == "valid",
        "outcome": _text(slot.get("outcome")),
        "checks_ok": checks_ok,
        "checks_passed": checks_passed,
        "checks_total": checks_total,
        "measurements": measurements,
        "invalid_measurements": invalid,
    }


def _index_entries(
    entries: Sequence[dict[str, object]], findings: list[dict[str, object]]
) -> tuple[dict[tuple[str, int], dict[str, object]], list[dict[str, object]]]:
    by_position: dict[tuple[str, int], dict[str, object]] = {}
    by_run: dict[str, tuple[str, int]] = {}
    rejected: list[dict[str, object]] = []
    for entry in entries:
        position = (cast("str", entry["block_id"]), cast("int", entry["slot"]))
        run_id = _text(entry.get("run_id"))
        if run_id is not None:
            if run_id in by_run:
                findings.append(
                    _finding(
                        "duplicate_run_id",
                        f"run id {run_id} appears at more than one scheduled position",
                        block_id=position[0],
                        slot=position[1],
                    )
                )
            else:
                by_run[run_id] = position
        if position in by_position:
            findings.append(
                _finding(
                    "duplicate_position",
                    f"two summary entries claim block {position[0]} slot {position[1]}",
                    block_id=position[0],
                    slot=position[1],
                )
            )
            rejected.append(entry)
            continue
        by_position[position] = entry
    return by_position, rejected


def _field_findings(
    planned: dict[str, object],
    entry: dict[str, object],
    findings: list[dict[str, object]],
) -> None:
    block_id = cast("str", planned["block_id"])
    number = cast("int", planned["slot"])
    declared = _text(planned.get("worker"))
    worker = _text(entry.get("worker"))
    if declared is not None and worker is not None and declared != worker:
        findings.append(
            _finding(
                "worker_mismatch",
                f"slot {number} belongs to {declared} in the design but the "
                f"summary comes from {worker}",
                block_id=block_id,
                slot=number,
            )
        )
    for field in ("case", "arm", "lesson", "variant"):
        wanted = planned.get(field)
        found = entry.get(field)
        if wanted is not None and found is not None and wanted != found:
            findings.append(
                _finding(
                    "slot_field_mismatch",
                    f"slot {number} {field} is {wanted!r} in the design and "
                    f"{found!r} in the summary",
                    block_id=block_id,
                    slot=number,
                )
            )


def _recorded_row(
    planned: dict[str, object],
    entry: dict[str, object],
    findings: list[dict[str, object]],
) -> dict[str, object]:
    _field_findings(planned, entry, findings)
    block_id = cast("str", planned["block_id"])
    number = cast("int", planned["slot"])
    state = "recorded" if entry.get("run_id") is not None else "missing_record"
    if state == "missing_record":
        findings.append(
            _finding(
                "missing_record",
                f"planned slot {number} has a summary entry with no record path",
                block_id=block_id,
                slot=number,
            )
        )
        return {
            **_unstarted_row(planned),
            "state": "missing_record",
            "worker": entry.get("worker"),
        }
    valid = entry.get("valid") is True
    outcome = _text(entry.get("outcome"))
    passed = valid and outcome == "passed"
    checks_passed = _num(entry.get("checks_passed"))
    checks_total = _num(entry.get("checks_total"))
    if not valid and outcome == "passed":
        findings.append(
            _finding(
                "invalid_pass_claim",
                f"slot {number} is mechanically invalid and claims a pass; it "
                "earns no valid pass",
                block_id=block_id,
                slot=number,
            )
        )
    if (
        valid
        and passed
        and entry.get("checks_ok") is not False
        and (
            checks_passed is None
            or checks_total is None
            or checks_total <= 0
            or checks_passed != checks_total
        )
    ):
        findings.append(
            _finding(
                "contradictory_record",
                f"slot {number} is valid and passed with checks "
                f"{checks_passed} of {checks_total}",
                block_id=block_id,
                slot=number,
            )
        )
    invalid_measurements = set(
        cast("list[str]", entry.get("invalid_measurements") or [])
    )
    missing = [
        name
        for name, _ in MEASURES
        if cast("dict[str, object]", entry["measurements"]).get(name) is None
        and name not in invalid_measurements
    ]
    if missing:
        findings.append(
            _finding(
                "missing_measurement",
                f"slot {number} has no measurement for {', '.join(missing)}",
                block_id=block_id,
                slot=number,
            )
        )
    return {
        "block_id": block_id,
        "slot": number,
        "state": state,
        "arm": planned.get("arm") or entry.get("arm"),
        "case": planned.get("case") or entry.get("case"),
        "lesson": planned.get("lesson") or entry.get("lesson"),
        "variant": planned.get("variant") or entry.get("variant"),
        "worker": entry.get("worker"),
        "run_id": entry.get("run_id"),
        "valid": valid,
        "outcome": outcome,
        "passed": passed,
        "checks_passed": checks_passed,
        "checks_total": checks_total,
        "measurements": entry.get("measurements"),
    }


def _unstarted_row(planned: dict[str, object]) -> dict[str, object]:
    return {
        "block_id": planned.get("block_id"),
        "slot": planned.get("slot"),
        "state": "unstarted",
        "arm": planned.get("arm"),
        "case": planned.get("case"),
        "lesson": planned.get("lesson"),
        "variant": planned.get("variant"),
        "worker": None,
        "run_id": None,
        "valid": None,
        "outcome": None,
        "passed": None,
        "checks_passed": None,
        "checks_total": None,
        "measurements": None,
    }


def _reconcile(
    planned: Sequence[dict[str, object]],
    entries: Sequence[dict[str, object]],
    findings: list[dict[str, object]],
) -> list[dict[str, object]]:
    by_position, rejected = _index_entries(entries, findings)
    planned_by_position = {
        (cast("str", item["block_id"]), cast("int", item["slot"])): item
        for item in planned
    }
    block_ids = {cast("str", item["block_id"]) for item in planned}
    for entry in rejected:
        position = (cast("str", entry["block_id"]), cast("int", entry["slot"]))
        claimed = planned_by_position.get(position)
        if claimed is not None:
            _field_findings(claimed, entry, findings)
    for entry in entries:
        block_id = cast("str", entry["block_id"])
        if block_id not in block_ids:
            findings.append(
                _finding(
                    "unknown_block",
                    f"a summary names block {block_id}, which the design does "
                    "not declare",
                    block_id=block_id,
                    slot=entry.get("slot"),
                )
            )
    rows: list[dict[str, object]] = []
    for item in planned:
        position = (cast("str", item["block_id"]), cast("int", item["slot"]))
        entry = by_position.get(position)
        if entry is None:
            findings.append(
                _finding(
                    "unstarted_trial",
                    f"planned slot {item['slot']} has no summary entry",
                    block_id=item["block_id"],
                    slot=item["slot"],
                )
            )
            rows.append(_unstarted_row(item))
            continue
        rows.append(_recorded_row(item, entry, findings))
    planned_positions = {
        (cast("str", item["block_id"]), cast("int", item["slot"])) for item in planned
    }
    for position in by_position:
        if position not in planned_positions:
            findings.append(
                _finding(
                    "unexpected_slot",
                    f"a summary names block {position[0]} slot {position[1]}, "
                    "which the design does not plan",
                    block_id=position[0],
                    slot=position[1],
                )
            )
    return rows


def _totals(rows: Sequence[dict[str, object]]) -> dict[str, int]:
    return {
        "scheduled": len(rows),
        "recorded": sum(1 for row in rows if row["state"] == "recorded"),
        "missing_record": sum(1 for row in rows if row["state"] == "missing_record"),
        "unstarted": sum(1 for row in rows if row["state"] == "unstarted"),
        "valid": sum(1 for row in rows if row["valid"] is True),
        "invalid": sum(
            1 for row in rows if row["valid"] is False and row["state"] != "unstarted"
        ),
    }


def _rate(
    numerator: int,
    denominator: int,
    population: str,
    *,
    direction: str = "higher is better",
    missing: int = 0,
) -> dict[str, object]:
    return {
        "numerator": numerator,
        "denominator": denominator,
        "rate": numerator / denominator if denominator else None,
        "population": population,
        "unit": "trials",
        "missing": missing,
        "aggregation": "count",
        "direction": direction,
    }


def _measure(
    rows: Sequence[dict[str, object]],
    key: str,
    population: str,
    *,
    invalid_total: float | None = None,
    passes: int | None = None,
) -> dict[str, object]:
    unit = dict(MEASURES).get(key, key)
    values: list[tuple[int, float]] = []
    failures: list[tuple[int, float]] = []
    for row in rows:
        measurements = _object(row.get("measurements")) or {}
        value = _num(measurements.get(key))
        if value is None:
            continue
        slot = cast("int", row["slot"])
        values.append((slot, value))
        if row.get("passed") is not True:
            failures.append((slot, value))
    numbers = [value for _, value in values]
    largest = None
    if values:
        slot, value = max(values, key=lambda item: item[1])
        largest = {"slot": slot, "value": value}
    largest_failure = None
    if failures:
        slot, value = max(failures, key=lambda item: item[1])
        largest_failure = {"slot": slot, "value": value}
    total = sum(numbers) if numbers else None
    per_valid_pass: float | None = None
    if (
        total is not None
        and passes is not None
        and passes > 0
        and len(numbers) == len(rows)
    ):
        per_valid_pass = total / passes
    return {
        "total": total,
        "median": statistics.median(numbers) if numbers else None,
        "min": min(numbers) if numbers else None,
        "max": max(numbers) if numbers else None,
        "count": len(numbers),
        "missing": len(rows) - len(numbers),
        "coverage": len(numbers) / len(rows) if rows else None,
        "population": population,
        "unit": unit,
        "aggregation": "sum",
        "direction": "lower is better",
        "invalid_total": invalid_total,
        "largest": largest,
        "largest_failure": largest_failure,
        "per_valid_pass": per_valid_pass,
    }


def _check_rate(
    rows: Sequence[dict[str, object]], population: str
) -> dict[str, object]:
    passed = 0
    total = 0
    missing = 0
    for row in rows:
        count = _num(row.get("checks_passed"))
        cap = _num(row.get("checks_total"))
        if count is None or cap is None or cap <= 0:
            missing += 1
            continue
        passed += int(count)
        total += int(cap)
    return _rate(passed, total, population, missing=missing) | {"unit": "checks"}


def _measures(
    all_rows: Sequence[dict[str, object]],
    valid_rows: Sequence[dict[str, object]],
    *,
    planned: int,
) -> dict[str, dict[str, dict[str, object]]]:
    invalid_rows = [row for row in all_rows if row.get("valid") is not True]
    passes = sum(1 for row in all_rows if row.get("passed") is True)
    all_population: dict[str, dict[str, object]] = {}
    valid_population: dict[str, dict[str, object]] = {}
    for key, _ in MEASURES:
        invalid_total = _measure(invalid_rows, key, "invalid trials")["total"]
        all_population[key] = _measure(
            all_rows,
            key,
            "recorded trials",
            invalid_total=cast("float | None", invalid_total),
            passes=passes if len(all_rows) == planned else None,
        )
        valid_population[key] = _measure(valid_rows, key, "valid trials")
    return {"all": all_population, "valid": valid_population}


def _by_worker(rows: Sequence[dict[str, object]]) -> list[dict[str, object]]:
    groups: dict[str, list[dict[str, object]]] = {}
    for row in rows:
        worker = _text(row.get("worker")) or "unlabelled"
        groups.setdefault(worker, []).append(row)
    return [
        {
            "worker": worker,
            "recorded": len(group),
            "valid": sum(1 for row in group if row["valid"] is True),
            "invalid": sum(1 for row in group if row["valid"] is False),
            "passed": sum(1 for row in group if row["passed"] is True),
        }
        for worker, group in sorted(groups.items())
    ]


def _arm_rows(rows: Sequence[dict[str, object]]) -> list[dict[str, object]]:
    groups: dict[tuple[str, ...], list[dict[str, object]]] = {}
    for row in rows:
        key = (
            cast("str", row["block_id"]),
            cast("str", row["arm"]),
            _text(row.get("case")) or "",
            _text(row.get("lesson")) or "",
            _text(row.get("variant")) or "",
        )
        groups.setdefault(key, []).append(row)
    arms: list[dict[str, object]] = []
    for key, group in sorted(groups.items()):
        block_id, arm, case, lesson, variant = key
        recorded = [row for row in group if row["state"] == "recorded"]
        valid = [row for row in recorded if row["valid"] is True]
        arms.append(
            {
                "block_id": block_id,
                "arm": arm,
                "case": case or None,
                "lesson": lesson or None,
                "variant": variant or None,
                "planned": len(group),
                "states": {
                    "recorded": sum(1 for row in group if row["state"] == "recorded"),
                    "missing_record": sum(
                        1 for row in group if row["state"] == "missing_record"
                    ),
                    "unstarted": sum(1 for row in group if row["state"] == "unstarted"),
                },
                "valid": len(valid),
                "invalid": sum(1 for row in recorded if row["valid"] is False),
                "fixed_pass": _rate(
                    sum(1 for row in recorded if row["passed"] is True),
                    len(group),
                    "planned trials",
                ),
                "valid_only_pass": _rate(
                    sum(1 for row in valid if row["passed"] is True),
                    len(valid),
                    "valid trials",
                ),
                "valid_check_rate": _check_rate(valid, "valid trials"),
                "all_check_rate": _check_rate(recorded, "recorded trials"),
                "measures": _measures(recorded, valid, planned=len(group)),
                "by_worker": _by_worker(recorded),
            }
        )
    return arms


def _side(rows: Sequence[dict[str, object]], population_name: str) -> dict[str, object]:
    planned = len(rows)
    recorded = [row for row in rows if row["state"] != "unstarted"]
    tokens = []
    turns = []
    for row in recorded:
        measurements = _object(row.get("measurements")) or {}
        tokens.append(_num(measurements.get("tokens_total")))
        turns.append(_num(measurements.get("turns")))
    token_total = sum(value for value in tokens if value is not None)
    turn_total = sum(value for value in turns if value is not None)
    return {
        "label": population_name,
        "planned": planned,
        "recorded": sum(1 for row in rows if row["state"] == "recorded"),
        "missing_record": sum(1 for row in rows if row["state"] == "missing_record"),
        "unstarted": sum(1 for row in rows if row["state"] == "unstarted"),
        "tokens_total": token_total,
        "turns_total": turn_total,
        "tokens_per_planned_trial": token_total / planned if planned else None,
        "turns_per_planned_trial": turn_total / planned if planned else None,
        "missing_tokens": sum(1 for value in tokens if value is None),
        "missing_turns": sum(1 for value in turns if value is None),
    }


def _correlation(rows: Sequence[dict[str, object]]) -> float | None:
    pairs: list[tuple[float, float]] = []
    for row in rows:
        measurements = _object(row.get("measurements")) or {}
        tokens = _num(measurements.get("tokens_total"))
        turns = _num(measurements.get("turns"))
        if tokens is not None and turns is not None:
            pairs.append((float(tokens), float(turns)))
    if len(pairs) < MIN_CORRELATION_POINTS:
        return None
    first = [pair[0] for pair in pairs]
    second = [pair[1] for pair in pairs]
    if len(set(first)) < MIN_DISTINCT_VALUES or len(set(second)) < MIN_DISTINCT_VALUES:
        return None
    mean_first = statistics.fmean(first)
    mean_second = statistics.fmean(second)
    spread = sum(
        (a - mean_first) * (b - mean_second) for a, b in zip(first, second, strict=True)
    )
    scale = (
        sum((a - mean_first) ** 2 for a in first)
        * sum((b - mean_second) ** 2 for b in second)
    ) ** 0.5
    return spread / scale if scale else None


def _suppressed(
    block_id: str, lesson: str, reason: str, control: object, treatment: object
) -> dict[str, object]:
    return {
        "block_id": block_id,
        "lesson": lesson,
        "status": "suppressed",
        "reason": reason,
        "control": control,
        "treatment": treatment,
        "token_ratio": None,
        "turn_ratio": None,
        "correlation": None,
        "weights": [],
        "index": None,
        "direction": None,
    }


def _lesson_index(
    block_id: str,
    lesson: str,
    rows: Sequence[dict[str, object]],
    *,
    errors: bool,
) -> dict[str, object]:
    control_rows = [row for row in rows if row["variant"] == "C"]
    treatment_rows = [row for row in rows if row["variant"] == "T"]
    control = _side(control_rows, "control")
    treatment = _side(treatment_rows, "treatment")
    control_arms = {_text(row.get("arm")) or "unlabelled" for row in control_rows}
    treatment_arms = {_text(row.get("arm")) or "unlabelled" for row in treatment_rows}
    if (
        len(control_arms) > 1
        or len(treatment_arms) > 1
        or bool(control_arms & treatment_arms)
    ):
        return _suppressed(block_id, lesson, "ambiguous_variant", control, treatment)
    control_tokens = cast("float", control["tokens_per_planned_trial"])
    control_turns = cast("float", control["turns_per_planned_trial"])
    reason: str | None = None
    if not control_rows or not treatment_rows:
        reason = "no_pair"
    elif len(control_rows) != len(treatment_rows):
        reason = "unmatched_sample"
    elif any(
        side[state]
        for side in (control, treatment)
        for state in ("missing_record", "unstarted")
    ):
        reason = "incomplete_sample"
    elif any(
        cast("int", side[count]) > 0
        for side in (control, treatment)
        for count in ("missing_tokens", "missing_turns")
    ):
        reason = "missing_measurement"
    elif not control_tokens or not control_turns:
        reason = "zero_denominator"
    elif errors:
        reason = "audit_error"
    if reason is not None:
        return _suppressed(block_id, lesson, reason, control, treatment)
    token_ratio = cast("float", treatment["tokens_per_planned_trial"]) / control_tokens
    turn_ratio = cast("float", treatment["turns_per_planned_trial"]) / control_turns
    weights: list[dict[str, object]] = []
    indices: list[float] = []
    for weight in WEIGHTS:
        value = round(
            CONTROL_INDEX * (weight * token_ratio + (1 - weight) * turn_ratio), 6
        )
        indices.append(value)
        weights.append({"weight": weight, "index": value})
    direction: str | None
    if min(indices) < CONTROL_INDEX < max(indices):
        status = "tradeoff"
        direction = None
    elif max(indices) <= CONTROL_INDEX:
        status = "computed"
        direction = "unchanged" if set(indices) == {CONTROL_INDEX} else "lower"
    else:
        status = "computed"
        direction = "higher"
    return {
        "block_id": block_id,
        "lesson": lesson,
        "status": status,
        "reason": None,
        "control": control,
        "treatment": treatment,
        "token_ratio": token_ratio,
        "turn_ratio": turn_ratio,
        "correlation": _correlation(rows),
        "weights": weights,
        "index": next(
            (item["index"] for item in weights if item["weight"] == DEFAULT_WEIGHT),
            None,
        ),
        "direction": direction,
    }


def _index_rows(
    rows: Sequence[dict[str, object]], *, errors: bool
) -> list[dict[str, object]]:
    groups: dict[tuple[str, str], list[dict[str, object]]] = {}
    for row in rows:
        block_id = cast("str", row["block_id"])
        lesson = _text(row.get("lesson")) or "ungrouped"
        groups.setdefault((block_id, lesson), []).append(row)
    return [
        _lesson_index(block_id, lesson, group, errors=errors)
        for (block_id, lesson), group in sorted(groups.items())
    ]


def _has_errors(document: dict[str, object]) -> bool:
    findings = cast("list[dict[str, object]]", document["findings"])
    return any(finding["severity"] == "error" for finding in findings)


def _grouping_findings(
    rows: Sequence[dict[str, object]], findings: list[dict[str, object]]
) -> None:
    combos: dict[tuple[str, str], set[tuple[str | None, str, str | None]]] = {}
    variant_arms: dict[tuple[str, str], dict[str, set[str]]] = {}
    for row in rows:
        block_id = cast("str", row["block_id"])
        arm = _text(row.get("arm")) or "unlabelled"
        case = _text(row.get("case"))
        lesson = _text(row.get("lesson")) or "ungrouped"
        variant = _text(row.get("variant"))
        combos.setdefault((block_id, arm), set()).add((case, lesson, variant))
        if variant in {"C", "T"}:
            arms = variant_arms.setdefault((block_id, lesson), {"C": set(), "T": set()})
            arms[variant].add(arm)
    for (block_id, arm), values in sorted(combos.items()):
        if len(values) > 1:
            findings.append(
                _finding(
                    "arm_label_conflict",
                    f"block {block_id} arm label {arm} appears with more than "
                    "one case, lesson, or variant",
                    block_id=block_id,
                )
            )
    for (block_id, lesson), arms in sorted(variant_arms.items()):
        for variant in ("C", "T"):
            labels = arms[variant]
            if len(labels) > 1:
                findings.append(
                    _finding(
                        "ambiguous_variant",
                        f"block {block_id} lesson {lesson} has more than one "
                        f"{variant} arm: {', '.join(sorted(labels))}",
                        block_id=block_id,
                    )
                )


def build_report(
    design: Path, run_root: Path, *, command: str = "report"
) -> dict[str, object]:
    """Return one versioned document that reconciles a design with its summaries."""
    findings: list[dict[str, object]] = []
    plan_files = _design_files(design)
    summary_files = _summary_files(run_root)
    planned = _load_plans(plan_files, findings)
    entries = _load_summaries(summary_files, findings)
    rows = _reconcile(planned, entries, findings)
    if not rows:
        findings.append(_finding("no_scheduled_trials", "the design plans no trials"))
    _grouping_findings(rows, findings)
    workers = sorted(
        {
            worker
            for worker in (_text(entry.get("worker")) for entry in entries)
            if worker is not None
        }
    )
    limitations = list(LIMITATIONS)
    if any(row["lesson"] is None for row in rows):
        limitations.append(
            "Some planned trials have no lesson or cell. The budget index "
            "places them in the ungrouped lesson."
        )
    document: dict[str, object] = {
        "schema_version": SCHEMA_VERSION,
        "command": command,
        "blocks": sorted(
            {cast("str", row["block_id"]) for row in rows}
            | {cast("str", entry["block_id"]) for entry in entries}
        ),
        "workers": workers,
        "summary_files": len(summary_files),
        "plan_files": len(plan_files),
        "totals": _totals(rows),
        "findings": findings,
        "slots": rows,
        "limitations": limitations,
    }
    if command == "report":
        document["arms"] = _arm_rows(rows)
        document["index"] = _index_rows(rows, errors=_has_errors(document))
    return document


def _cell(value: object) -> str:
    text = value if isinstance(value, str) else ("-" if value is None else str(value))
    return text.replace("|", "/") if text else "-"


def _fraction(rate: object) -> str:
    entry = _object(rate) or {}
    numerator = entry.get("numerator")
    denominator = entry.get("denominator")
    return f"{numerator}/{denominator}"


def _optional(value: object, suffix: str = "") -> str:
    if value is None:
        return "n/a"
    if isinstance(value, float):
        return f"{value:.1f}{suffix}"
    return f"{value}{suffix}"


def _slot_value(entry: object) -> str:
    item = _object(entry) or {}
    value = item.get("value")
    if value is None:
        return "n/a"
    return f"{_cell(value)} (slot {_cell(item.get('slot'))})"


def _finding_table(findings: Sequence[dict[str, object]]) -> list[str]:
    if not findings:
        return ["No finding."]
    lines = [
        "| Severity | Code | Block | Slot | Message |",
        "| --- | --- | --- | --- | --- |",
    ]
    for finding in findings:
        lines.append(
            "| "
            + " | ".join(
                [
                    _cell(finding.get("severity")),
                    _cell(finding.get("code")),
                    _cell(finding.get("block_id")),
                    _cell(finding.get("slot")),
                    _cell(finding.get("message")),
                ]
            )
            + " |"
        )
    return lines


def _validity(value: object) -> str:
    if value is True:
        return "valid"
    if value is False:
        return "invalid"
    return "n/a"


def _slot_table(rows: Sequence[dict[str, object]]) -> list[str]:
    lines = [
        "| Block | Slot | State | Arm | Lesson | Variant | Worker | Run | Valid | Outcome | Checks |",
        "| --- | ---: | --- | --- | --- | --- | --- | --- | --- | --- | ---: |",
    ]
    for row in rows:
        checks = (
            f"{_cell(row.get('checks_passed'))}/{_cell(row.get('checks_total'))}"
            if row.get("checks_total") is not None
            else "n/a"
        )
        lines.append(
            "| "
            + " | ".join(
                [
                    _cell(row.get("block_id")),
                    _cell(row.get("slot")),
                    _cell(row.get("state")),
                    _cell(row.get("arm")),
                    _cell(row.get("lesson")),
                    _cell(row.get("variant")),
                    _cell(row.get("worker")),
                    _cell(row.get("run_id")),
                    _validity(row.get("valid")),
                    _cell(row.get("outcome")),
                    checks,
                ]
            )
            + " |"
        )
    return lines


def _arm_table(arms: Sequence[dict[str, object]]) -> list[str]:
    lines = [
        "| Block | Arm | Planned | Recorded | Valid | Invalid | Fixed pass | Valid-only pass | Valid check rate | All check rate | Tokens median | Tokens total | Tokens per valid pass | Max failure tokens | Invalid tokens | Turns median | Turns total | Turns per valid pass | Max failure turns |",
        "| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    for arm in arms:
        measures = _object(arm.get("measures")) or {}
        all_measures = _object(measures.get("all")) or {}
        tokens = _object(all_measures.get("tokens_total")) or {}
        turns = _object(all_measures.get("turns")) or {}
        states = _object(arm.get("states")) or {}
        lines.append(
            "| "
            + " | ".join(
                [
                    _cell(arm.get("block_id")),
                    _cell(arm.get("arm")),
                    _cell(arm.get("planned")),
                    _cell(states.get("recorded")),
                    _cell(arm.get("valid")),
                    _cell(arm.get("invalid")),
                    _fraction(arm.get("fixed_pass")),
                    _fraction(arm.get("valid_only_pass")),
                    _fraction(arm.get("valid_check_rate")),
                    _fraction(arm.get("all_check_rate")),
                    _optional(tokens.get("median")),
                    _optional(tokens.get("total")),
                    _optional(tokens.get("per_valid_pass")),
                    _slot_value(tokens.get("largest_failure")),
                    _optional(tokens.get("invalid_total")),
                    _optional(turns.get("median")),
                    _optional(turns.get("total")),
                    _optional(turns.get("per_valid_pass")),
                    _slot_value(turns.get("largest_failure")),
                ]
            )
            + " |"
        )
    return lines


def _index_table(index: Sequence[dict[str, object]]) -> list[str]:
    lines = [
        "| Block | Lesson | Status | Reason | Token ratio | Turn ratio | Correlation | w=0.25 | w=0.50 | w=0.75 | Direction |",
        "| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |",
    ]
    for entry in index:
        by_weight = {
            cast("float", item["weight"]): item["index"]
            for item in cast("list[dict[str, object]]", entry.get("weights") or [])
        }
        lines.append(
            "| "
            + " | ".join(
                [
                    _cell(entry.get("block_id")),
                    _cell(entry.get("lesson")),
                    _cell(entry.get("status")),
                    _cell(entry.get("reason")),
                    _optional(entry.get("token_ratio")),
                    _optional(entry.get("turn_ratio")),
                    _optional(entry.get("correlation")),
                    _optional(by_weight.get(0.25)),
                    _optional(by_weight.get(0.5)),
                    _optional(by_weight.get(0.75)),
                    _cell(entry.get("direction")),
                ]
            )
            + " |"
        )
    return lines


def render_markdown(document: dict[str, object]) -> str:
    """Render one Markdown page from a JSON report document."""
    command = _text(document.get("command")) or "report"
    totals = _object(document.get("totals")) or {}
    lines = [
        f"# Localpowers evaluation {command}",
        "",
        (
            "This page is generated from the JSON document of schema version "
            f"{_cell(document.get('schema_version'))}. Lower values mean less "
            "resource use for the budget index. The index has no monetary unit."
        ),
        "",
        "## Reconciliation",
        "",
        "| Scheduled | Recorded | Missing record | Unstarted | Valid | Invalid |",
        "| ---: | ---: | ---: | ---: | ---: | ---: |",
        "| "
        + " | ".join(
            [
                _cell(totals.get("scheduled")),
                _cell(totals.get("recorded")),
                _cell(totals.get("missing_record")),
                _cell(totals.get("unstarted")),
                _cell(totals.get("valid")),
                _cell(totals.get("invalid")),
            ]
        )
        + " |",
        "",
        "## Findings",
        "",
    ]
    lines += _finding_table(cast("list[dict[str, object]]", document["findings"]))
    lines += ["", "## Planned trials", ""]
    lines += _slot_table(cast("list[dict[str, object]]", document["slots"]))
    arms = document.get("arms")
    if isinstance(arms, list):
        lines += ["", "## Arms", ""]
        lines += _arm_table(cast("list[dict[str, object]]", arms))
    index = document.get("index")
    if isinstance(index, list) and index:
        lines += [
            "",
            "## Budget index",
            "",
            (
                "The control index is 100. A treatment index below 100 means "
                "less resource use. A tradeoff means that the weight changes "
                "the direction. A suppressed index gives no direction."
            ),
            "",
        ]
        lines += _index_table(cast("list[dict[str, object]]", index))
    lines += ["", "## Limitations", ""]
    for item in cast("list[str]", document["limitations"]):
        lines.append(f"- {item}")
    return "\n".join(lines) + "\n"


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="python -m localpowers",
        description="Reconcile trial schedules with worker summaries.",
    )
    parser.add_argument(
        "command",
        choices=("audit", "report"),
        help="Audit the reconciliation or report statistics for each arm.",
    )
    parser.add_argument(
        "--design",
        required=True,
        type=Path,
        help="A plan file, or a directory of plan-worker-*.json files.",
    )
    parser.add_argument(
        "--run-root",
        required=True,
        type=Path,
        help="A directory of worker-*/counted-summary.json files, or one summary.",
    )
    parser.add_argument(
        "--format",
        choices=("json", "markdown"),
        default="json",
        help="The output format. The default is versioned JSON.",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Run the audit or the report and return an exit code."""
    args = _parser().parse_args(argv)
    try:
        document = build_report(args.design, args.run_root, command=args.command)
    except ValueError as error:
        print(f"localpowers {args.command}: {error}")
        return 1
    if args.format == "markdown":
        print(render_markdown(document), end="")
    else:
        print(json.dumps(document, indent=2, sort_keys=True))
    if args.command == "audit" and _has_errors(document):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
