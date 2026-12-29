"""Reconcile frozen schedules with runner state and Satyrn Evals records."""

from __future__ import annotations

import argparse
import json
import math
import statistics
from pathlib import Path
from typing import TYPE_CHECKING, cast

from localpowers.identity import (
    compare_identity,
    design_digest,
    normalize_expected,
    observe_record,
    proof_exception_errors,
    required_expected_errors,
)
from localpowers.public_record import (
    MEASURES,
    contract_matches,
    object_value,
    scorecard_fields,
    summarize_record,
    validate_record,
)

if TYPE_CHECKING:
    from collections.abc import Sequence

SCHEMA_VERSION: int = 2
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

MIN_ARMS_FOR_STATEMENT: int = 2
"""The fewest arms that give a directional statement."""

MIN_CONCENTRATION_FAILURES: int = 2
"""The fewest failures that give a worker concentration warning."""

INDEX_MEASURES: tuple[str, ...] = ("tokens_total", "turns")
"""The two measurements of the budget index."""

LIMITATIONS: tuple[str, ...] = (
    (
        "The CLI validates the public record fields that the Satyrn Evals "
        "schema defines. Native library and installed source digests use the "
        "local identity-evidence.json sidecar until Satyrn Evals records them."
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

_WARNINGS: frozenset[str] = frozenset(
    {
        "missing_case_id",
        "invalid_pass_claim",
        "missing_measurement",
        "missing_mechanism_telemetry",
        "mechanism_not_observed",
        "worker_concentration",
        "shared_arm_label_across_blocks",
        "proof_exception_recorded",
    }
)

IDENTITY_FLAT_FIELDS: tuple[str, ...] = (
    "case",
    "case_sha256",
    "instruction_sha256",
    "arm",
    "command_sha256",
    "inputs_sha256",
    "effective_sha256",
    "model",
    "agent",
    "weights_sha256",
    "model_sha256",
    "host_profile_sha256",
    "model_profile_sha256",
    "native_library_sha256",
    "installed_sources_sha256",
    "effective_tools",
    "tool_allowlist",
    "sampling",
    "seed",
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
    return {
        "code": code,
        "severity": severity,
        "message": message,
        "block_id": where.get("block_id"),
        "slot": where.get("slot"),
    }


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
    items = _texts(run)
    for index, item in enumerate(items):
        if item == "--case":
            return items[index + 1] if index + 1 < len(items) else None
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


def _read_json(path: Path) -> object:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as error:
        raise ValueError(f"cannot read {path.name}: invalid JSON") from error
    except OSError as error:
        raise ValueError(f"cannot read {path.name}: {error.strerror}") from error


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


def _comparison_declarations(
    plan: dict[str, object], findings: list[dict[str, object]]
) -> dict[str, dict[str, object]]:
    raw = plan.get("comparisons")
    entries: list[dict[str, object]] = []
    if isinstance(raw, list):
        for item in cast("list[object]", raw):
            entry = _object(item)
            if entry is not None and (
                _text(entry.get("id")) is not None and _text(entry.get("id")) != ""
            ):
                entries.append(entry)
    elif isinstance(raw, dict):
        for key, value in cast("dict[str, object]", raw).items():
            entry = _object(value)
            if entry is not None:
                entries.append({"id": key, **entry})
    result: dict[str, dict[str, object]] = {}
    for entry in entries:
        key = _text(entry.get("id"))
        if key is None:
            findings.append(
                _finding(
                    "invalid_plan",
                    "each approved comparison needs a non-empty id",
                )
            )
            continue
        result[key] = dict(entry)
    return result


def _plan_metadata(plan: dict[str, object]) -> dict[str, object]:
    keys = (
        "block_label",
        "comparison",
        "lesson",
        "cell",
        "case",
        "case_sha256",
        "qualified_task",
        "grading_contract",
        "design_sha256",
    )
    return {key: plan[key] for key in keys if key in plan}


def _merge_plan_context(  # noqa: PLR0912 - one merge of all plan metadata
    raw_plans: Sequence[tuple[dict[str, object], str | None]],
    findings: list[dict[str, object]],
) -> dict[str, object]:
    comparisons: dict[str, dict[str, object]] = {}
    block_meta: dict[str, dict[str, object]] = {}
    block_labels: dict[str, str] = {}
    exceptions: list[dict[str, object]] = []
    design_digests: dict[str, set[str]] = {}
    declared_digests: set[str] = set()
    for plan, source_worker in raw_plans:
        block_id = _text(plan.get("block_id"))
        if block_id is None:
            continue
        design_digests.setdefault(block_id, set()).add(design_digest(plan))
        declared = _text(plan.get("design_sha256"))
        if declared is not None:
            declared_digests.add(declared)
        label = _text(plan.get("block_label"))
        if label is not None and label != "":
            previous = block_labels.get(label)
            if previous is not None and previous != block_id:
                findings.append(
                    _finding(
                        "duplicate_block_label",
                        f"block label {label!r} is used by blocks "
                        f"{previous} and {block_id}",
                        block_id=block_id,
                    )
                )
            else:
                block_labels[label] = block_id
        metadata = _plan_metadata(plan)
        previous_meta = block_meta.get(block_id)
        if previous_meta is None:
            block_meta[block_id] = metadata
        else:
            for key, value in metadata.items():
                if key in previous_meta and previous_meta[key] != value:
                    findings.append(
                        _finding(
                            "duplicate_block_label",
                            f"block {block_id} plan files disagree on {key}",
                            block_id=block_id,
                        )
                    )
                else:
                    previous_meta[key] = value
        declarations = _comparison_declarations(plan, findings)
        for key, entry in declarations.items():
            previous_entry = comparisons.get(key)
            if previous_entry is not None and previous_entry != entry:
                findings.append(
                    _finding(
                        "comparison_declaration_conflict",
                        f"comparison {key} has conflicting declarations",
                        block_id=block_id,
                    )
                )
            else:
                comparisons[key] = entry
        exception = plan.get("proof_exception")
        if exception is not None:
            if proof_exception_errors(exception):
                findings.append(
                    _finding(
                        "invalid_proof_exception",
                        "proof_exception must have a YYYY-MM-DD date and a reason",
                        block_id=block_id,
                    )
                )
            else:
                exceptions.append(
                    {
                        "block_id": block_id,
                        "plan_worker": source_worker,
                        "exception": exception,
                    }
                )
    return {
        "comparisons": comparisons,
        "block_meta": block_meta,
        "exceptions": exceptions,
        "design_digests": design_digests,
        "declared_design_sha256": declared_digests,
    }


def _load_plans(
    files: Sequence[Path], findings: list[dict[str, object]]
) -> tuple[list[dict[str, object]], dict[str, object]]:
    raw_plans: list[tuple[dict[str, object], str | None, str | None]] = []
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
        raw_plans.append((plan, _plan_worker(path), block_id))
    context = _merge_plan_context(
        [(plan, source) for plan, source, _ in raw_plans], findings
    )
    comparisons = cast("dict[str, dict[str, object]]", context["comparisons"])
    planned: list[dict[str, object]] = []
    seen: set[tuple[str, int]] = set()
    for plan, source_worker, block_id in raw_plans:
        raw_slots = cast("list[object]", plan["slots"])
        declared = _text(plan.get("worker")) or source_worker
        for raw_slot in raw_slots:
            slot = _object(raw_slot)
            if slot is None:
                findings.append(
                    _finding(
                        "invalid_plan",
                        "each planned slot must be an object",
                        block_id=block_id or "",
                    )
                )
                continue
            number = slot.get("slot")
            if isinstance(number, bool) or not isinstance(number, int):
                findings.append(
                    _finding(
                        "invalid_plan",
                        "each planned slot needs an integer slot number",
                        block_id=block_id or "",
                    )
                )
                continue
            if (block_id or "", number) in seen:
                findings.append(
                    _finding(
                        "duplicate_plan_slot",
                        f"block {block_id} plans slot {number} more than once",
                        block_id=block_id,
                        slot=number,
                    )
                )
                continue
            seen.add((block_id or "", number))
            planned.append(
                _planned_slot(
                    block_id or "",
                    number,
                    slot,
                    plan,
                    declared,
                    comparisons,
                    findings,
                )
            )
    return planned, context


def _slot_expected(
    slot: dict[str, object],
    plan: dict[str, object],
    *,
    case: str | None,
    arm: str,
) -> dict[str, object]:
    expected: dict[str, object] = {}
    nested = _object(slot.get("expected"))
    if nested is not None:
        expected.update(nested)
    plan_expected = _object(plan.get("expected"))
    if plan_expected is not None:
        for key, value in plan_expected.items():
            expected.setdefault(key, value)
    for field in IDENTITY_FLAT_FIELDS:
        if field in slot:
            expected[field] = slot[field]
    if case is not None:
        expected.setdefault("case", case)
    expected.setdefault("arm", arm)
    if "sampling" not in expected and "seed" in expected:
        expected["sampling"] = None
    normalized = normalize_expected(expected)
    if isinstance(normalized.get("sampling"), dict):
        sampling = cast("dict[str, object]", normalized["sampling"])
        if "seed" in normalized and "seed" not in sampling:
            sampling["seed"] = normalized["seed"]
    return normalized


def _configured_mechanisms(slot: dict[str, object]) -> list[dict[str, object]]:
    mechanisms: list[dict[str, object]] = []
    raw = slot.get("mechanisms")
    if isinstance(raw, list):
        for item in cast("list[object]", raw):
            entry = _object(item)
            if entry is not None:
                name = _text(entry.get("name"))
                metric = _text(entry.get("metric"))
                if (
                    name is not None
                    and name != ""
                    and metric is not None
                    and metric != ""
                ):
                    mechanisms.append({"name": name, "metric": metric})
    run = _texts(slot.get("run"))
    flag_map = {
        "--completion-followups": ("completion_followups", "followups"),
    }
    for flag, (name, metric) in flag_map.items():
        if flag in run and not any(item["name"] == name for item in mechanisms):
            mechanisms.append({"name": name, "metric": metric})
    return mechanisms


def _planned_slot(  # noqa: PLR0913, PLR0917 - one schedule slot has many identity fields
    block_id: str,
    number: int,
    slot: dict[str, object],
    plan: dict[str, object],
    declared: str | None,
    comparisons: dict[str, dict[str, object]],
    findings: list[dict[str, object]],
) -> dict[str, object]:
    lesson, variant = _group_fields(slot)
    case = _text(slot.get("case")) or _case_from_run(slot.get("run"))
    if case is None:
        findings.append(
            _finding(
                "missing_case_id",
                f"planned slot {number} has no case id after --case",
                block_id=block_id,
                slot=number,
            )
        )
    arm = _text(slot.get("arm")) or "unlabelled"
    comparison = (
        _text(slot.get("comparison"))
        or _text(plan.get("comparison"))
        or lesson
        or "ungrouped"
    )
    declaration = comparisons.get(comparison) or {}
    qualified_task = (
        _text(slot.get("qualified_task"))
        or _text(plan.get("qualified_task"))
        or _text(declaration.get("qualified_task"))
    )
    contract = (
        slot.get("grading_contract")
        if slot.get("grading_contract") is not None
        else plan.get("grading_contract")
        if plan.get("grading_contract") is not None
        else declaration.get("grading_contract")
    )
    expected = _slot_expected(slot, plan, case=case, arm=arm)
    return {
        "block_id": block_id,
        "slot": number,
        "trial_id": f"{block_id}:{number}",
        "arm": arm,
        "case": case,
        "lesson": lesson,
        "variant": variant,
        "comparison": comparison,
        "qualified_task": qualified_task,
        "grading_contract": contract,
        "worker": _text(slot.get("worker")) or declared,
        "run_id": _text(slot.get("run_id")) or _text(slot.get("record_id")),
        "expected": expected,
        "mechanisms": _configured_mechanisms(slot),
        "has_expected_fields": bool(
            _object(slot.get("expected"))
            or any(field in slot for field in IDENTITY_FLAT_FIELDS)
        ),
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
) -> tuple[dict[str, float | None], list[str], dict[str, str]]:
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
    telemetry: dict[str, str] = {}
    for name, _ in MEASURES:
        if name not in raw or raw[name] is None:
            measurements[name] = None
            telemetry[name] = "missing"
            continue
        value, bad = _resource(raw[name])
        if bad:
            invalid.append(name)
            telemetry[name] = "invalid"
        else:
            telemetry[name] = "measured"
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
    return measurements, invalid, telemetry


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
    record_path = _text(slot.get("record_path"))
    run_id = _run_id(record_path)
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
    measurements, invalid, telemetry = _measurements(slot, findings, block_id, number)
    return {
        "source": "summary",
        "block_id": block_id,
        "slot": number,
        "arm": _text(slot.get("arm")) or "unlabelled",
        "case": _text(slot.get("case")),
        "lesson": lesson,
        "variant": variant,
        "worker": worker,
        "run_id": run_id,
        "record_path": record_path,
        "status": _text(slot.get("status")),
        "mechanical_status": mechanical,
        "valid": mechanical == "valid",
        "outcome": _text(slot.get("outcome")),
        "checks_ok": checks_ok,
        "checks_passed": checks_passed,
        "checks_total": checks_total,
        "measurements": measurements,
        "invalid_measurements": invalid,
        "measurement_telemetry": telemetry,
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


def _mechanism_rows(
    planned: dict[str, object],
    summary: dict[str, object] | None,
    findings: list[dict[str, object]],
    *,
    state: str,
) -> list[dict[str, object]]:
    mechanisms = cast("list[dict[str, object]]", planned.get("mechanisms") or [])
    if not mechanisms:
        return []
    measurements = (
        object_value(summary.get("measurements")) if summary is not None else None
    ) or {}
    telemetry = (
        object_value(summary.get("measurement_telemetry"))
        if summary is not None
        else None
    ) or {}
    block_id = cast("str", planned["block_id"])
    number = cast("int", planned["slot"])
    rows: list[dict[str, object]] = []
    for mechanism in mechanisms:
        metric = cast("str", mechanism.get("metric"))
        name = cast("str", mechanism.get("name"))
        if state not in {"recorded", "invalid", "incomplete"}:
            rows.append(
                {
                    "name": name,
                    "metric": metric,
                    "value": None,
                    "status": "not_run",
                }
            )
            continue
        value = _num(measurements.get(metric))
        telemetry_status = _text(telemetry.get(metric)) or "missing"
        if value is None:
            status = "missing_telemetry"
            findings.append(
                _finding(
                    "missing_mechanism_telemetry",
                    f"slot {number} configures {name} but the {metric} "
                    "telemetry is missing",
                    block_id=block_id,
                    slot=number,
                )
            )
        elif value == 0:
            status = "measured_zero"
            findings.append(
                _finding(
                    "mechanism_not_observed",
                    f"slot {number} configures {name} but the measured "
                    f"{metric} value is zero",
                    block_id=block_id,
                    slot=number,
                )
            )
        else:
            status = "acted"
        rows.append(
            {
                "name": name,
                "metric": metric,
                "value": value,
                "telemetry": telemetry_status,
                "status": status,
            }
        )
    return rows


def _legacy_row(
    planned: dict[str, object],
    entry: dict[str, object],
    findings: list[dict[str, object]],
) -> dict[str, object]:
    _field_findings(planned, entry, findings)
    block_id = cast("str", planned["block_id"])
    number = cast("int", planned["slot"])
    if entry.get("run_id") is None:
        findings.append(
            _finding(
                "started_without_record",
                f"planned slot {number} has a summary entry with no record path",
                block_id=block_id,
                slot=number,
            )
        )
        return _planned_row(
            planned,
            state="started_without_record",
            worker=entry.get("worker"),
            findings=findings,
        )
    mechanical = _text(entry.get("mechanical_status"))
    outcome = _text(entry.get("outcome"))
    if mechanical not in {"valid", "invalid"}:
        state = "incomplete"
        valid: bool | None = None
    elif mechanical == "invalid":
        state = "invalid"
        valid = False
    else:
        state = "recorded"
        valid = True
    passed = state == "recorded" and outcome == "passed"
    checks_passed = _num(entry.get("checks_passed"))
    checks_total = _num(entry.get("checks_total"))
    if state == "invalid" and outcome == "passed":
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
        state == "recorded"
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
    measurements = cast("dict[str, object]", entry.get("measurements") or {})
    missing = [
        name
        for name, _ in MEASURES
        if measurements.get(name) is None and name not in invalid_measurements
    ]
    if missing and state in {"recorded", "invalid"}:
        findings.append(
            _finding(
                "missing_measurement",
                f"slot {number} has no measurement for {', '.join(missing)}",
                block_id=block_id,
                slot=number,
            )
        )
    row = _planned_row(
        planned,
        state=state,
        worker=entry.get("worker"),
        run_id=entry.get("run_id"),
        findings=findings,
    )
    row.update(
        {
            "valid": valid,
            "outcome": outcome,
            "passed": passed,
            "checks_passed": checks_passed,
            "checks_total": checks_total,
            "failed_checks": [],
            "measurements": entry.get("measurements"),
            "measurement_telemetry": entry.get("measurement_telemetry"),
            "invalid_measurements": entry.get("invalid_measurements"),
            "mechanisms": _mechanism_rows(planned, entry, findings, state=state),
        }
    )
    return row


def _reconcile_legacy(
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
            rows.append(_planned_row(item, state="unstarted", findings=findings))
            continue
        rows.append(_legacy_row(item, entry, findings))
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


def _planned_row(  # noqa: PLR0913 - one reconciled row needs its context
    planned: dict[str, object],
    *,
    state: str,
    worker: object = None,
    run_id: object = None,
    findings: list[dict[str, object]] | None = None,
    summary_for_mechanism: dict[str, object] | None = None,
) -> dict[str, object]:
    mechanisms = _mechanism_rows(
        planned,
        summary_for_mechanism,
        findings if findings is not None else [],
        state=state,
    )
    return {
        "block_id": planned.get("block_id"),
        "slot": planned.get("slot"),
        "trial_id": planned.get("trial_id"),
        "comparison": planned.get("comparison"),
        "state": state,
        "arm": planned.get("arm"),
        "case": planned.get("case"),
        "case_sha256": planned.get(
            "case_sha256",
            cast("dict[str, object]", planned.get("expected") or {}).get("case_sha256"),
        ),
        "lesson": planned.get("lesson"),
        "variant": planned.get("variant"),
        "worker": worker,
        "planned_worker": planned.get("worker"),
        "run_id": run_id,
        "valid": None,
        "mechanical_status": None,
        "check_status": None,
        "outcome": None,
        "passed": None,
        "checks_passed": None,
        "checks_total": None,
        "failed_checks": [],
        "measurements": None,
        "measurement_telemetry": None,
        "invalid_measurements": None,
        "mechanisms": mechanisms,
        "scorecard": None,
    }


def _discover_inputs(run_root: Path) -> dict[str, object]:
    summaries: list[Path] = []
    records: list[Path] = []
    runner_states: list[Path] = []
    freezes: list[Path] = []
    if run_root.is_file():
        name = run_root.name
        if name == "result.json":
            records = [run_root]
        elif name.startswith("slot-") and name.endswith(".json"):
            runner_states = [run_root]
        elif name == "design-freeze.json":
            freezes = [run_root]
        else:
            summaries = [run_root]
    elif run_root.is_dir():
        summaries = sorted(run_root.glob("worker-*/counted-summary.json"))
        if not summaries and (run_root / "counted-summary.json").is_file():
            summaries = [run_root / "counted-summary.json"]
        records = sorted(
            {
                *run_root.glob("runs/*/result.json"),
                *run_root.glob("worker-*/runs/*/result.json"),
            }
        )
        runner_states = sorted(run_root.glob("*/slot-*.json"))
        freezes = sorted(run_root.glob("*/design-freeze.json"))
    else:
        raise ValueError(f"run root not found: {run_root.name}")
    if runner_states or freezes:
        mode = "runner_state"
    elif records:
        mode = "public_records"
    else:
        mode = "legacy_summary"
    return {
        "mode": mode,
        "summary_files": summaries,
        "record_files": records,
        "runner_state_files": runner_states,
        "freeze_files": freezes,
    }


def _load_public_records(
    files: Sequence[Path], findings: list[dict[str, object]]
) -> dict[str, dict[str, object]]:
    records: dict[str, dict[str, object]] = {}
    for path in files:
        try:
            raw = _read_json(path)
        except ValueError as error:
            findings.append(_finding("invalid_public_record", str(error)))
            continue
        obj = _object(raw)
        raw_run_id = _text(obj.get("run_id")) if obj is not None else None
        parent_run_id = path.parent.name
        run_id = raw_run_id or parent_run_id
        if raw_run_id is not None and raw_run_id != parent_run_id:
            findings.append(
                _finding(
                    "record_id_mismatch",
                    f"public record run id {raw_run_id} differs from its "
                    f"directory name {parent_run_id}",
                )
            )
        errors = validate_record(raw)
        if errors:
            findings.append(
                _finding(
                    "invalid_public_record",
                    f"public record {run_id} is invalid: {'; '.join(errors)}",
                )
            )
        if run_id in records:
            findings.append(
                _finding(
                    "duplicate_run_id",
                    f"public record run id {run_id} appears more than once",
                )
            )
            continue
        records[run_id] = {
            "run_id": run_id,
            "parent_run_id": parent_run_id,
            "path": path,
            "raw": obj or {},
            "errors": errors,
        }
    return records


def _load_runner_states(
    files: Sequence[Path], findings: list[dict[str, object]]
) -> list[dict[str, object]]:
    entries: list[dict[str, object]] = []
    for path in files:
        try:
            raw = _read_json(path)
        except ValueError as error:
            findings.append(_finding("invalid_summary", str(error)))
            continue
        state = _object(raw)
        if state is None:
            findings.append(
                _finding("invalid_summary", "runner state must be a JSON object")
            )
            continue
        block_id = _text(state.get("block_id"))
        number = state.get("slot")
        if block_id is None or isinstance(number, bool) or not isinstance(number, int):
            findings.append(
                _finding("invalid_summary", "runner state needs block_id and slot")
            )
            continue
        record_path = _text(state.get("record_path"))
        expected = _object(state.get("expected"))
        entries.append(
            {
                "source": "runner",
                "block_id": block_id,
                "slot": number,
                "arm": _text(state.get("arm")),
                "case": _text(state.get("case")),
                "lesson": _text(state.get("lesson")),
                "variant": _text(state.get("variant")),
                "worker": _text(state.get("worker")),
                "run_id": _run_id(record_path),
                "record_path": record_path,
                "entry_status": _text(state.get("status")),
                "expected": expected,
                "errors": [
                    item
                    for item in cast("list[object]", state.get("errors") or [])
                    if isinstance(item, str)
                ],
                "status": _text(state.get("status")),
                "mechanical_status": _text(state.get("mechanical_status")),
                "outcome": _text(state.get("outcome")),
            }
        )
    return entries


def _merge_links(
    summary_entries: Sequence[dict[str, object]],
    runner_entries: Sequence[dict[str, object]],
    planned: Sequence[dict[str, object]],
    findings: list[dict[str, object]],
) -> dict[tuple[str, int], dict[str, object]]:
    links: dict[tuple[str, int], dict[str, object]] = {}
    summary_index, rejected = _index_entries(summary_entries, findings)
    del rejected
    for position, entry in summary_index.items():
        links[position] = entry
    for entry in runner_entries:
        position = (cast("str", entry["block_id"]), cast("int", entry["slot"]))
        existing = links.get(position)
        if existing is not None:
            existing_run = _text(existing.get("run_id"))
            runner_run = _text(entry.get("run_id"))
            if (
                existing_run is not None
                and runner_run is not None
                and existing_run != runner_run
            ):
                findings.append(
                    _finding(
                        "duplicate_position",
                        f"two links disagree for block {position[0]} "
                        f"slot {position[1]}",
                        block_id=position[0],
                        slot=position[1],
                    )
                )
            merged = dict(entry)
            for key in ("worker", "arm", "case", "lesson", "variant", "expected"):
                if merged.get(key) is None:
                    merged[key] = existing.get(key)
            merged["summary"] = existing
            links[position] = merged
        else:
            links[position] = entry
    for item in planned:
        position = (cast("str", item["block_id"]), cast("int", item["slot"]))
        declared_run = _text(item.get("run_id"))
        existing = links.get(position)
        if existing is not None:
            existing_run = _text(existing.get("run_id"))
            if (
                declared_run is not None
                and existing_run is not None
                and declared_run != existing_run
            ):
                findings.append(
                    _finding(
                        "duplicate_run_id",
                        f"slot {item['slot']} run id {existing_run} disagrees "
                        f"with planned run id {declared_run}",
                        block_id=item["block_id"],
                        slot=item["slot"],
                    )
                )
            continue
        if declared_run is not None:
            links[position] = {
                "source": "plan",
                "block_id": item["block_id"],
                "slot": item["slot"],
                "worker": item.get("worker"),
                "arm": item.get("arm"),
                "case": item.get("case"),
                "lesson": item.get("lesson"),
                "variant": item.get("variant"),
                "run_id": declared_run,
                "record_path": None,
                "expected": item.get("expected"),
                "entry_status": None,
            }
    return links


def _expected_for_planned(
    planned: dict[str, object],
    link: dict[str, object] | None,
    findings: list[dict[str, object]],
) -> dict[str, object]:
    base = dict(cast("dict[str, object]", planned.get("expected") or {}))
    if link is not None:
        linked = object_value(link.get("expected"))
        if linked is not None:
            for key, value in linked.items():
                if key in base and base[key] != value:
                    findings.append(
                        _finding(
                            "expected_identity_conflict",
                            f"planned slot {planned['slot']} identity field "
                            f"{key} conflicts with the runner expectation",
                            block_id=planned["block_id"],
                            slot=planned["slot"],
                        )
                    )
                else:
                    base.setdefault(key, value)
    return normalize_expected(base)


def _estimated_contract(
    planned: dict[str, object], expected: dict[str, object]
) -> object:
    contract = planned.get("grading_contract")
    if contract is None:
        contract = expected.get("grading_contract")
    return contract


def _contract_errors(
    planned: dict[str, object],
    expected: dict[str, object],
    raw: dict[str, object],
    findings: list[dict[str, object]],
) -> bool:
    contract = _estimated_contract(planned, expected)
    if contract is None:
        findings.append(
            _finding(
                "missing_identity_evidence",
                f"slot {planned['slot']} has no grading contract in the design",
                block_id=planned["block_id"],
                slot=planned["slot"],
            )
        )
        return True
    if not contract_matches(contract, raw):
        findings.append(
            _finding(
                "grading_contract_mismatch",
                f"slot {planned['slot']} observed grading contract differs "
                "from the design contract",
                block_id=planned["block_id"],
                slot=planned["slot"],
            )
        )
        return True
    return False


def _record_identity_findings(
    planned: dict[str, object],
    expected: dict[str, object],
    raw: dict[str, object],
    record_entry: dict[str, object],
    findings: list[dict[str, object]],
) -> bool:
    block_id = cast("str", planned["block_id"])
    number = cast("int", planned["slot"])
    expected_errors = required_expected_errors(expected)
    if expected_errors:
        findings.append(
            _finding(
                "missing_identity_evidence",
                f"slot {number} lacks required design identity evidence: "
                + ", ".join(expected_errors),
                block_id=block_id,
                slot=number,
            )
        )
    observed, faults = observe_record(raw, cast("Path", record_entry["path"]).parent)
    missing, mismatches = compare_identity(expected, observed)
    problems = bool(expected_errors)
    for fault in faults:
        code = (
            "missing_identity_evidence"
            if "missing" in fault or "cannot read" in fault
            else "identity_mismatch"
        )
        findings.append(
            _finding(code, f"slot {number} {fault}", block_id=block_id, slot=number)
        )
        problems = True
    for message in missing:
        findings.append(
            _finding(
                "missing_identity_evidence",
                f"slot {number} {message}",
                block_id=block_id,
                slot=number,
            )
        )
        problems = True
    for message in mismatches:
        findings.append(
            _finding(
                "identity_mismatch",
                f"slot {number} {message}",
                block_id=block_id,
                slot=number,
            )
        )
        problems = True
    expected_run = _text(planned.get("run_id"))
    actual_run = _text(raw.get("run_id"))
    if (
        expected_run is not None
        and actual_run is not None
        and expected_run != actual_run
    ):
        findings.append(
            _finding(
                "record_id_mismatch",
                f"slot {number} public record run id {actual_run} differs "
                f"from planned run id {expected_run}",
                block_id=block_id,
                slot=number,
            )
        )
        problems = True
    return problems


def _public_row(
    planned: dict[str, object],
    record_entry: dict[str, object],
    expected: dict[str, object],
    link: dict[str, object] | None,
    findings: list[dict[str, object]],
) -> dict[str, object]:
    block_id = cast("str", planned["block_id"])
    number = cast("int", planned["slot"])
    raw = cast("dict[str, object]", record_entry["raw"])
    run_id = cast("str", record_entry["run_id"])
    summary = summarize_record(raw)
    link_fields = link or {}
    _field_findings(planned, link_fields, findings)
    runner_failure = _text(link_fields.get("entry_status")) in {
        "runner_error",
        "configuration_mismatch",
    }
    if runner_failure:
        findings.append(
            _finding(
                "runner_state_failure",
                f"slot {number} runner state records {link_fields.get('entry_status')}",
                block_id=block_id,
                slot=number,
            )
        )
    identity_problem = _record_identity_findings(
        planned, expected, raw, record_entry, findings
    )
    contract_problem = _contract_errors(planned, expected, raw, findings)
    validation_problem = bool(record_entry.get("errors"))
    parent_run_id = cast("str", record_entry["parent_run_id"])
    raw_run_id = _text(raw.get("run_id"))
    if raw_run_id is not None and raw_run_id != parent_run_id:
        validation_problem = True
    link_run_id = _text(link_fields.get("run_id"))
    if link_run_id is not None and link_run_id != run_id:
        findings.append(
            _finding(
                "record_id_mismatch",
                f"slot {number} link run id {link_run_id} differs from "
                f"record run id {run_id}",
                block_id=block_id,
                slot=number,
            )
        )
        validation_problem = True
    problem = (
        identity_problem
        or contract_problem
        or validation_problem
        or runner_failure
        or (
            summary.get("valid") is not True
            and summary.get("mechanical_status") not in {"valid", "invalid"}
        )
    )
    mechanical = _text(summary.get("mechanical_status"))
    outcome = _text(summary.get("outcome"))
    if problem:
        state = "incomplete"
        valid: bool | None = None
    elif mechanical == "invalid":
        state = "invalid"
        valid = False
    else:
        state = "recorded"
        valid = True
    passed = state == "recorded" and outcome == "passed"
    if state == "invalid" and outcome == "passed":
        findings.append(
            _finding(
                "invalid_pass_claim",
                f"slot {number} is mechanically invalid and claims a pass; it "
                "earns no valid pass",
                block_id=block_id,
                slot=number,
            )
        )
    measurements = object_value(summary.get("measurements")) or {}
    invalid_measurements = list(
        cast("list[object]", summary.get("invalid_measurements") or [])
    )
    telemetry_map = object_value(summary.get("measurement_telemetry")) or {}
    missing = [
        name
        for name, _ in MEASURES
        if measurements.get(name) is None
        and name not in invalid_measurements
        and telemetry_map.get(name) in {"missing", "invalid"}
    ]
    if missing and state in {"recorded", "invalid"}:
        findings.append(
            _finding(
                "missing_measurement",
                f"slot {number} has no measurement for {', '.join(missing)}",
                block_id=block_id,
                slot=number,
            )
        )
    row = _planned_row(
        planned,
        state=state,
        worker=link_fields.get("worker") or planned.get("worker"),
        run_id=run_id,
        findings=findings,
        summary_for_mechanism=summary,
    )
    row.update(
        {
            "valid": valid,
            "mechanical_status": mechanical,
            "check_status": summary.get("check_status"),
            "outcome": outcome,
            "passed": passed,
            "checks_passed": summary.get("checks_passed"),
            "checks_total": summary.get("checks_total"),
            "failed_checks": summary.get("failed_checks"),
            "measurements": summary.get("measurements"),
            "measurement_telemetry": summary.get("measurement_telemetry"),
            "invalid_measurements": invalid_measurements,
            "started_at": summary.get("started_at"),
            "case_sha256": summary.get("case_sha256") or planned.get("case_sha256"),
            "model": summary.get("model"),
            "model_sha256": summary.get("model_sha256"),
            "agent_name": (object_value(summary.get("agent")) or {}).get("name"),
            "agent_version": (object_value(summary.get("agent")) or {}).get("version"),
            "agent_model": (object_value(summary.get("agent")) or {}).get("model"),
            "agent_reasoning": (object_value(summary.get("agent")) or {}).get(
                "reasoning"
            ),
            "host_profile_sha256": (object_value(summary.get("sandbox")) or {}).get(
                "host_profile_sha256"
            ),
            "command_sha256": (object_value(summary.get("configuration")) or {}).get(
                "command_sha256"
            ),
            "inputs_sha256": (object_value(summary.get("configuration")) or {}).get(
                "inputs_sha256"
            ),
            "effective_sha256": (object_value(summary.get("configuration")) or {}).get(
                "effective_sha256"
            ),
            "contract_sha256": summary.get("grading_contract_sha256"),
            "scorecard": scorecard_fields(raw, run_id, arm=cast("str", planned["arm"])),
        }
    )
    return row


def _reconcile_public(
    planned: Sequence[dict[str, object]],
    records: dict[str, dict[str, object]],
    links: dict[tuple[str, int], dict[str, object]],
    findings: list[dict[str, object]],
) -> tuple[list[dict[str, object]], set[str]]:
    consumed: set[str] = set()
    rows: list[dict[str, object]] = []
    planned_positions = {
        (cast("str", item["block_id"]), cast("int", item["slot"]), item["trial_id"])
        for item in planned
    }
    del planned_positions
    for item in planned:
        position = (cast("str", item["block_id"]), cast("int", item["slot"]))
        link = links.get(position)
        expected = _expected_for_planned(item, link, findings)
        record_id = _text(link.get("run_id")) if link is not None else None
        record_entry = records.get(record_id) if record_id is not None else None
        if link is None:
            if expected:
                errors = required_expected_errors(expected)
                if errors:
                    findings.append(
                        _finding(
                            "missing_identity_evidence",
                            f"slot {item['slot']} lacks required design identity "
                            "evidence: " + ", ".join(errors),
                            block_id=item["block_id"],
                            slot=item["slot"],
                        )
                    )
            findings.append(
                _finding(
                    "unstarted_trial",
                    f"planned slot {item['slot']} has no summary entry",
                    block_id=item["block_id"],
                    slot=item["slot"],
                )
            )
            rows.append(
                _planned_row(
                    item,
                    state="unstarted",
                    findings=findings,
                )
            )
            continue
        if record_entry is None:
            status = _text(link.get("entry_status"))
            if status in {"runner_error", "configuration_mismatch"}:
                findings.append(
                    _finding(
                        "runner_state_failure",
                        f"slot {item['slot']} runner state records {status}",
                        block_id=item["block_id"],
                        slot=item["slot"],
                    )
                )
                rows.append(
                    _planned_row(
                        item,
                        state="incomplete",
                        worker=link.get("worker"),
                        run_id=record_id,
                        findings=findings,
                        summary_for_mechanism=_object(link.get("summary")),
                    )
                )
            else:
                findings.append(
                    _finding(
                        "started_without_record",
                        f"planned slot {item['slot']} has no public record",
                        block_id=item["block_id"],
                        slot=item["slot"],
                    )
                )
                rows.append(
                    _planned_row(
                        item,
                        state="started_without_record",
                        worker=link.get("worker"),
                        run_id=record_id,
                        findings=findings,
                        summary_for_mechanism=_object(link.get("summary")),
                    )
                )
            continue
        consumed.add(cast("str", record_entry["run_id"]))
        rows.append(_public_row(item, record_entry, expected, link, findings))
    for run_id in records:
        if run_id not in consumed:
            findings.append(
                _finding(
                    "unexpected_record",
                    f"public record run id {run_id} has no planned link",
                )
            )
    return rows, consumed


def _comparison_findings(
    planned: Sequence[dict[str, object]],
    rows: Sequence[dict[str, object]],
    context: dict[str, object],
    findings: list[dict[str, object]],
) -> None:
    declarations = cast("dict[str, dict[str, object]]", context["comparisons"])
    groups: dict[str, list[dict[str, object]]] = {}
    for item in planned:
        key = _text(item.get("comparison")) or "ungrouped"
        groups.setdefault(key, []).append(item)
    for comparison, items in sorted(groups.items()):
        cases = {
            case
            for item in items
            if (case := _text(item.get("case"))) is not None and case != ""
        }
        declaration = declarations.get(comparison)
        contracts: set[object] = set()
        for item in items:
            contract = item.get("grading_contract")
            if contract is not None:
                contracts.add(
                    json.dumps(contract, sort_keys=True)
                    if isinstance(contract, dict)
                    else contract
                )
            if declaration is not None:
                declared_contract = declaration.get("grading_contract")
                if (
                    contract is not None
                    and declared_contract is not None
                    and contract != declared_contract
                ):
                    findings.append(
                        _finding(
                            "grading_contract_mismatch",
                            f"slot {item['slot']} grading contract differs from "
                            f"comparison {comparison}",
                            block_id=item["block_id"],
                            slot=item["slot"],
                        )
                    )
                if (
                    declaration.get("qualified_task") is not None
                    and item.get("qualified_task") is not None
                    and item.get("qualified_task") != declaration.get("qualified_task")
                ):
                    findings.append(
                        _finding(
                            "comparison_contract_mismatch",
                            f"slot {item['slot']} qualified task differs from "
                            f"comparison {comparison}",
                            block_id=item["block_id"],
                            slot=item["slot"],
                        )
                    )
        if len(contracts) > 1:
            findings.append(
                _finding(
                    "grading_contract_mismatch",
                    f"comparison {comparison} has more than one grading contract",
                )
            )
        declaration_task = (
            _text(declaration.get("qualified_task"))
            if declaration is not None
            else None
        )
        if len(cases) > 1 and (
            declaration is None
            or declaration_task is None
            or declaration_task == ""
            or declaration.get("grading_contract") is None
        ):
            findings.append(
                _finding(
                    "unapproved_cross_case_comparison",
                    f"comparison {comparison} uses more than one case id "
                    "without an approved common task and grading contract",
                )
            )
    del rows


def _grouping_findings(
    rows: Sequence[dict[str, object]], findings: list[dict[str, object]]
) -> None:
    combos: dict[tuple[str, str], set[tuple[str | None, str, str | None]]] = {}
    variant_arms: dict[tuple[str, str], dict[str, set[str]]] = {}
    arms_by_label: dict[str, set[str]] = {}
    for row in rows:
        block_id = cast("str", row["block_id"])
        arm = _text(row.get("arm")) or "unlabelled"
        case = _text(row.get("case"))
        lesson = _text(row.get("lesson")) or "ungrouped"
        variant = _text(row.get("variant"))
        combos.setdefault((block_id, arm), set()).add((case, lesson, variant))
        arms_by_label.setdefault(arm, set()).add(block_id)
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
    for arm, blocks in sorted(arms_by_label.items()):
        if len(blocks) > 1:
            findings.append(
                _finding(
                    "shared_arm_label_across_blocks",
                    f"arm label {arm} appears in blocks "
                    f"{', '.join(sorted(blocks))}; the arms stay separate",
                )
            )


def _totals(rows: Sequence[dict[str, object]]) -> dict[str, int]:
    return {
        "scheduled": len(rows),
        "recorded": sum(1 for row in rows if row["state"] == "recorded"),
        "invalid": sum(1 for row in rows if row["state"] == "invalid"),
        "incomplete": sum(1 for row in rows if row["state"] == "incomplete"),
        "started_without_record": sum(
            1 for row in rows if row["state"] == "started_without_record"
        ),
        "unstarted": sum(1 for row in rows if row["state"] == "unstarted"),
        "valid": sum(
            1 for row in rows if row["state"] == "recorded" and row.get("valid") is True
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
        "numerator": total,
        "denominator": len(numbers),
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
    invalid_rows = [row for row in all_rows if row.get("state") == "invalid"]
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
        worker = (
            _text(row.get("worker"))
            or _text(row.get("planned_worker"))
            or ("unassigned")
        )
        groups.setdefault(worker, []).append(row)
    result: list[dict[str, object]] = []
    for worker, group in sorted(groups.items()):
        recorded = [row for row in group if row["state"] == "recorded"]
        invalid = [row for row in group if row["state"] == "invalid"]
        result.append(
            {
                "worker": worker,
                "planned": len(group),
                "recorded": len(recorded) + len(invalid),
                "valid": sum(1 for row in recorded if row.get("valid") is True),
                "invalid": len(invalid),
                "incomplete": sum(1 for row in group if row["state"] == "incomplete"),
                "started_without_record": sum(
                    1 for row in group if row["state"] == "started_without_record"
                ),
                "unstarted": sum(1 for row in group if row["state"] == "unstarted"),
                "passed": sum(1 for row in recorded if row.get("passed") is True),
                "failed": sum(
                    1
                    for row in recorded
                    if row.get("state") == "recorded" and row.get("passed") is not True
                ),
                "failures": len(invalid)
                + sum(
                    1
                    for row in recorded
                    if row.get("state") == "recorded" and row.get("passed") is not True
                ),
            }
        )
    return result


def _arm_rows(rows: Sequence[dict[str, object]]) -> list[dict[str, object]]:
    groups: dict[tuple[str, ...], list[dict[str, object]]] = {}
    for row in rows:
        key = (
            cast("str", row["block_id"]),
            _text(row.get("comparison")) or "",
            cast("str", row["arm"]),
            _text(row.get("case")) or "",
            _text(row.get("lesson")) or "",
            _text(row.get("variant")) or "",
        )
        groups.setdefault(key, []).append(row)
    arms: list[dict[str, object]] = []
    for key, group in sorted(groups.items()):
        block_id, comparison, arm, case, lesson, variant = key
        recorded_rows = [
            row for row in group if row["state"] in {"recorded", "invalid"}
        ]
        valid_rows = [
            row
            for row in recorded_rows
            if row["state"] == "recorded" and row.get("valid") is True
        ]
        mechanism_summary: dict[str, int] = {}
        for row in group:
            for mechanism in cast(
                "list[dict[str, object]]", row.get("mechanisms") or []
            ):
                status = _text(mechanism.get("status")) or "unknown"
                key_name = f"{mechanism.get('name')}:{status}"
                mechanism_summary[key_name] = mechanism_summary.get(key_name, 0) + 1
        arms.append(
            {
                "block_id": block_id,
                "comparison": comparison or None,
                "arm": arm,
                "case": case or None,
                "lesson": lesson or None,
                "variant": variant or None,
                "planned": len(group),
                "states": {
                    "recorded": sum(1 for row in group if row["state"] == "recorded"),
                    "invalid": sum(1 for row in group if row["state"] == "invalid"),
                    "incomplete": sum(
                        1 for row in group if row["state"] == "incomplete"
                    ),
                    "started_without_record": sum(
                        1 for row in group if row["state"] == "started_without_record"
                    ),
                    "unstarted": sum(1 for row in group if row["state"] == "unstarted"),
                },
                "valid": len(valid_rows),
                "invalid": sum(1 for row in recorded_rows if row["state"] == "invalid"),
                "fixed_pass": _rate(
                    sum(1 for row in recorded_rows if row["passed"] is True),
                    len(group),
                    "planned trials",
                ),
                "valid_only_pass": _rate(
                    sum(1 for row in valid_rows if row["passed"] is True),
                    len(valid_rows),
                    "valid trials",
                ),
                "valid_check_rate": _check_rate(valid_rows, "valid trials"),
                "all_check_rate": _check_rate(recorded_rows, "recorded trials"),
                "measures": _measures(recorded_rows, valid_rows, planned=len(group)),
                "by_worker": _by_worker(group),
                "mechanisms": [
                    {"name": name, "count": count}
                    for name, count in sorted(mechanism_summary.items())
                ],
            }
        )
    return arms


def _side(rows: Sequence[dict[str, object]], population_name: str) -> dict[str, object]:
    planned = len(rows)
    recorded = [row for row in rows if row["state"] in {"recorded", "invalid"}]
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
        "recorded": len(recorded),
        "missing_record": sum(
            1 for row in rows if row["state"] == "started_without_record"
        ),
        "started_without_record": sum(
            1 for row in rows if row["state"] == "started_without_record"
        ),
        "incomplete": sum(1 for row in rows if row["state"] == "incomplete"),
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
    blockers = [reason]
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
        "eligible_for_ranking": False,
        "adoption_blockers": blockers,
    }


def _mechanism_blockers(rows: Sequence[dict[str, object]]) -> list[str]:
    blockers: set[str] = set()
    for row in rows:
        for mechanism in cast("list[dict[str, object]]", row.get("mechanisms") or []):
            status = _text(mechanism.get("status"))
            if status == "measured_zero":
                blockers.add("mechanism_not_observed")
            elif status == "missing_telemetry":
                blockers.add("missing_mechanism_telemetry")
    return sorted(blockers)


def _quality_declined(
    control_rows: Sequence[dict[str, object]],
    treatment_rows: Sequence[dict[str, object]],
) -> bool:
    def rate(rows: Sequence[dict[str, object]]) -> float | None:
        passed = 0
        total = 0
        for row in rows:
            if row.get("state") != "recorded":
                continue
            count = _num(row.get("checks_passed"))
            cap = _num(row.get("checks_total"))
            if count is not None and cap is not None and cap > 0:
                passed += int(count)
                total += int(cap)
        return passed / total if total else None

    control = rate(control_rows)
    treatment = rate(treatment_rows)
    if control is not None and treatment is not None:
        return treatment < control
    return False


def _lesson_index(  # noqa: PLR0912 - one ordered suppression and scoring table
    block_id: str,
    lesson: str,
    rows: Sequence[dict[str, object]],
    *,
    errors: bool,
) -> dict[str, object]:
    control_rows = [
        row
        for row in rows
        if row["variant"] == "C" and row["state"] in {"recorded", "invalid"}
    ]
    treatment_rows = [
        row
        for row in rows
        if row["variant"] == "T" and row["state"] in {"recorded", "invalid"}
    ]
    all_control = [row for row in rows if row["variant"] == "C"]
    all_treatment = [row for row in rows if row["variant"] == "T"]
    control = _side(all_control, "control")
    treatment = _side(all_treatment, "treatment")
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
    if not all_control or not all_treatment:
        reason = "no_pair"
    elif len(all_control) != len(all_treatment):
        reason = "unmatched_sample"
    elif any(
        row["state"] not in {"recorded", "invalid"}
        for row in (*all_control, *all_treatment)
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
    blockers = _mechanism_blockers(rows)
    if _quality_declined(control_rows, treatment_rows):
        blockers.append("quality_declined")
    direction: str | None
    if min(indices) < CONTROL_INDEX < max(indices):
        status = "tradeoff"
        direction = None
        blockers.append("tradeoff")
    elif max(indices) <= CONTROL_INDEX:
        status = "computed"
        direction = "unchanged" if set(indices) == {CONTROL_INDEX} else "lower"
    else:
        status = "computed"
        direction = "higher"
    blockers = sorted(set(blockers))
    return {
        "block_id": block_id,
        "lesson": lesson,
        "status": status,
        "reason": None,
        "control": control,
        "treatment": treatment,
        "token_ratio": token_ratio,
        "turn_ratio": turn_ratio,
        "correlation": _correlation([*control_rows, *treatment_rows]),
        "weights": weights,
        "index": next(
            (item["index"] for item in weights if item["weight"] == DEFAULT_WEIGHT),
            None,
        ),
        "direction": direction,
        "eligible_for_ranking": status == "computed" and not blockers,
        "adoption_blockers": blockers,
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


def _rate_values(arm: dict[str, object], metric: str) -> dict[str, object]:
    raw = cast("dict[str, object]", arm.get(metric) or {})
    numerator = _num(raw.get("numerator"))
    denominator = _num(raw.get("denominator"))
    rate = _num(raw.get("rate"))
    return {
        "value": rate,
        "numerator": int(numerator) if numerator is not None else None,
        "denominator": int(denominator) if denominator is not None else None,
        "population": raw.get("population"),
        "unit": raw.get("unit"),
        "missing": raw.get("missing"),
        "aggregation": raw.get("aggregation"),
        "direction": raw.get("direction"),
    }


def _measure_value(arm: dict[str, object], metric: str) -> dict[str, object]:
    measures = object_value(arm.get("measures")) or {}
    all_measures = object_value(measures.get("all")) or {}
    raw = object_value(all_measures.get(metric)) or {}
    return {
        "value": _num(raw.get("total")),
        "numerator": raw.get("numerator"),
        "denominator": raw.get("denominator"),
        "population": raw.get("population"),
        "unit": raw.get("unit"),
        "missing": raw.get("missing"),
        "aggregation": raw.get("aggregation"),
        "direction": raw.get("direction"),
    }


def _statement(  # noqa: PLR0913 - one statement names its comparison inputs
    *,
    block_id: str,
    comparison: str,
    case: str | None,
    metric: str,
    left: dict[str, object],
    right: dict[str, object],
    left_data: dict[str, object],
    right_data: dict[str, object],
    is_rate: bool,
) -> dict[str, object] | None:
    left_value = _num(left_data.get("value"))
    right_value = _num(right_data.get("value"))
    direction = _text(left_data.get("direction")) or "lower is better"
    unit = _text(left_data.get("unit")) or metric
    aggregation = _text(left_data.get("aggregation")) or "sum"
    population = _text(left_data.get("population"))
    missing = int(_num(left_data.get("missing")) or 0) + int(
        _num(right_data.get("missing")) or 0
    )
    if left_value is None or right_value is None:
        comparison_direction = "unavailable"
        better_arm: str | None = None
        statement = (
            f"In block {block_id} comparison {comparison}, {metric} is "
            "unavailable for one arm."
        )
    elif left_value == right_value:
        comparison_direction = "equal"
        better_arm = None
        statement = (
            f"In block {block_id} comparison {comparison}, {left['arm']} and "
            f"{right['arm']} are equal for {metric} "
            f"({left_value:g} each; {direction})."
        )
    else:
        left_higher = left_value > right_value
        comparison_direction = "higher" if left_higher else "lower"
        higher_is_better = direction == "higher is better"
        left_better = left_higher == higher_is_better
        better_arm = cast("str", left["arm"] if left_better else right["arm"])
        if is_rate:
            statement = (
                f"In block {block_id} comparison {comparison}, {left['arm']} "
                f"has {left_data.get('numerator')}/{left_data.get('denominator')} "
                f"and {right['arm']} has "
                f"{right_data.get('numerator')}/{right_data.get('denominator')} "
                f"for {metric} ({direction}). {better_arm} has the "
                f"{'higher' if higher_is_better else 'lower'} rate "
                f"({direction})."
            )
        else:
            word = "higher" if left_higher else "lower"
            better_word = "higher" if higher_is_better else "lower"
            statement = (
                f"In block {block_id} comparison {comparison}, {left['arm']} "
                f"has {left_value:g} and {right['arm']} has {right_value:g} "
                f"for {metric} {unit} ({direction}). {left['arm']} is {word} "
                f"and {right['arm']} is {'lower' if left_higher else 'higher'}. "
                f"{better_arm} is {better_word} ({direction})."
            )
    return {
        "block_id": block_id,
        "comparison": comparison,
        "case": case,
        "metric": metric,
        "left_arm": left.get("arm"),
        "left_value": left_value,
        "left_numerator": left_data.get("numerator"),
        "left_denominator": left_data.get("denominator"),
        "right_arm": right.get("arm"),
        "right_value": right_value,
        "right_numerator": right_data.get("numerator"),
        "right_denominator": right_data.get("denominator"),
        "comparison_direction": comparison_direction,
        "better_arm": better_arm,
        "direction": direction,
        "unit": unit,
        "aggregation": aggregation,
        "population": population,
        "missing": missing,
        "statement": statement,
    }


def _directional_statements(
    arms: Sequence[dict[str, object]],
) -> list[dict[str, object]]:
    groups: dict[tuple[str, str, str], list[dict[str, object]]] = {}
    for arm in arms:
        key = (
            cast("str", arm.get("block_id")),
            _text(arm.get("comparison")) or _text(arm.get("lesson")) or "ungrouped",
            _text(arm.get("case")) or "",
        )
        groups.setdefault(key, []).append(arm)
    statements: list[dict[str, object]] = []
    rate_metrics = (
        "fixed_pass",
        "valid_only_pass",
        "valid_check_rate",
        "all_check_rate",
    )
    measure_metrics = ("tokens_total", "failed_tool_calls", "turns", "duration_seconds")
    for (block_id, comparison, case), group in sorted(groups.items()):
        if len(group) < MIN_ARMS_FOR_STATEMENT:
            continue
        ordered = sorted(group, key=lambda item: cast("str", item.get("arm")))
        for left_index, left in enumerate(ordered):
            for right in ordered[left_index + 1 :]:
                for metric in rate_metrics:
                    item = _statement(
                        block_id=block_id,
                        comparison=comparison,
                        case=case or None,
                        metric=metric,
                        left=left,
                        right=right,
                        left_data=_rate_values(left, metric),
                        right_data=_rate_values(right, metric),
                        is_rate=True,
                    )
                    if item is not None:
                        statements.append(item)
                for metric in measure_metrics:
                    item = _statement(
                        block_id=block_id,
                        comparison=comparison,
                        case=case or None,
                        metric=metric,
                        left=left,
                        right=right,
                        left_data=_measure_value(left, metric),
                        right_data=_measure_value(right, metric),
                        is_rate=False,
                    )
                    if item is not None:
                        statements.append(item)
    return statements


def _claim_findings(
    document: dict[str, object], findings: list[dict[str, object]]
) -> None:
    statements = document.get("statements")
    if not isinstance(statements, list):
        return
    for raw in cast("list[object]", statements):
        statement = _object(raw)
        if statement is None:
            continue
        if statement.get("comparison_direction") == "unavailable":
            continue
        left = _num(statement.get("left_value"))
        right = _num(statement.get("right_value"))
        direction = _text(statement.get("direction"))
        better = _text(statement.get("better_arm"))
        if left is None or right is None:
            findings.append(
                _finding(
                    "contradictory_claim",
                    "a directional statement has no numeric value",
                )
            )
            continue
        if left == right and better is not None:
            findings.append(
                _finding(
                    "contradictory_claim",
                    "a directional statement names a better arm for equal values",
                )
            )
        if left != right:
            higher_is_better = direction == "higher is better"
            expected = (
                statement.get("left_arm")
                if (left > right) == higher_is_better
                else statement.get("right_arm")
            )
            if better != expected:
                findings.append(
                    _finding(
                        "contradictory_claim",
                        "a directional statement reverses the computed arm order",
                    )
                )


def _verify_freeze(  # noqa: C901, PLR0912 - one freeze and exception check
    context: dict[str, object],
    inputs: dict[str, object],
    findings: list[dict[str, object]],
    exceptions: list[dict[str, object]],
) -> None:
    digests = cast("dict[str, set[str]]", context["design_digests"])
    freeze_files = cast("list[Path]", inputs["freeze_files"])
    frozen_blocks: set[str] = set()
    for path in freeze_files:
        try:
            raw = _read_json(path)
        except ValueError as error:
            findings.append(_finding("invalid_design_freeze", str(error)))
            continue
        freeze = _object(raw)
        if freeze is None:
            findings.append(
                _finding("invalid_design_freeze", "design freeze must be an object")
            )
            continue
        block_id = _text(freeze.get("block_id"))
        digest = _text(freeze.get("design_sha256"))
        if block_id is None or digest is None:
            findings.append(
                _finding(
                    "invalid_design_freeze",
                    "design freeze needs block_id and design_sha256",
                )
            )
            continue
        frozen_blocks.add(block_id)
        expected_digests = digests.get(block_id, set())
        if not expected_digests or digest not in expected_digests:
            findings.append(
                _finding(
                    "design_digest_mismatch",
                    f"block {block_id} freeze digest differs from the design",
                    block_id=block_id,
                )
            )
        exception = freeze.get("exception")
        if exception is not None:
            errors = proof_exception_errors(exception)
            if errors:
                findings.append(
                    _finding(
                        "invalid_proof_exception",
                        f"block {block_id} freeze exception is invalid",
                        block_id=block_id,
                    )
                )
            else:
                exceptions.append({"block_id": block_id, "exception": exception})
                findings.append(
                    _finding(
                        "proof_exception_recorded",
                        f"block {block_id} records a dated proof exception",
                        block_id=block_id,
                    )
                )
    state_files = cast("list[Path]", inputs["runner_state_files"])
    state_blocks: set[str] = set()
    for path in state_files:
        if path.parent.name:
            state_blocks.add(path.parent.name)
    for block_id in sorted(state_blocks - frozen_blocks):
        plan_exceptions = [
            item
            for item in cast("list[dict[str, object]]", context["exceptions"])
            if item.get("block_id") == block_id
        ]
        if plan_exceptions:
            for item in plan_exceptions:
                exceptions.append(item)
                findings.append(
                    _finding(
                        "proof_exception_recorded",
                        f"block {block_id} uses a dated plan proof exception",
                        block_id=block_id,
                    )
                )
        else:
            findings.append(
                _finding(
                    "missing_schedule_freeze",
                    f"block {block_id} has runner state without a schedule freeze",
                    block_id=block_id,
                )
            )
    declared = cast("set[str]", context["declared_design_sha256"])
    if declared:
        all_digests = {digest for values in digests.values() for digest in values}
        for value in sorted(declared):
            if value not in all_digests:
                findings.append(
                    _finding(
                        "design_digest_mismatch",
                        "the declared design_sha256 differs from the plan digest",
                    )
                )


def _worker_concentration(
    rows: Sequence[dict[str, object]], findings: list[dict[str, object]]
) -> None:
    failures: dict[str, int] = {}
    total = 0
    for row in rows:
        failed = row["state"] == "invalid" or (
            row["state"] == "recorded" and row.get("passed") is not True
        )
        if not failed:
            continue
        worker = _text(row.get("worker")) or _text(row.get("planned_worker"))
        if worker is None:
            continue
        total += 1
        failures[worker] = failures.get(worker, 0) + 1
    if total < MIN_CONCENTRATION_FAILURES:
        return
    worker, count = max(failures.items(), key=lambda item: item[1])
    if count * 2 <= total:
        return
    findings.append(
        _finding(
            "worker_concentration",
            f"worker {worker} holds {count} of {total} failed or invalid "
            "observations; examine the worker breakdown",
        )
    )


def build_report(
    design: Path, run_root: Path, *, command: str = "report"
) -> dict[str, object]:
    """Return one versioned document that reconciles a design with its records."""
    findings: list[dict[str, object]] = []
    plan_files = _design_files(design)
    inputs = _discover_inputs(run_root)
    planned, context = _load_plans(plan_files, findings)
    summary_files = cast("list[Path]", inputs["summary_files"])
    record_files = cast("list[Path]", inputs["record_files"])
    runner_files = cast("list[Path]", inputs["runner_state_files"])
    mode = cast("str", inputs["mode"])
    exceptions: list[dict[str, object]] = []
    if mode == "legacy_summary":
        entries = _load_summaries(summary_files, findings)
        rows = _reconcile_legacy(planned, entries, findings)
    else:
        summary_entries = _load_summaries(summary_files, findings)
        runner_entries = _load_runner_states(runner_files, findings)
        records = _load_public_records(record_files, findings)
        links = _merge_links(summary_entries, runner_entries, planned, findings)
        rows, _consumed = _reconcile_public(planned, records, links, findings)
    if not rows:
        findings.append(_finding("no_scheduled_trials", "the design plans no trials"))
    _comparison_findings(planned, rows, context, findings)
    _grouping_findings(rows, findings)
    _worker_concentration(rows, findings)
    _verify_freeze(context, inputs, findings, exceptions)
    workers = sorted(
        {
            worker
            for row in rows
            for worker in (
                _text(row.get("worker")),
                _text(row.get("planned_worker")),
            )
            if worker is not None
        }
    )
    limitations = list(LIMITATIONS)
    if mode == "legacy_summary":
        limitations.append(
            "This run root holds summaries only. The CLI did not verify "
            "public records, trial artifacts or identity evidence."
        )
    if any(row.get("lesson") is None for row in rows):
        limitations.append(
            "Some planned trials have no lesson or cell. The budget index "
            "places them in the ungrouped lesson."
        )
    document: dict[str, object] = {
        "schema_version": SCHEMA_VERSION,
        "command": command,
        "input_mode": mode,
        "blocks": sorted({cast("str", row["block_id"]) for row in rows}),
        "workers": workers,
        "summary_files": len(summary_files),
        "plan_files": len(plan_files),
        "record_files": len(record_files),
        "runner_state_files": len(runner_files),
        "design_sha256": sorted(
            {
                digest
                for values in cast(
                    "dict[str, set[str]]", context["design_digests"]
                ).values()
                for digest in values
            }
        ),
        "exceptions": exceptions,
        "totals": _totals(rows),
        "findings": findings,
        "slots": rows,
        "limitations": limitations,
    }
    if command == "report":
        arms = _arm_rows(rows)
        document["arms"] = arms
        statements = _directional_statements(arms)
        document["statements"] = statements
        _claim_findings(document, findings)
        index = _index_rows(rows, errors=_has_errors(document))
        document["index"] = index
        document["automatic_rankings"] = [
            {
                "block_id": entry["block_id"],
                "lesson": entry["lesson"],
                "index": entry["index"],
                "direction": entry["direction"],
            }
            for entry in index
            if entry.get("eligible_for_ranking") is True
        ]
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


def _metadata_table(arms: Sequence[dict[str, object]]) -> list[str]:
    lines = [
        "| Arm | Metric | Numerator | Denominator | Population | Unit | Missing | Aggregation | Direction |",
        "| --- | --- | ---: | ---: | --- | --- | ---: | --- | --- |",
    ]
    for arm in arms:
        for metric in (
            "fixed_pass",
            "valid_only_pass",
            "valid_check_rate",
            "all_check_rate",
        ):
            raw = cast("dict[str, object]", arm.get(metric) or {})
            lines.append(
                "| "
                + " | ".join(
                    [
                        _cell(arm.get("arm")),
                        metric,
                        _cell(raw.get("numerator")),
                        _cell(raw.get("denominator")),
                        _cell(raw.get("population")),
                        _cell(raw.get("unit")),
                        _cell(raw.get("missing")),
                        _cell(raw.get("aggregation")),
                        _cell(raw.get("direction")),
                    ]
                )
                + " |"
            )
        measures = object_value(arm.get("measures")) or {}
        all_measures = object_value(measures.get("all")) or {}
        for metric, _ in MEASURES:
            raw = object_value(all_measures.get(metric)) or {}
            lines.append(
                "| "
                + " | ".join(
                    [
                        _cell(arm.get("arm")),
                        metric,
                        _cell(raw.get("numerator")),
                        _cell(raw.get("denominator")),
                        _cell(raw.get("population")),
                        _cell(raw.get("unit")),
                        _cell(raw.get("missing")),
                        _cell(raw.get("aggregation")),
                        _cell(raw.get("direction")),
                    ]
                )
                + " |"
            )
    return lines


def _index_table(index: Sequence[dict[str, object]]) -> list[str]:
    lines = [
        "| Block | Lesson | Status | Reason | Token ratio | Turn ratio | Correlation | w=0.25 | w=0.50 | w=0.75 | Direction | Eligible | Blockers |",
        "| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- | --- |",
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
                    _cell(entry.get("eligible_for_ranking")),
                    _cell(
                        ", ".join(
                            cast(
                                "list[str]",
                                entry.get("adoption_blockers") or [],
                            )
                        )
                        or None
                    ),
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
        "| Scheduled | Recorded | Invalid | Incomplete | Started without record | Unstarted | Valid |",
        "| ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
        "| "
        + " | ".join(
            [
                _cell(totals.get("scheduled")),
                _cell(totals.get("recorded")),
                _cell(totals.get("invalid")),
                _cell(totals.get("incomplete")),
                _cell(totals.get("started_without_record")),
                _cell(totals.get("unstarted")),
                _cell(totals.get("valid")),
            ]
        )
        + " |",
        "",
        "## Findings",
        "",
    ]
    lines += _finding_table(cast("list[dict[str, object]]", document["findings"]))
    exceptions = cast("list[dict[str, object]]", document.get("exceptions") or [])
    if exceptions:
        lines += ["", "## Proof exceptions", ""]
        for item in exceptions:
            exception = _object(item.get("exception")) or {}
            lines.append(
                f"- Block {_cell(item.get('block_id'))}: "
                f"{_cell(exception.get('date'))} {_cell(exception.get('reason'))}"
            )
    lines += ["", "## Planned trials", ""]
    lines += _slot_table(cast("list[dict[str, object]]", document["slots"]))
    arms = document.get("arms")
    if isinstance(arms, list):
        lines += ["", "## Arms", ""]
        lines += _arm_table(cast("list[dict[str, object]]", arms))
        lines += ["", "## Metric metadata", ""]
        lines += _metadata_table(cast("list[dict[str, object]]", arms))
    statements = document.get("statements")
    if isinstance(statements, list) and statements:
        lines += ["", "## Directional statements", ""]
        for item in cast("list[object]", statements):
            entry = _object(item)
            if entry is not None:
                lines.append(f"- {_cell(entry.get('statement'))}")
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
    rankings = document.get("automatic_rankings")
    if isinstance(rankings, list) and rankings:
        lines += ["", "## Automatic rankings", ""]
        for item in cast("list[object]", rankings):
            entry = _object(item) or {}
            lines.append(
                f"- Block {_cell(entry.get('block_id'))} lesson "
                f"{_cell(entry.get('lesson'))}: index "
                f"{_cell(entry.get('index'))} ({_cell(entry.get('direction'))})."
            )
    lines += ["", "## Limitations", ""]
    for item in cast("list[str]", document["limitations"]):
        lines.append(f"- {item}")
    return "\n".join(lines) + "\n"


def _has_errors(document: dict[str, object]) -> bool:
    findings = cast("list[dict[str, object]]", document["findings"])
    return any(finding["severity"] == "error" for finding in findings)


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="python -m localpowers",
        description=(
            "Reconcile trial schedules with summaries, runner state and "
            "Satyrn Evals public records."
        ),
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
        help=(
            "A summary root, a runner state root, or a Satyrn Evals run "
            "root with public records."
        ),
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
