"""Acceptance checks for the reporting CLI public record slice."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path
from typing import cast

import pytest

from localpowers.audit import build_report
from localpowers.identity import design_digest
from localpowers.public_record import validate_record
from localpowers.scorecard import entries_from_report
from reporting_fixtures import (
    CASE_A,
    CASE_B,
    CASE_SHA_A,
    CASE_SHA_B,
    check_ids,
    contract_digest,
    expected_identity,
    make_plan,
    make_slot,
    write_plan,
    write_trial,
)


def _cli(*arguments: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "-m", "localpowers", *arguments],
        capture_output=True,
        text=True,
        check=False,
    )


def _audit(design: Path, run_root: Path) -> tuple[int, dict[str, object]]:
    completed = _cli(
        "audit",
        "--design",
        str(design),
        "--run-root",
        str(run_root),
        "--format",
        "json",
    )
    return completed.returncode, cast("dict[str, object]", json.loads(completed.stdout))


def _report(design: Path, run_root: Path) -> tuple[int, dict[str, object]]:
    completed = _cli(
        "report",
        "--design",
        str(design),
        "--run-root",
        str(run_root),
        "--format",
        "json",
    )
    return completed.returncode, cast("dict[str, object]", json.loads(completed.stdout))


def _markdown(design: Path, run_root: Path) -> str:
    completed = _cli(
        "report",
        "--design",
        str(design),
        "--run-root",
        str(run_root),
        "--format",
        "markdown",
    )
    return completed.stdout


def _codes(document: dict[str, object]) -> list[str]:
    return [
        cast("str", finding["code"])
        for finding in cast("list[dict[str, object]]", document["findings"])
    ]


def _slot(document: dict[str, object], number: int) -> dict[str, object]:
    for row in cast("list[dict[str, object]]", document["slots"]):
        if row["slot"] == number:
            return row
    raise AssertionError(f"no slot {number}")


def _arm(document: dict[str, object], arm: str) -> dict[str, object]:
    for entry in cast("list[dict[str, object]]", document["arms"]):
        if entry["arm"] == arm:
            return entry
    raise AssertionError(f"no arm {arm}")


def _index(document: dict[str, object], lesson: str) -> dict[str, object]:
    for entry in cast("list[dict[str, object]]", document["index"]):
        if entry["lesson"] == lesson:
            return entry
    raise AssertionError(f"no index row {lesson}")


def _write_state(
    run_root: Path, block_id: str, number: int, values: dict[str, object]
) -> Path:
    path = run_root / block_id / f"slot-{number:03d}.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(values) + "\n", encoding="utf-8")
    return path


def _write_freeze(
    run_root: Path,
    block_id: str,
    digest: str,
    *,
    exception: dict[str, object] | None = None,
) -> Path:
    path = run_root / block_id / "design-freeze.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    document: dict[str, object] = {
        "schema_version": 1,
        "block_id": block_id,
        "design_sha256": digest,
        "frozen_at": "2026-12-30T00:00:00+00:00",
        "exception": exception,
    }
    path.write_text(json.dumps(document) + "\n", encoding="utf-8")
    return path


def test_case_1_more_passed_checks_can_have_a_lower_valid_check_rate(
    tmp_path: Path,
) -> None:
    design = tmp_path / "design"
    run_root = tmp_path / "runs"
    control = make_slot(
        1,
        "LPE7 control",
        run_id="run-c",
        lesson="LPE7",
        variant="C",
        checks_total=52,
    )
    treatment = make_slot(
        2,
        "LPE7 remedy",
        run_id="run-t",
        lesson="LPE7",
        variant="T",
        checks_total=91,
    )
    write_plan(design, "1", make_plan("e05", [control, treatment]))
    write_trial(
        run_root,
        "run-c",
        identity=cast("dict[str, object]", control["expected"]),
        arm="LPE7 control",
        checks_total=52,
        checks_passed=34,
        status="failed",
    )
    write_trial(
        run_root,
        "run-t",
        identity=cast("dict[str, object]", treatment["expected"]),
        arm="LPE7 remedy",
        checks_total=91,
        checks_passed=48,
        status="failed",
    )

    code, document = _report(design, run_root)

    assert code == 0
    control_arm = _arm(document, "LPE7 control")
    treatment_arm = _arm(document, "LPE7 remedy")
    control_rate = cast("dict[str, object]", control_arm["valid_check_rate"])
    treatment_rate = cast("dict[str, object]", treatment_arm["valid_check_rate"])
    assert (control_rate["numerator"], control_rate["denominator"]) == (34, 52)
    assert (treatment_rate["numerator"], treatment_rate["denominator"]) == (48, 91)
    assert cast("float", treatment_rate["rate"]) < cast("float", control_rate["rate"])
    statements = cast("list[dict[str, object]]", document["statements"])
    rate_statement = next(
        item for item in statements if item["metric"] == "valid_check_rate"
    )
    assert rate_statement["better_arm"] == "LPE7 control"
    assert "higher is better" in cast("str", rate_statement["statement"])
    markdown = _markdown(design, run_root)
    assert "34/52" in markdown
    assert "48/91" in markdown
    assert cast("str", rate_statement["statement"]) in markdown


def test_case_2_lower_median_resource_use_can_have_a_higher_total_cost(
    tmp_path: Path,
) -> None:
    design = tmp_path / "design"
    run_root = tmp_path / "runs"
    slots: list[dict[str, object]] = []
    for number in (1, 2, 3):
        slots.append(
            make_slot(
                number,
                "LPE5 control",
                run_id=f"c-{number}",
                lesson="LPE5",
                variant="C",
            )
        )
    for number in (4, 5, 6):
        slots.append(
            make_slot(
                number,
                "LPE5 remedy",
                run_id=f"t-{number}",
                lesson="LPE5",
                variant="T",
            )
        )
    write_plan(design, "1", make_plan("e05", slots))
    for number, slot in enumerate(slots, start=1):
        identity = cast("dict[str, object]", slot["expected"])
        if number <= 3:
            write_trial(
                run_root,
                f"c-{number}",
                identity=identity,
                arm="LPE5 control",
                tokens_total=4000,
                status="passed",
            )
        elif number <= 5:
            write_trial(
                run_root,
                f"t-{number}",
                identity=identity,
                arm="LPE5 remedy",
                tokens_total=1000,
                status="passed",
            )
        else:
            write_trial(
                run_root,
                f"t-{number}",
                identity=identity,
                arm="LPE5 remedy",
                tokens_total=25000,
                mechanical="invalid",
                status="agent_failed",
                checks_passed=5,
            )

    code, document = _report(design, run_root)

    assert code == 0
    treatment = _arm(document, "LPE5 remedy")
    measures = cast("dict[str, dict[str, object]]", treatment["measures"])
    all_tokens = cast("dict[str, object]", measures["all"]["tokens_total"])
    assert all_tokens["median"] == 1000.0
    assert all_tokens["total"] == 27000
    assert all_tokens["invalid_total"] == 25000
    control_measure = cast(
        "dict[str, object]",
        cast(
            "dict[str, dict[str, object]]", _arm(document, "LPE5 control")["measures"]
        )["all"]["tokens_total"],
    )
    assert control_measure["median"] == 4000.0
    assert control_measure["total"] == 12000
    index = _index(document, "LPE5")
    assert index["token_ratio"] == pytest.approx(2.25)
    assert index["direction"] == "higher"


def test_case_3_invalid_trial_that_passes_all_checks_earns_no_valid_pass(
    tmp_path: Path,
) -> None:
    design = tmp_path / "design"
    run_root = tmp_path / "runs"
    slot = make_slot(1, "gate", run_id="run-1", lesson="LPE1", variant="T")
    write_plan(design, "1", make_plan("e05", [slot]))
    write_trial(
        run_root,
        "run-1",
        identity=cast("dict[str, object]", slot["expected"]),
        arm="gate",
        checks_total=13,
        checks_passed=13,
        mechanical="invalid",
        status="passed",
        tokens_total=8000,
    )

    code, document = _report(design, run_root)

    assert code == 0
    row = _slot(document, 1)
    assert row["state"] == "invalid"
    assert row["valid"] is False
    assert row["passed"] is False
    assert row["checks_passed"] == 13
    assert row["checks_total"] == 13
    measurements = cast("dict[str, object]", row["measurements"])
    assert measurements["tokens_total"] == 8000
    assert "invalid_pass_claim" in _codes(document)
    entry = _arm(document, "gate")
    assert entry["valid"] == 0
    assert entry["invalid"] == 1
    assert cast("dict[str, object]", entry["fixed_pass"])["numerator"] == 0
    assert entry["mechanisms"] == []


def test_case_4_request_limit_exit_keeps_partial_grade_and_costs(
    tmp_path: Path,
) -> None:
    design = tmp_path / "design"
    run_root = tmp_path / "runs"
    slot = make_slot(1, "LPE1", run_id="run-1", lesson="LPE1", variant="C")
    write_plan(design, "1", make_plan("e05", [slot]))
    write_trial(
        run_root,
        "run-1",
        identity=cast("dict[str, object]", slot["expected"]),
        arm="LPE1",
        checks_total=13,
        checks_passed=5,
        mechanical="invalid",
        status="agent_failed",
        tokens_total=12000,
        duration=300.0,
        error={"stage": "agent", "message": "request limit reached"},
    )

    code, document = _report(design, run_root)

    assert code == 0
    row = _slot(document, 1)
    assert row["state"] == "invalid"
    assert row["valid"] is False
    assert row["passed"] is False
    assert row["checks_passed"] == 5
    assert row["checks_total"] == 13
    measurements = cast("dict[str, object]", row["measurements"])
    assert measurements["tokens_total"] == 12000
    assert measurements["duration_seconds"] == 300.0
    assert "request limit" not in json.dumps(document)
    assert "request limit" not in _markdown(design, run_root)


def test_case_5_unstarted_and_started_without_record_are_distinct(
    tmp_path: Path,
) -> None:
    design = tmp_path / "design"
    run_root = tmp_path / "state"
    first = make_slot(1, "arm-1", run_id="run-1")
    second = make_slot(2, "arm-1")
    plan = make_plan("e05", [first, second])
    write_plan(design, "1", plan)
    _write_state(
        run_root,
        "e05",
        1,
        {
            "block_id": "e05",
            "slot": 1,
            "arm": "arm-1",
            "worker": "worker-1",
            "status": "started",
            "expected": first["expected"],
            "started_at": "2026-12-30T00:00:00+00:00",
        },
    )
    _write_freeze(run_root, "e05", design_digest(plan))

    code, document = _audit(design, run_root)

    assert code == 1
    assert _slot(document, 1)["state"] == "started_without_record"
    assert _slot(document, 2)["state"] == "unstarted"
    assert document["totals"] == {
        "scheduled": 2,
        "recorded": 0,
        "invalid": 0,
        "incomplete": 0,
        "started_without_record": 1,
        "unstarted": 1,
        "valid": 0,
    }
    codes = _codes(document)
    assert "started_without_record" in codes
    assert "unstarted_trial" in codes


def test_case_6_duplicate_position_run_id_and_unexpected_record_fail(
    tmp_path: Path,
) -> None:
    design = tmp_path / "design"
    run_root = tmp_path / "runs"
    first = make_slot(1, "arm-1", run_id="run-1")
    second = make_slot(2, "arm-1", run_id="run-2")
    write_plan(design, "1", make_plan("e05", [first, second]))
    write_trial(
        run_root,
        "run-1",
        identity=cast("dict[str, object]", first["expected"]),
        arm="arm-1",
    )
    write_trial(
        run_root,
        "run-2",
        identity=cast("dict[str, object]", second["expected"]),
        arm="arm-1",
    )
    write_trial(
        run_root,
        "run-extra",
        identity=cast("dict[str, object]", first["expected"]),
        arm="arm-1",
    )
    summary_dir = run_root / "worker-1"
    summary_dir.mkdir(parents=True, exist_ok=True)
    entries = [
        {
            "slot": 1,
            "arm": "arm-1",
            "case": CASE_A,
            "mechanical_status": "valid",
            "record_path": str(run_root / "runs" / "run-1" / "result.json"),
        },
        {
            "slot": 1,
            "arm": "arm-1",
            "case": CASE_A,
            "mechanical_status": "valid",
            "record_path": str(run_root / "runs" / "run-2" / "result.json"),
        },
        {
            "slot": 2,
            "arm": "arm-1",
            "case": CASE_A,
            "mechanical_status": "valid",
            "record_path": str(run_root / "runs" / "run-1" / "result.json"),
        },
    ]
    (summary_dir / "counted-summary.json").write_text(
        json.dumps({"block_id": "e05", "slots": entries}) + "\n",
        encoding="utf-8",
    )

    code, document = _audit(design, run_root)

    codes = _codes(document)
    assert code == 1
    assert "duplicate_position" in codes
    assert "duplicate_run_id" in codes
    assert "unexpected_record" in codes


def test_case_7_configured_mechanism_zero_differs_from_missing_telemetry(
    tmp_path: Path,
) -> None:
    design = tmp_path / "design"
    run_root = tmp_path / "runs"
    mech: list[dict[str, object]] = [
        {"name": "completion_followups", "metric": "followups"}
    ]
    zero_control = make_slot(
        1, "LPE12 control", run_id="z-c", lesson="LPE12", variant="C"
    )
    zero_treatment = make_slot(
        2,
        "LPE12 follow-ups",
        run_id="z-t",
        lesson="LPE12",
        variant="T",
        mechanisms=mech,
    )
    missing_control = make_slot(
        3, "LPE12b control", run_id="m-c", lesson="LPE12b", variant="C"
    )
    missing_treatment = make_slot(
        4,
        "LPE12b follow-ups",
        run_id="m-t",
        lesson="LPE12b",
        variant="T",
        mechanisms=mech,
    )
    write_plan(
        design,
        "1",
        make_plan("e05z", [zero_control, zero_treatment]),
    )
    write_plan(
        design,
        "2",
        make_plan("e05m", [missing_control, missing_treatment]),
    )
    for run_id, slot, followups in (
        ("z-c", zero_control, 0),
        ("z-t", zero_treatment, 0),
        ("m-c", missing_control, 0),
        ("m-t", missing_treatment, None),
    ):
        write_trial(
            run_root,
            run_id,
            identity=cast("dict[str, object]", slot["expected"]),
            arm=cast("str", slot["arm"]),
            followups=followups,
        )

    code, document = _report(design, run_root)

    assert code == 0
    codes = _codes(document)
    assert "mechanism_not_observed" in codes
    assert "missing_mechanism_telemetry" in codes
    zero_row = _slot(document, 2)
    missing_row = _slot(document, 4)
    zero_mech = cast("list[dict[str, object]]", zero_row["mechanisms"])[0]
    missing_mech = cast("list[dict[str, object]]", missing_row["mechanisms"])[0]
    assert zero_mech["status"] == "measured_zero"
    assert missing_mech["status"] == "missing_telemetry"
    zero_index = _index(document, "LPE12")
    assert zero_index["eligible_for_ranking"] is False
    assert "mechanism_not_observed" in cast(
        "list[str]", zero_index["adoption_blockers"]
    )
    rankings = cast("list[dict[str, object]]", document["automatic_rankings"])
    assert all(entry["lesson"] != "LPE12" for entry in rankings)


def test_case_8_declared_cross_case_comparison_needs_one_contract(
    tmp_path: Path,
) -> None:
    design = tmp_path / "design"
    run_root = tmp_path / "runs"
    contract = contract_digest(check_ids(13))
    comparison: dict[str, object] = {
        "id": "cmp-1",
        "qualified_task": "task-a",
        "grading_contract": contract,
    }
    first = make_slot(
        1,
        "control",
        run_id="run-a",
        case=CASE_A,
        case_sha256=CASE_SHA_A,
        comparison="cmp-1",
        qualified_task="task-a",
        grading_contract=contract,
        worker="worker-1",
    )
    second = make_slot(
        2,
        "treatment",
        run_id="run-b",
        case=CASE_B,
        case_sha256=CASE_SHA_B,
        comparison="cmp-1",
        qualified_task="task-a",
        grading_contract=contract,
        variant="T",
        worker="worker-1",
    )
    plan = make_plan("e05", [first, second], comparisons=[comparison])
    write_plan(design, "1", plan)
    both_identity_1 = expected_identity(
        case=CASE_A, case_sha256=CASE_SHA_A, arm="control"
    )
    both_identity_2 = expected_identity(
        case=CASE_B, case_sha256=CASE_SHA_B, arm="treatment"
    )
    first["expected"] = both_identity_1
    second["expected"] = both_identity_2
    write_plan(design, "1", plan)
    write_trial(
        run_root,
        "run-a",
        identity=both_identity_1,
        arm="control",
        case=CASE_A,
        case_sha256=CASE_SHA_A,
    )
    write_trial(
        run_root,
        "run-b",
        identity=both_identity_2,
        arm="treatment",
        case=CASE_B,
        case_sha256=CASE_SHA_B,
    )

    code, document = _report(design, run_root)

    assert code == 0
    assert document["findings"] == []
    slots = cast("list[dict[str, object]]", document["slots"])
    assert [slot["case"] for slot in slots] == [CASE_A, CASE_B]
    assert {slot["comparison"] for slot in slots} == {"cmp-1"}

    unapproved = make_plan("e05", [first, second])
    write_plan(design, "1", unapproved)
    code, document = _audit(design, run_root)
    assert code == 1
    assert "unapproved_cross_case_comparison" in _codes(document)

    changed = make_plan("e05", [first, second], comparisons=[comparison])
    second["grading_contract"] = contract_digest(check_ids(12))
    write_plan(design, "1", changed)
    code, document = _audit(design, run_root)
    assert code == 1
    assert "grading_contract_mismatch" in _codes(document) or (
        "comparison_contract_mismatch" in _codes(document)
    )


def test_case_9_worker_concentration_shows_breakdown_and_all_observations(
    tmp_path: Path,
) -> None:
    design = tmp_path / "design"
    run_root = tmp_path / "runs"
    slots: list[dict[str, object]] = []
    for number in (1, 2, 3):
        slots.append(
            make_slot(
                number,
                "shared",
                run_id=f"run-{number}",
                worker="worker-1",
                checks_total=13,
            )
        )
    slots.append(
        make_slot(4, "shared", run_id="run-4", worker="worker-2", checks_total=13)
    )
    slots.append(make_slot(5, "shared", worker="worker-2", checks_total=13))
    write_plan(design, "1", make_plan("e05", slots))
    for number in (1, 2, 3):
        write_trial(
            run_root,
            f"run-{number}",
            identity=cast("dict[str, object]", slots[number - 1]["expected"]),
            arm="shared",
            mechanical="invalid",
            status="agent_failed",
            checks_passed=4,
        )
    write_trial(
        run_root,
        "run-4",
        identity=cast("dict[str, object]", slots[3]["expected"]),
        arm="shared",
    )

    code, document = _report(design, run_root)

    assert code == 0
    assert "worker_concentration" in _codes(document)
    entry = _arm(document, "shared")
    by_worker = {
        cast("str", item["worker"]): item
        for item in cast("list[dict[str, object]]", entry["by_worker"])
    }
    assert by_worker["worker-1"]["planned"] == 3
    assert by_worker["worker-1"]["invalid"] == 3
    assert by_worker["worker-2"]["planned"] == 2
    assert by_worker["worker-2"]["recorded"] == 1
    assert by_worker["worker-2"]["unstarted"] == 1
    markdown = _markdown(design, run_root)
    assert "worker-1" in markdown
    assert "worker-2" in markdown


def test_case_10_direction_statement_matches_e04_failed_tool_calls(
    tmp_path: Path,
) -> None:
    design = tmp_path / "design"
    run_root = tmp_path / "runs"
    stock = make_slot(
        1,
        "E-04 A stock plain",
        run_id="run-stock",
        lesson="E-04 plain",
        variant=None,
        comparison="e04-plain",
        checks_total=13,
    )
    pax = make_slot(
        2,
        "E-04 C pax plain",
        run_id="run-pax",
        lesson="E-04 plain",
        variant=None,
        comparison="e04-plain",
        checks_total=13,
    )
    write_plan(design, "1", make_plan("e04", [stock, pax]))
    write_trial(
        run_root,
        "run-stock",
        identity=cast("dict[str, object]", stock["expected"]),
        arm="E-04 A stock plain",
        checks_passed=10,
        status="failed",
        failed_tool_calls=20,
    )
    write_trial(
        run_root,
        "run-pax",
        identity=cast("dict[str, object]", pax["expected"]),
        arm="E-04 C pax plain",
        checks_passed=10,
        status="failed",
        failed_tool_calls=17,
    )

    code, document = _report(design, run_root)

    assert code == 0
    statements = cast("list[dict[str, object]]", document["statements"])
    failed = next(item for item in statements if item["metric"] == "failed_tool_calls")
    assert failed["left_arm"] == "E-04 A stock plain"
    assert failed["left_value"] == 20
    assert failed["right_arm"] == "E-04 C pax plain"
    assert failed["right_value"] == 17
    assert failed["direction"] == "lower is better"
    assert failed["better_arm"] == "E-04 C pax plain"
    assert failed["aggregation"] == "sum"
    assert failed["unit"] == "failed tool calls"
    assert "E-04 C pax plain" in cast("str", failed["statement"])
    assert "lower" in cast("str", failed["statement"])
    assert "E-04 A stock plain is lower" not in cast("str", failed["statement"])
    markdown = _markdown(design, run_root)
    assert cast("str", failed["statement"]) in markdown


def test_audit_fails_for_a_contradictory_public_claim(
    tmp_path: Path,
) -> None:
    design = tmp_path / "design"
    run_root = tmp_path / "runs"
    slot = make_slot(1, "arm-1", run_id="run-1")
    write_plan(design, "1", make_plan("e05", [slot]))
    path, record = write_trial(
        run_root,
        "run-1",
        identity=cast("dict[str, object]", slot["expected"]),
        arm="arm-1",
        checks_total=13,
        checks_passed=12,
        status="failed",
    )
    assert validate_record(record) == []
    record["status"] = "passed"
    path.write_text(json.dumps(record) + "\n", encoding="utf-8")

    code, document = _audit(design, run_root)

    assert code == 1
    assert any(
        item in _codes(document)
        for item in ("invalid_public_record", "contradictory_record")
    )
    assert _slot(document, 1)["state"] == "incomplete"


def test_case_11_unusable_misleading_budget_scores_are_suppressed_or_qualified(
    tmp_path: Path,
) -> None:
    design = tmp_path / "design"
    run_root = tmp_path / "runs"
    slots: list[dict[str, object]] = []
    lesson_names = ("ZERO", "MISSING", "TRADEOFF", "GOOD")
    for index, lesson in enumerate(lesson_names):
        control = make_slot(
            index * 2 + 1,
            f"{lesson} control",
            run_id=f"{lesson}-c",
            lesson=lesson,
            variant="C",
        )
        treatment = make_slot(
            index * 2 + 2,
            f"{lesson} treatment",
            run_id=f"{lesson}-t",
            lesson=lesson,
            variant="T",
        )
        slots.extend([control, treatment])
    write_plan(design, "1", make_plan("e05", slots))

    def record(
        lesson: str,
        slot: dict[str, object],
        tokens: int | None,
        turns: int,
    ) -> None:
        run_id = cast("str", slot["run_id"])
        write_trial(
            run_root,
            run_id,
            identity=cast("dict[str, object]", slot["expected"]),
            arm=cast("str", slot["arm"]),
            tokens_total=tokens or 0,
            turns=turns,
        )
        if tokens is None:
            path = run_root / "runs" / run_id / "result.json"
            data = json.loads(path.read_text(encoding="utf-8"))
            metrics = cast("dict[str, object]", data["metrics"])
            metrics["tokens"] = "missing"
            path.write_text(json.dumps(data) + "\n", encoding="utf-8")

    record("ZERO", slots[0], 0, 0)
    record("ZERO", slots[1], 0, 0)
    record("MISSING", slots[2], 1000, 10)
    record("MISSING", slots[3], None, 10)
    record("TRADEOFF", slots[4], 1000, 10)
    record("TRADEOFF", slots[5], 1600, 5)
    record("GOOD", slots[6], 1000, 10)
    record("GOOD", slots[7], 1000, 10)

    code, document = _report(design, run_root)

    assert code == 0
    zero = _index(document, "ZERO")
    missing = _index(document, "MISSING")
    tradeoff = _index(document, "TRADEOFF")
    good = _index(document, "GOOD")
    assert zero["status"] == "suppressed"
    assert zero["reason"] == "zero_denominator"
    assert missing["status"] == "suppressed"
    assert missing["reason"] == "missing_measurement"
    assert tradeoff["status"] == "tradeoff"
    assert tradeoff["direction"] is None
    assert tradeoff["eligible_for_ranking"] is False
    assert "tradeoff" in cast("list[str]", tradeoff["adoption_blockers"])
    assert good["status"] == "computed"
    assert good["eligible_for_ranking"] is True
    rankings = cast("list[dict[str, object]]", document["automatic_rankings"])
    ranked_lessons = {cast("str", entry["lesson"]) for entry in rankings}
    assert ranked_lessons == {"GOOD"}


def test_case_12_seed_weight_and_design_mismatch_fail(
    tmp_path: Path,
) -> None:
    design = tmp_path / "design"
    run_root = tmp_path / "runs"
    first = make_slot(1, "arm-1", run_id="run-1")
    second = make_slot(2, "arm-1", run_id="run-2")
    write_plan(design, "1", make_plan("e05", [first, second]))
    expected_second = cast("dict[str, object]", second["expected"])
    sampling = dict(cast("dict[str, object]", expected_second["sampling"]))
    sampling["seed"] = 2
    write_trial(
        run_root,
        "run-1",
        identity=cast("dict[str, object]", first["expected"]),
        arm="arm-1",
        observed_weights_sha="b" * 64,
    )
    write_trial(
        run_root,
        "run-2",
        identity=cast("dict[str, object]", second["expected"]),
        arm="arm-1",
        observed_sampling=sampling,
    )

    code, document = _audit(design, run_root)

    assert code == 1
    codes = _codes(document)
    assert "identity_mismatch" in codes
    findings = cast("list[dict[str, object]]", document["findings"])
    messages = " ".join(cast("str", finding["message"]) for finding in findings)
    assert "weights_sha256 mismatch" in messages
    assert "seed mismatch" in messages
    assert _slot(document, 1)["state"] == "incomplete"
    assert _slot(document, 2)["state"] == "incomplete"


def test_case_12_design_digest_and_duplicate_block_label_fail(
    tmp_path: Path,
) -> None:
    design = tmp_path / "design"
    run_root = tmp_path / "state"
    first = make_slot(1, "arm-1", run_id="run-1")
    second = make_slot(2, "arm-1", run_id="run-2")
    plan = make_plan("e05", [first, second])
    write_plan(design, "1", plan)
    write_trial(
        run_root,
        "run-1",
        identity=cast("dict[str, object]", first["expected"]),
        arm="arm-1",
    )
    write_trial(
        run_root,
        "run-2",
        identity=cast("dict[str, object]", second["expected"]),
        arm="arm-1",
    )
    record_path = run_root / "runs" / "run-1" / "result.json"
    _write_state(
        run_root,
        "e05",
        1,
        {
            "block_id": "e05",
            "slot": 1,
            "arm": "arm-1",
            "worker": "worker-1",
            "status": "completed",
            "record_path": str(record_path),
            "expected": first["expected"],
        },
    )
    _write_state(
        run_root,
        "e05",
        2,
        {
            "block_id": "e05",
            "slot": 2,
            "arm": "arm-1",
            "worker": "worker-1",
            "status": "completed",
            "record_path": str(run_root / "runs" / "run-2" / "result.json"),
            "expected": second["expected"],
        },
    )
    _write_freeze(run_root, "e05", "f" * 64)

    code, document = _audit(design, run_root)

    assert code == 1
    assert "design_digest_mismatch" in _codes(document)

    conflict_design = tmp_path / "conflict-design"
    conflict_run = tmp_path / "conflict-runs"
    conflict_run.mkdir()
    write_plan(
        conflict_design,
        "1",
        make_plan(
            "same-block", [make_slot(1, "arm-1", run_id="r1")], comparison="cmp-a"
        ),
    )
    write_plan(
        conflict_design,
        "2",
        make_plan(
            "same-block", [make_slot(2, "arm-2", run_id="r2")], comparison="cmp-b"
        ),
    )
    code, document = _audit(conflict_design, conflict_run)
    assert code == 1
    assert "duplicate_block_label" in _codes(document)

    label_design = tmp_path / "label-design"
    label_run = tmp_path / "label-runs"
    label_run.mkdir()
    write_plan(
        label_design,
        "1",
        make_plan(
            "block-a", [make_slot(1, "arm-1", run_id="a1")], block_label="shared-label"
        ),
    )
    write_plan(
        label_design,
        "2",
        make_plan(
            "block-b", [make_slot(1, "arm-2", run_id="b1")], block_label="shared-label"
        ),
    )
    code, document = _audit(label_design, label_run)
    assert code == 1
    assert "duplicate_block_label" in _codes(document)


def test_scorecard_entries_come_from_the_same_report_data(
    tmp_path: Path,
) -> None:
    design = tmp_path / "design"
    run_root = tmp_path / "runs"
    slot = make_slot(1, "arm-1", run_id="run-1", checks_total=13)
    write_plan(design, "1", make_plan("e05", [slot]))
    _, _record = write_trial(
        run_root,
        "run-1",
        identity=cast("dict[str, object]", slot["expected"]),
        arm="arm-1",
        checks_total=13,
        checks_passed=11,
        status="failed",
        tokens_total=1500,
    )

    document = build_report(design, run_root, command="report")
    entries = entries_from_report(document)

    assert len(entries) == 1
    entry = entries[0]
    assert entry["id"] == "run-1"
    assert entry["valid"] is True
    assert entry["passed"] is False
    assert entry["checks_passed"] == 11
    assert entry["checks_total"] == 13
    assert entry["tokens_total"] == 1500
    assert "host_path" not in json.dumps(entry)


def test_output_does_not_publish_host_paths_or_record_paths(
    tmp_path: Path,
) -> None:
    design = tmp_path / "design"
    run_root = tmp_path / "runs"
    slot = make_slot(1, "arm-1", run_id="run-1")
    write_plan(design, "1", make_plan("e05", [slot]))
    write_trial(
        run_root,
        "run-1",
        identity=cast("dict[str, object]", slot["expected"]),
        arm="arm-1",
    )

    completed = _cli(
        "report",
        "--design",
        str(design),
        "--run-root",
        str(run_root),
        "--format",
        "markdown",
    )
    assert completed.returncode == 0
    assert str(tmp_path) not in completed.stdout
    assert "result.json" not in completed.stdout
    json_completed = _cli(
        "report",
        "--design",
        str(design),
        "--run-root",
        str(run_root),
        "--format",
        "json",
    )
    assert str(tmp_path) not in json_completed.stdout
    assert "record_path" not in json_completed.stdout


def test_runner_state_without_freeze_needs_a_dated_proof_exception(
    tmp_path: Path,
) -> None:
    design = tmp_path / "design"
    run_root = tmp_path / "state"
    slot = make_slot(1, "arm-1", run_id="run-1")
    plan = make_plan("e05", [slot])
    write_plan(design, "1", plan)
    write_trial(
        run_root,
        "run-1",
        identity=cast("dict[str, object]", slot["expected"]),
        arm="arm-1",
    )
    _write_state(
        run_root,
        "e05",
        1,
        {
            "block_id": "e05",
            "slot": 1,
            "arm": "arm-1",
            "worker": "worker-1",
            "status": "completed",
            "record_path": str(run_root / "runs" / "run-1" / "result.json"),
            "expected": slot["expected"],
        },
    )

    code, document = _audit(design, run_root)

    assert code == 1
    assert "missing_schedule_freeze" in _codes(document)

    exception: dict[str, object] = {
        "date": "2026-12-30",
        "reason": "The original freeze file did not survive the host copy.",
    }
    write_plan(design, "1", {**plan, "proof_exception": exception})
    code, document = _audit(design, run_root)

    assert code == 0
    assert "missing_schedule_freeze" not in _codes(document)
    assert "proof_exception_recorded" in _codes(document)
    exceptions = cast("list[dict[str, object]]", document["exceptions"])
    assert exceptions[0]["exception"] == exception
