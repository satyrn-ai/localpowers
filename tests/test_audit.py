"""Prove the reporting CLI reconciles a schedule with worker summaries."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path
from typing import cast

import pytest

from localpowers.audit import build_report, main, render_markdown

LEGALESS_CASE = "agentclinic-workshop-01-complaints-board"


def _without(entry: dict[str, object], *keys: str) -> dict[str, object]:
    return {key: value for key, value in entry.items() if key not in keys}


def _run_list(case: str) -> list[str]:
    return ["satyrn-evals", "run", "--case", case, "--runs", "1"]


def _plan_slot(
    number: int,
    arm: str,
    *,
    case: str = LEGALESS_CASE,
    lesson: str | None = "LPE1",
    variant: str | None = "C",
    cell: str | None = None,
    **extra: object,
) -> dict[str, object]:
    slot: dict[str, object] = {
        "slot": number,
        "arm": arm,
        "run": _run_list(case),
    }
    if lesson is not None:
        slot["lesson"] = lesson
    if variant is not None:
        slot["variant"] = variant
    if cell is not None:
        slot["cell"] = cell
    slot.update(extra)
    return slot


def _plan(block_id: str, slots: list[dict[str, object]]) -> dict[str, object]:
    return {"block_id": block_id, "slots": slots}


def _summary_slot(
    number: int,
    record_id: str | None,
    *,
    arm: str = "arm-1",
    case: str = LEGALESS_CASE,
    lesson: str | None = "LPE1",
    variant: str | None = "C",
    valid: bool = True,
    outcome: str = "passed",
    checks_passed: int = 13,
    checks_total: int = 13,
    tokens_total: int = 1000,
    turns: int = 10,
    followups: int = 0,
) -> dict[str, object]:
    slot: dict[str, object] = {
        "slot": number,
        "arm": arm,
        "case": case,
        "status": "completed",
        "mechanical_status": "valid" if valid else "invalid",
        "outcome": outcome,
        "checks_passed": checks_passed,
        "checks_total": checks_total,
        "tokens_total": tokens_total,
        "tokens_input": tokens_total - tokens_total // 3,
        "tokens_output": tokens_total // 3,
        "turns": turns,
        "duration_seconds": 60.0,
        "tool_calls": 20,
        "failed_tool_calls": 1,
        "followups": followups,
        "compactions": {"count": 0},
    }
    if lesson is not None:
        slot["lesson"] = lesson
    if variant is not None:
        slot["variant"] = variant
    if record_id is not None:
        slot["record_path"] = f"/private/host/evidence/{record_id}/result.json"
    return slot


def _write_plan(directory: Path, worker: str, plan: dict[str, object]) -> Path:
    path = directory / f"plan-worker-{worker}.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(plan) + "\n", encoding="utf-8")
    return path


def _write_summary(
    run_root: Path, worker: str, block_id: str, slots: list[dict[str, object]]
) -> Path:
    path = run_root / f"worker-{worker}" / "counted-summary.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps({"block_id": block_id, "slots": slots}) + "\n", encoding="utf-8"
    )
    return path


def _run(capsys: pytest.CaptureFixture[str], *arguments: str) -> tuple[int, str]:
    code = main(list(arguments))
    captured = capsys.readouterr()
    return code, captured.out


def _document(
    capsys: pytest.CaptureFixture[str],
    design: Path,
    run_root: Path,
    *,
    command: str = "report",
) -> dict[str, object]:
    code, output = _run(
        capsys,
        command,
        "--design",
        str(design),
        "--run-root",
        str(run_root),
        "--format",
        "json",
    )
    assert code == 0
    return cast("dict[str, object]", json.loads(output))


def _finding_codes(document: dict[str, object]) -> list[str]:
    findings = cast("list[dict[str, object]]", document["findings"])
    return [cast("str", finding["code"]) for finding in findings]


def _arm(document: dict[str, object], arm: str) -> dict[str, object]:
    arms = cast("list[dict[str, object]]", document["arms"])
    for entry in arms:
        if entry["arm"] == arm:
            return entry
    raise AssertionError(f"no arm {arm} in {[item['arm'] for item in arms]}")


def _measure(entry: dict[str, object], population: str, name: str) -> dict[str, object]:
    measures = cast("dict[str, dict[str, object]]", entry["measures"])
    return cast("dict[str, object]", measures[population][name])


def _rate(entry: dict[str, object], name: str) -> dict[str, object]:
    return cast("dict[str, object]", entry[name])


def test_report_reconciles_worker_plans_and_summaries(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    design = tmp_path / "design"
    run_root = tmp_path / "runs"
    _write_plan(
        design,
        "1",
        _plan(
            "e05",
            [_plan_slot(1, "LPE1 control"), _plan_slot(2, "LPE1 remedy", variant="T")],
        ),
    )
    _write_plan(
        design,
        "2",
        _plan("e05", [_plan_slot(3, "LPE2 control", lesson="LPE2")]),
    )
    _write_summary(
        run_root,
        "1",
        "e05",
        [
            _summary_slot(1, "run-1", arm="LPE1 control"),
            _summary_slot(2, "run-2", arm="LPE1 remedy", variant="T"),
        ],
    )
    _write_summary(
        run_root,
        "2",
        "e05",
        [_summary_slot(3, "run-3", arm="LPE2 control", lesson="LPE2")],
    )

    code, output = _run(
        capsys,
        "report",
        "--design",
        str(design),
        "--run-root",
        str(run_root),
        "--format",
        "json",
    )

    document = cast("dict[str, object]", json.loads(output))
    assert code == 0
    assert document["schema_version"] == 2
    assert document["command"] == "report"
    assert document["totals"] == {
        "scheduled": 3,
        "recorded": 3,
        "invalid": 0,
        "incomplete": 0,
        "started_without_record": 0,
        "unstarted": 0,
        "valid": 3,
    }
    assert document["findings"] == []
    slots = cast("list[dict[str, object]]", document["slots"])
    assert [slot["state"] for slot in slots] == ["recorded"] * 3
    assert [slot["run_id"] for slot in slots] == ["run-1", "run-2", "run-3"]
    assert [slot["worker"] for slot in slots] == ["worker-1", "worker-1", "worker-2"]
    assert cast("list[str]", document["workers"]) == ["worker-1", "worker-2"]
    assert _arm(document, "LPE1 control")["planned"] == 1


def test_unstarted_and_missing_record_are_separate_states(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    design = tmp_path / "plan-worker-1.json"
    design.write_text(
        json.dumps(
            _plan(
                "e05",
                [
                    _plan_slot(1, "arm-1"),
                    _plan_slot(2, "arm-1"),
                    _plan_slot(3, "arm-1"),
                ],
            )
        )
        + "\n",
        encoding="utf-8",
    )
    run_root = tmp_path / "runs"
    _write_summary(
        run_root,
        "1",
        "e05",
        [_summary_slot(1, "run-1"), _summary_slot(2, None)],
    )

    code, output = _run(
        capsys,
        "audit",
        "--design",
        str(design),
        "--run-root",
        str(run_root),
        "--format",
        "json",
    )

    assert code == 1
    document = cast("dict[str, object]", json.loads(output))
    slots = cast("list[dict[str, object]]", document["slots"])
    assert [slot["state"] for slot in slots] == [
        "recorded",
        "started_without_record",
        "unstarted",
    ]
    assert slots[1]["run_id"] is None
    assert slots[2]["run_id"] is None
    assert slots[2]["worker"] is None
    assert document["totals"] == {
        "scheduled": 3,
        "recorded": 1,
        "invalid": 0,
        "incomplete": 0,
        "started_without_record": 1,
        "unstarted": 1,
        "valid": 1,
    }
    assert "started_without_record" in _finding_codes(document)
    assert "unstarted_trial" in _finding_codes(document)
    document = _document(capsys, design, run_root)
    entry = _arm(document, "arm-1")
    assert entry["states"] == {
        "recorded": 1,
        "invalid": 0,
        "incomplete": 0,
        "started_without_record": 1,
        "unstarted": 1,
    }
    assert entry["valid"] == 1
    assert entry["invalid"] == 0


def test_audit_fails_for_duplicate_position_duplicate_run_id_and_worker_mismatch(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    design = tmp_path / "design"
    _write_plan(
        design, "1", _plan("e05", [_plan_slot(1, "arm-1"), _plan_slot(2, "arm-1")])
    )
    run_root = tmp_path / "runs"
    _write_summary(
        run_root,
        "1",
        "e05",
        [_summary_slot(1, "run-1"), _summary_slot(2, "run-2")],
    )
    _write_summary(
        run_root,
        "2",
        "e05",
        [_summary_slot(1, "run-3"), _summary_slot(2, "run-1")],
    )

    code, output = _run(
        capsys,
        "audit",
        "--design",
        str(design),
        "--run-root",
        str(run_root),
    )

    document = cast("dict[str, object]", json.loads(output))
    codes = _finding_codes(document)
    assert code == 1
    assert "duplicate_position" in codes
    assert "duplicate_run_id" in codes
    assert "worker_mismatch" in codes
    errors = [
        finding
        for finding in cast("list[dict[str, object]]", document["findings"])
        if finding["severity"] == "error"
    ]
    assert all(finding["block_id"] == "e05" for finding in errors)


def test_audit_fails_for_a_shared_plan_slot_and_an_unknown_block(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    design = tmp_path / "design"
    _write_plan(design, "1", _plan("e05", [_plan_slot(1, "arm-1")]))
    _write_plan(design, "2", _plan("e05", [_plan_slot(1, "arm-2")]))
    run_root = tmp_path / "runs"
    _write_summary(run_root, "1", "other-block", [_summary_slot(1, "run-1")])

    code, output = _run(
        capsys,
        "audit",
        "--design",
        str(design),
        "--run-root",
        str(run_root),
    )

    codes = _finding_codes(cast("dict[str, object]", json.loads(output)))
    assert code == 1
    assert "duplicate_plan_slot" in codes
    assert "unknown_block" in codes


def test_invalid_trial_earns_no_valid_pass_and_keeps_its_cost(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    design = tmp_path / "plan-worker-1.json"
    design.write_text(
        json.dumps(
            _plan(
                "e05",
                [
                    _plan_slot(1, "gate", variant="T"),
                    _plan_slot(2, "gate", variant="T"),
                    _plan_slot(3, "gate", variant="T"),
                ],
            )
        )
        + "\n",
        encoding="utf-8",
    )
    run_root = tmp_path / "runs"
    _write_summary(
        run_root,
        "1",
        "e05",
        [
            _summary_slot(1, "run-1", arm="gate", variant="T", tokens_total=1000),
            _summary_slot(
                2,
                "run-2",
                arm="gate",
                variant="T",
                valid=False,
                outcome="passed",
                tokens_total=8000,
            ),
            _summary_slot(
                3,
                "run-3",
                arm="gate",
                variant="T",
                valid=False,
                outcome="agent_failed",
                checks_passed=5,
                tokens_total=3000,
            ),
        ],
    )

    document = _document(capsys, design, run_root)

    entry = _arm(document, "gate")
    assert entry["planned"] == 3
    assert entry["valid"] == 1
    assert entry["invalid"] == 2
    assert _rate(entry, "fixed_pass") == {
        "numerator": 1,
        "denominator": 3,
        "rate": pytest.approx(1 / 3),
        "population": "planned trials",
        "unit": "trials",
        "missing": 0,
        "aggregation": "count",
        "direction": "higher is better",
    }
    assert _rate(entry, "valid_only_pass")["numerator"] == 1
    assert _rate(entry, "valid_only_pass")["denominator"] == 1
    assert _rate(entry, "all_check_rate")["numerator"] == 31
    assert _rate(entry, "all_check_rate")["denominator"] == 39
    assert _rate(entry, "valid_check_rate")["numerator"] == 13
    assert _rate(entry, "valid_check_rate")["denominator"] == 13
    tokens = _measure(entry, "all", "tokens_total")
    assert tokens["total"] == 12000
    assert tokens["invalid_total"] == 11000
    assert tokens["largest"] == {"slot": 2, "value": 8000}
    slots = cast("list[dict[str, object]]", document["slots"])
    assert [slot["passed"] for slot in slots] == [True, False, False]
    assert "invalid_pass_claim" in _finding_codes(document)


def test_more_passed_checks_with_a_lower_valid_check_rate_keeps_both_denominators(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    design = tmp_path / "plan-worker-1.json"
    design.write_text(
        json.dumps(
            _plan(
                "e05",
                [
                    _plan_slot(1, "LPE7 control", lesson="LPE7", variant="C"),
                    _plan_slot(2, "LPE7 remedy", lesson="LPE7", variant="T"),
                ],
            )
        )
        + "\n",
        encoding="utf-8",
    )
    run_root = tmp_path / "runs"
    _write_summary(
        run_root,
        "1",
        "e05",
        [
            _summary_slot(
                1,
                "run-1",
                arm="LPE7 control",
                lesson="LPE7",
                checks_passed=34,
                checks_total=52,
            ),
            _summary_slot(
                2,
                "run-2",
                arm="LPE7 remedy",
                lesson="LPE7",
                variant="T",
                checks_passed=48,
                checks_total=91,
            ),
        ],
    )

    document = _document(capsys, design, run_root)

    control = _rate(_arm(document, "LPE7 control"), "valid_check_rate")
    treatment = _rate(_arm(document, "LPE7 remedy"), "valid_check_rate")
    assert (control["numerator"], control["denominator"]) == (34, 52)
    assert (treatment["numerator"], treatment["denominator"]) == (48, 91)
    assert cast("float", treatment["rate"]) < cast("float", control["rate"])
    markdown = render_markdown(document)
    assert "34/52" in markdown
    assert "48/91" in markdown


def test_lower_median_with_a_higher_total_keeps_the_invalid_cost_visible(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    design = tmp_path / "plan-worker-1.json"
    design.write_text(
        json.dumps(
            _plan(
                "e05",
                [
                    _plan_slot(1, "LPE5 control", lesson="LPE5", variant="C"),
                    _plan_slot(2, "LPE5 control", lesson="LPE5", variant="C"),
                    _plan_slot(3, "LPE5 remedy", lesson="LPE5", variant="T"),
                    _plan_slot(4, "LPE5 remedy", lesson="LPE5", variant="T"),
                ],
            )
        )
        + "\n",
        encoding="utf-8",
    )
    run_root = tmp_path / "runs"
    _write_summary(
        run_root,
        "1",
        "e05",
        [
            _summary_slot(
                1, "run-1", arm="LPE5 control", lesson="LPE5", tokens_total=4000
            ),
            _summary_slot(
                2, "run-2", arm="LPE5 control", lesson="LPE5", tokens_total=4000
            ),
            _summary_slot(
                3,
                "run-3",
                arm="LPE5 remedy",
                lesson="LPE5",
                variant="T",
                tokens_total=2000,
            ),
            _summary_slot(
                4,
                "run-4",
                arm="LPE5 remedy",
                lesson="LPE5",
                variant="T",
                valid=False,
                outcome="agent_failed",
                tokens_total=20000,
            ),
        ],
    )

    document = _document(capsys, design, run_root)

    entry = _arm(document, "LPE5 remedy")
    all_tokens = _measure(entry, "all", "tokens_total")
    valid_tokens = _measure(entry, "valid", "tokens_total")
    assert all_tokens["median"] == 11000.0
    assert all_tokens["total"] == 22000
    assert valid_tokens["median"] == 2000.0
    assert valid_tokens["total"] == 2000
    assert all_tokens["invalid_total"] == 20000
    assert all_tokens["missing"] == 0
    assert all_tokens["direction"] == "lower is better"
    index = cast("list[dict[str, object]]", document["index"])
    assert index[0]["status"] == "computed"


def test_measured_zero_and_missing_measurement_differ(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    design = tmp_path / "plan-worker-1.json"
    design.write_text(
        json.dumps(_plan("e05", [_plan_slot(1, "arm-1"), _plan_slot(2, "arm-1")]))
        + "\n",
        encoding="utf-8",
    )
    run_root = tmp_path / "runs"
    _write_summary(
        run_root,
        "1",
        "e05",
        [
            _summary_slot(1, "run-1", followups=0),
            _without(_summary_slot(2, "run-2"), "followups"),
        ],
    )

    document = _document(capsys, design, run_root)

    followups = _measure(_arm(document, "arm-1"), "all", "followups")
    assert followups["count"] == 1
    assert followups["missing"] == 1
    assert followups["total"] == 0
    findings = cast("list[dict[str, object]]", document["findings"])
    missing = [
        finding for finding in findings if finding["code"] == "missing_measurement"
    ]
    assert len(missing) == 1
    assert missing[0]["severity"] == "warning"
    assert missing[0]["slot"] == 2
    assert "followups" in cast("str", missing[0]["message"])


def test_index_is_suppressed_for_a_missing_measurement_and_a_zero_denominator(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    design = tmp_path / "plan-worker-1.json"
    design.write_text(
        json.dumps(
            _plan(
                "e05",
                [
                    _plan_slot(1, "A control", lesson="LPE-A", variant="C"),
                    _plan_slot(2, "A control", lesson="LPE-A", variant="C"),
                    _plan_slot(3, "A treatment", lesson="LPE-A", variant="T"),
                    _plan_slot(4, "A treatment", lesson="LPE-A", variant="T"),
                    _plan_slot(5, "B control", lesson="LPE-B", variant="C"),
                    _plan_slot(6, "B control", lesson="LPE-B", variant="C"),
                    _plan_slot(7, "B treatment", lesson="LPE-B", variant="T"),
                    _plan_slot(8, "B treatment", lesson="LPE-B", variant="T"),
                ],
            )
        )
        + "\n",
        encoding="utf-8",
    )
    run_root = tmp_path / "runs"
    _write_summary(
        run_root,
        "1",
        "e05",
        [
            _summary_slot(1, "run-1", arm="A control", lesson="LPE-A", turns=0),
            _summary_slot(2, "run-2", arm="A control", lesson="LPE-A", turns=0),
            _summary_slot(
                3, "run-3", arm="A treatment", lesson="LPE-A", variant="T", turns=5
            ),
            _summary_slot(
                4, "run-4", arm="A treatment", lesson="LPE-A", variant="T", turns=5
            ),
            _summary_slot(5, "run-5", arm="B control", lesson="LPE-B"),
            _without(
                _summary_slot(6, "run-6", arm="B control", lesson="LPE-B"),
                "tokens_total",
            ),
            _summary_slot(
                7, "run-7", arm="B treatment", lesson="LPE-B", variant="T", turns=5
            ),
            _summary_slot(
                8, "run-8", arm="B treatment", lesson="LPE-B", variant="T", turns=5
            ),
        ],
    )

    document = _document(capsys, design, run_root)

    index = {
        cast("str", entry["lesson"]): entry
        for entry in cast("list[dict[str, object]]", document["index"])
    }
    first = index["LPE-A"]
    second = index["LPE-B"]
    assert first["status"] == "suppressed"
    assert first["reason"] == "zero_denominator"
    assert first["weights"] == []
    assert second["status"] == "suppressed"
    assert second["reason"] == "missing_measurement"
    assert second["weights"] == []
    treatment = cast("dict[str, object]", first["treatment"])
    assert treatment["recorded"] == 2


def test_index_sensitivity_reports_a_tradeoff_when_the_weights_switch_direction(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    design = tmp_path / "plan-worker-1.json"
    design.write_text(
        json.dumps(
            _plan(
                "e05",
                [
                    _plan_slot(1, "control", lesson="LPE1", variant="C"),
                    _plan_slot(2, "control", lesson="LPE1", variant="C"),
                    _plan_slot(3, "treatment", lesson="LPE1", variant="T"),
                    _plan_slot(4, "treatment", lesson="LPE1", variant="T"),
                ],
            )
        )
        + "\n",
        encoding="utf-8",
    )
    run_root = tmp_path / "runs"
    _write_summary(
        run_root,
        "1",
        "e05",
        [
            _summary_slot(1, "run-1", arm="control", tokens_total=1000, turns=10),
            _summary_slot(2, "run-2", arm="control", tokens_total=1000, turns=10),
            _summary_slot(
                3,
                "run-3",
                arm="treatment",
                variant="T",
                tokens_total=1600,
                turns=5,
            ),
            _summary_slot(
                4,
                "run-4",
                arm="treatment",
                variant="T",
                tokens_total=1600,
                turns=5,
            ),
        ],
    )

    document = _document(capsys, design, run_root)

    entry = cast("list[dict[str, object]]", document["index"])[0]
    assert entry["status"] == "tradeoff"
    assert entry["token_ratio"] == pytest.approx(1.6)
    assert entry["turn_ratio"] == pytest.approx(0.5)
    assert entry["weights"] == [
        {"weight": 0.25, "index": pytest.approx(77.5)},
        {"weight": 0.5, "index": pytest.approx(105.0)},
        {"weight": 0.75, "index": pytest.approx(132.5)},
    ]
    assert entry["direction"] is None
    control = cast("dict[str, object]", entry["control"])
    treatment = cast("dict[str, object]", entry["treatment"])
    assert control["tokens_per_planned_trial"] == pytest.approx(1000.0)
    assert treatment["turns_per_planned_trial"] == pytest.approx(5.0)


def test_e04_cell_and_arm_schema_is_reconciled(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    design = tmp_path / "plan-worker-1.json"
    design.write_text(
        json.dumps(
            _plan(
                "e04",
                [
                    {
                        "slot": 1,
                        "arm": "stock plain",
                        "cell": "A",
                        "run": _run_list(LEGALESS_CASE),
                    },
                    {
                        "slot": 2,
                        "arm": "C",
                        "cell": "A",
                        "run": _run_list(LEGALESS_CASE),
                    },
                ],
            )
        )
        + "\n",
        encoding="utf-8",
    )
    run_root = tmp_path / "runs"
    _write_summary(
        run_root,
        "1",
        "e04",
        [
            _summary_slot(1, "run-1", arm="stock plain", lesson=None, variant=None)
            | {"cell": "A"},
            _summary_slot(2, "run-2", arm="C", lesson=None, variant=None)
            | {"cell": "A"},
        ],
    )

    document = _document(capsys, design, run_root)

    slots = cast("list[dict[str, object]]", document["slots"])
    assert [slot["lesson"] for slot in slots] == ["A", "A"]
    assert [slot["variant"] for slot in slots] == [None, "C"]
    assert [slot["case"] for slot in slots] == [LEGALESS_CASE, LEGALESS_CASE]
    assert document["findings"] == []
    index = cast("list[dict[str, object]]", document["index"])
    assert len(index) == 1
    assert index[0]["status"] == "suppressed"
    assert index[0]["reason"] == "no_pair"


def test_worker_breakdown_lists_all_observations(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    design = tmp_path / "design"
    _write_plan(
        design,
        "1",
        _plan("e05", [_plan_slot(number, "arm-1") for number in range(1, 5)]),
    )
    _write_plan(
        design,
        "2",
        _plan("e05", [_plan_slot(number, "arm-1") for number in range(5, 9)]),
    )
    run_root = tmp_path / "runs"
    _write_summary(
        run_root,
        "1",
        "e05",
        [
            _summary_slot(1, "run-1"),
            _summary_slot(2, "run-2"),
            _summary_slot(3, "run-3"),
            _summary_slot(4, "run-4", valid=False, outcome="agent_failed"),
        ],
    )
    _write_summary(
        run_root,
        "2",
        "e05",
        [
            _summary_slot(5, "run-5", valid=False, outcome="agent_failed"),
            _summary_slot(6, "run-6", valid=False, outcome="agent_failed"),
            _summary_slot(7, "run-7", valid=False, outcome="agent_failed"),
            _summary_slot(8, "run-8"),
        ],
    )

    document = _document(capsys, design, run_root)

    entry = _arm(document, "arm-1")
    assert entry["by_worker"] == [
        {
            "worker": "worker-1",
            "planned": 4,
            "recorded": 4,
            "valid": 3,
            "invalid": 1,
            "incomplete": 0,
            "started_without_record": 0,
            "unstarted": 0,
            "passed": 3,
            "failed": 0,
            "failures": 1,
        },
        {
            "worker": "worker-2",
            "planned": 4,
            "recorded": 4,
            "valid": 1,
            "invalid": 3,
            "incomplete": 0,
            "started_without_record": 0,
            "unstarted": 0,
            "passed": 1,
            "failed": 0,
            "failures": 3,
        },
    ]
    markdown = render_markdown(document)
    assert "worker-2" in markdown


def test_markdown_report_renders_from_the_json_document(tmp_path: Path) -> None:
    design = tmp_path / "plan-worker-1.json"
    design.write_text(
        json.dumps(_plan("e05", [_plan_slot(1, "arm-1")])) + "\n", encoding="utf-8"
    )
    run_root = tmp_path / "runs"
    _write_summary(run_root, "1", "e05", [_summary_slot(1, "run-1")])

    document = build_report(design, run_root, command="report")
    markdown = render_markdown(document)

    assert markdown.startswith("# Localpowers evaluation report")
    assert "| arm-1 |" in markdown
    assert "schema" in markdown.lower()
    assert "/private/host" not in markdown
    assert "result.json" not in markdown

    arms = cast("list[dict[str, object]]", document["arms"])
    cast("dict[str, object]", arms[0]["fixed_pass"])["numerator"] = 7
    changed = render_markdown(document)
    assert "| arm-1 |" in changed
    assert changed != markdown
    assert "7/1" in changed


def test_the_cli_runs_end_to_end_in_json_and_fails_on_a_mismatch(
    tmp_path: Path,
) -> None:
    design = tmp_path / "plan-worker-1.json"
    design.write_text(
        json.dumps(
            _plan(
                "e05",
                [
                    _plan_slot(1, "arm-1"),
                    _plan_slot(2, "arm-1"),
                ],
            )
        )
        + "\n",
        encoding="utf-8",
    )
    run_root = tmp_path / "runs"
    _write_summary(
        run_root,
        "1",
        "e05",
        [_summary_slot(1, "run-1"), _summary_slot(2, "run-2")],
    )

    ok = subprocess.run(
        [
            sys.executable,
            "-m",
            "localpowers",
            "audit",
            "--design",
            str(design),
            "--run-root",
            str(run_root),
        ],
        capture_output=True,
        text=True,
        check=False,
    )
    _write_summary(run_root, "2", "e05", [_summary_slot(1, "run-9")])
    refused = subprocess.run(
        [
            sys.executable,
            "-m",
            "localpowers",
            "audit",
            "--design",
            str(design),
            "--run-root",
            str(run_root),
        ],
        capture_output=True,
        text=True,
        check=False,
    )

    document = cast("dict[str, object]", json.loads(ok.stdout))
    assert ok.returncode == 0
    assert document["command"] == "audit"
    assert "arms" not in document
    totals = cast("dict[str, object]", document["totals"])
    assert totals["unstarted"] == 0
    assert totals["recorded"] == 2
    assert refused.returncode == 1
    refused_document = cast("dict[str, object]", json.loads(refused.stdout))
    assert "duplicate_position" in _finding_codes(refused_document)


def test_audit_fails_when_no_trials_are_scheduled(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    design = tmp_path / "plan-worker-1.json"
    design.write_text(json.dumps(_plan("e05", [])) + "\n", encoding="utf-8")
    run_root = tmp_path / "runs"
    _write_summary(run_root, "1", "e05", [])

    code, output = _run(
        capsys,
        "audit",
        "--design",
        str(design),
        "--run-root",
        str(run_root),
        "--format",
        "json",
    )

    codes = _finding_codes(cast("dict[str, object]", json.loads(output)))
    assert code == 1
    assert "no_scheduled_trials" in codes


def test_report_keeps_counts_but_suppresses_the_index_on_any_error(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    design = tmp_path / "plan-worker-1.json"
    design.write_text(
        json.dumps(
            _plan(
                "e05",
                [
                    _plan_slot(1, "control", lesson="LPE1", variant="C"),
                    _plan_slot(2, "treatment", lesson="LPE1", variant="T"),
                ],
            )
        )
        + "\n",
        encoding="utf-8",
    )
    run_root = tmp_path / "runs"
    _write_summary(
        run_root,
        "1",
        "e05",
        [
            _summary_slot(1, "run-1", arm="control", lesson="LPE1", checks_passed=1),
            _summary_slot(2, "run-2", arm="treatment", lesson="LPE1", variant="T"),
        ],
    )

    document = _document(capsys, design, run_root)

    assert _finding_codes(document) == ["contradictory_record"]
    assert _arm(document, "control")["planned"] == 1
    assert cast("dict[str, object]", document["totals"])["recorded"] == 2
    index = cast("list[dict[str, object]]", document["index"])
    assert len(index) == 1
    assert index[0]["status"] == "suppressed"
    assert index[0]["reason"] == "audit_error"
    assert index[0]["index"] is None
    assert index[0]["weights"] == []


def test_check_rates_use_check_units_and_count_a_zero_cap_as_missing(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    design = tmp_path / "plan-worker-1.json"
    design.write_text(
        json.dumps(
            _plan(
                "e05",
                [
                    _plan_slot(1, "arm-1", lesson="LPE1", variant="C"),
                    _plan_slot(2, "arm-1", lesson="LPE1", variant="C"),
                ],
            )
        )
        + "\n",
        encoding="utf-8",
    )
    run_root = tmp_path / "runs"
    _write_summary(
        run_root,
        "1",
        "e05",
        [
            _summary_slot(1, "run-1", arm="arm-1", lesson="LPE1"),
            _summary_slot(
                2,
                "run-2",
                arm="arm-1",
                lesson="LPE1",
                valid=False,
                outcome="agent_failed",
                checks_passed=0,
                checks_total=0,
            ),
        ],
    )

    document = _document(capsys, design, run_root)

    entry = _arm(document, "arm-1")
    all_checks = _rate(entry, "all_check_rate")
    valid_checks = _rate(entry, "valid_check_rate")
    assert all_checks["unit"] == "checks"
    assert all_checks["aggregation"] == "count"
    assert (all_checks["numerator"], all_checks["denominator"]) == (13, 13)
    assert all_checks["missing"] == 1
    assert valid_checks["unit"] == "checks"
    assert (valid_checks["numerator"], valid_checks["denominator"]) == (13, 13)


def test_valid_pass_with_zero_or_absent_checks_fails_the_audit(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    design = tmp_path / "plan-worker-1.json"
    design.write_text(
        json.dumps(_plan("e05", [_plan_slot(1, "arm-1"), _plan_slot(2, "arm-1")]))
        + "\n",
        encoding="utf-8",
    )
    run_root = tmp_path / "runs"
    _write_summary(
        run_root,
        "1",
        "e05",
        [
            _summary_slot(1, "run-1", checks_passed=0, checks_total=0),
            _without(
                _summary_slot(2, "run-2"),
                "checks_passed",
                "checks_total",
            ),
        ],
    )

    code, output = _run(
        capsys,
        "audit",
        "--design",
        str(design),
        "--run-root",
        str(run_root),
        "--format",
        "json",
    )

    document = cast("dict[str, object]", json.loads(output))
    findings = [
        finding
        for finding in cast("list[dict[str, object]]", document["findings"])
        if finding["code"] == "contradictory_record"
    ]
    assert code == 1
    assert [finding["slot"] for finding in findings] == [1, 2]


def test_non_integer_negative_or_over_total_checks_fail_the_audit(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    design = tmp_path / "plan-worker-1.json"
    design.write_text(
        json.dumps(
            _plan("e05", [_plan_slot(number, "arm-1") for number in range(1, 4)])
        )
        + "\n",
        encoding="utf-8",
    )
    run_root = tmp_path / "runs"
    _write_summary(
        run_root,
        "1",
        "e05",
        [
            _summary_slot(
                1,
                "run-1",
                valid=True,
                outcome="failed",
                checks_passed=-1,
                checks_total=5,
            ),
            _summary_slot(
                2,
                "run-2",
                valid=True,
                outcome="failed",
                checks_passed=6,
                checks_total=5,
            ),
            _summary_slot(3, "run-3", valid=True, outcome="failed", checks_total=5)
            | {"checks_passed": 2.5},
        ],
    )

    code, output = _run(
        capsys,
        "audit",
        "--design",
        str(design),
        "--run-root",
        str(run_root),
        "--format",
        "json",
    )

    document = cast("dict[str, object]", json.loads(output))
    findings = [
        finding
        for finding in cast("list[dict[str, object]]", document["findings"])
        if finding["code"] == "invalid_checks"
    ]
    assert code == 1
    assert [finding["slot"] for finding in findings] == [1, 2, 3]


def test_missing_or_unknown_mechanical_status_on_a_recorded_entry_fails_the_audit(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    design = tmp_path / "plan-worker-1.json"
    design.write_text(
        json.dumps(_plan("e05", [_plan_slot(1, "arm-1"), _plan_slot(2, "arm-1")]))
        + "\n",
        encoding="utf-8",
    )
    run_root = tmp_path / "runs"
    _write_summary(
        run_root,
        "1",
        "e05",
        [
            _without(_summary_slot(1, "run-1"), "mechanical_status"),
            _summary_slot(2, "run-2") | {"mechanical_status": "pending"},
        ],
    )

    code, output = _run(
        capsys,
        "audit",
        "--design",
        str(design),
        "--run-root",
        str(run_root),
        "--format",
        "json",
    )

    document = cast("dict[str, object]", json.loads(output))
    findings = [
        finding
        for finding in cast("list[dict[str, object]]", document["findings"])
        if finding["code"] == "invalid_mechanical_status"
    ]
    assert code == 1
    assert [finding["slot"] for finding in findings] == [1, 2]
    assert all(finding["severity"] == "error" for finding in findings)


def test_arm_label_across_lessons_is_rejected_and_not_grouped(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    design = tmp_path / "plan-worker-1.json"
    design.write_text(
        json.dumps(
            _plan(
                "e05",
                [
                    _plan_slot(1, "shared", lesson="L1", variant="C"),
                    _plan_slot(2, "shared", lesson="L2", variant="C"),
                ],
            )
        )
        + "\n",
        encoding="utf-8",
    )
    run_root = tmp_path / "runs"
    _write_summary(
        run_root,
        "1",
        "e05",
        [
            _summary_slot(1, "run-1", arm="shared", lesson="L1"),
            _summary_slot(2, "run-2", arm="shared", lesson="L2"),
        ],
    )

    code, output = _run(
        capsys,
        "audit",
        "--design",
        str(design),
        "--run-root",
        str(run_root),
        "--format",
        "json",
    )
    document = _document(capsys, design, run_root)
    arms = [
        entry
        for entry in cast("list[dict[str, object]]", document["arms"])
        if entry["arm"] == "shared"
    ]
    assert code == 1
    assert "arm_label_conflict" in _finding_codes(
        cast("dict[str, object]", json.loads(output))
    )
    assert len(arms) == 2


def test_multiple_arms_for_a_variant_in_one_lesson_suppress_the_index(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    design = tmp_path / "plan-worker-1.json"
    design.write_text(
        json.dumps(
            _plan(
                "e05",
                [
                    _plan_slot(1, "ctrl-a", lesson="L1", variant="C"),
                    _plan_slot(2, "ctrl-b", lesson="L1", variant="C"),
                    _plan_slot(3, "treat", lesson="L1", variant="T"),
                ],
            )
        )
        + "\n",
        encoding="utf-8",
    )
    run_root = tmp_path / "runs"
    _write_summary(
        run_root,
        "1",
        "e05",
        [
            _summary_slot(1, "run-1", arm="ctrl-a", lesson="L1"),
            _summary_slot(2, "run-2", arm="ctrl-b", lesson="L1"),
            _summary_slot(3, "run-3", arm="treat", lesson="L1", variant="T"),
        ],
    )

    code, output = _run(
        capsys,
        "audit",
        "--design",
        str(design),
        "--run-root",
        str(run_root),
        "--format",
        "json",
    )
    document = _document(capsys, design, run_root)
    index = cast("list[dict[str, object]]", document["index"])
    assert code == 1
    assert "ambiguous_variant" in _finding_codes(
        cast("dict[str, object]", json.loads(output))
    )
    assert len(index) == 1
    assert index[0]["status"] == "suppressed"
    assert index[0]["reason"] == "ambiguous_variant"
    assert index[0]["index"] is None
    assert index[0]["weights"] == []


def test_negative_or_nonfinite_resources_do_not_contribute(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    design = tmp_path / "plan-worker-1.json"
    design.write_text(
        json.dumps(
            _plan("e05", [_plan_slot(number, "arm-1") for number in range(1, 4)])
        )
        + "\n",
        encoding="utf-8",
    )
    run_root = tmp_path / "runs"
    _write_summary(
        run_root,
        "1",
        "e05",
        [
            _summary_slot(1, "run-1", tokens_total=1000),
            _summary_slot(2, "run-2") | {"tokens_total": -5000},
            _summary_slot(3, "run-3") | {"tokens_total": float("nan")},
        ],
    )

    document = _document(capsys, design, run_root)

    tokens = _measure(_arm(document, "arm-1"), "all", "tokens_total")
    findings = cast("list[dict[str, object]]", document["findings"])
    invalid = [
        finding for finding in findings if finding["code"] == "invalid_measurement"
    ]
    assert tokens["total"] == 1000
    assert tokens["count"] == 1
    assert tokens["missing"] == 2
    assert tokens["largest"] == {"slot": 1, "value": 1000}
    assert tokens["per_valid_pass"] is None
    assert sorted(cast("int", finding["slot"]) for finding in invalid) == [2, 3]
    assert all(finding["severity"] == "error" for finding in invalid)
    assert "missing_measurement" not in _finding_codes(document)


def test_largest_failure_per_valid_pass_turns_total_and_markdown_columns(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    design = tmp_path / "plan-worker-1.json"
    design.write_text(
        json.dumps(
            _plan(
                "e05",
                [
                    _plan_slot(1, "mixed", lesson="L1", variant="C"),
                    _plan_slot(2, "mixed", lesson="L1", variant="C"),
                    _plan_slot(3, "mixed", lesson="L1", variant="C"),
                    _plan_slot(4, "failing", lesson="L2", variant="C"),
                    _plan_slot(5, "missing", lesson="L3", variant="C"),
                ],
            )
        )
        + "\n",
        encoding="utf-8",
    )
    run_root = tmp_path / "runs"
    _write_summary(
        run_root,
        "1",
        "e05",
        [
            _summary_slot(
                1, "run-1", arm="mixed", lesson="L1", tokens_total=12000, turns=50
            ),
            _summary_slot(
                2, "run-2", arm="mixed", lesson="L1", tokens_total=1000, turns=10
            ),
            _summary_slot(
                3,
                "run-3",
                arm="mixed",
                lesson="L1",
                valid=False,
                outcome="agent_failed",
                checks_passed=5,
                tokens_total=9000,
                turns=30,
            ),
            _summary_slot(
                4,
                "run-4",
                arm="failing",
                lesson="L2",
                valid=False,
                outcome="agent_failed",
                checks_passed=5,
                tokens_total=7000,
                turns=20,
            ),
            _without(
                _summary_slot(5, "run-5", arm="missing", lesson="L3", turns=5),
                "tokens_total",
            ),
        ],
    )

    document = _document(capsys, design, run_root)

    mixed = _arm(document, "mixed")
    all_tokens = _measure(mixed, "all", "tokens_total")
    valid_tokens = _measure(mixed, "valid", "tokens_total")
    all_turns = _measure(mixed, "all", "turns")
    valid_turns = _measure(mixed, "valid", "turns")
    assert all_tokens["total"] == 22000
    assert all_tokens["largest"] == {"slot": 1, "value": 12000}
    assert all_tokens["largest_failure"] == {"slot": 3, "value": 9000}
    assert all_tokens["per_valid_pass"] == 11000.0
    assert valid_tokens["per_valid_pass"] is None
    assert valid_tokens["largest_failure"] is None
    assert all_turns["total"] == 90
    assert all_turns["largest_failure"] == {"slot": 3, "value": 30}
    assert all_turns["per_valid_pass"] == 45.0
    assert valid_turns["per_valid_pass"] is None
    failing_tokens = _measure(_arm(document, "failing"), "all", "tokens_total")
    assert failing_tokens["largest_failure"] == {"slot": 4, "value": 7000}
    assert failing_tokens["per_valid_pass"] is None
    missing_tokens = _measure(_arm(document, "missing"), "all", "tokens_total")
    assert missing_tokens["total"] is None
    assert missing_tokens["per_valid_pass"] is None
    markdown = render_markdown(document)
    for column in (
        "Turns total",
        "Tokens per valid pass",
        "Max failure tokens",
        "Max failure turns",
    ):
        assert column in markdown
    assert "11000.0" in markdown
    assert "9000 (slot 3)" in markdown
    assert "30 (slot 3)" in markdown
    assert "7000 (slot 4)" in markdown
