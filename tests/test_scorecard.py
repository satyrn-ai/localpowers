"""Prove the scorecard exporter writes sanitized per-trial entries."""

from __future__ import annotations

import json
from pathlib import Path
from typing import cast

import pytest

from localpowers.audit import build_report
from localpowers.scorecard import (
    entries_from_report,
    entry_from_record,
    export_scorecard,
    load_entries,
    main,
    render_scorecard,
)
from reporting_fixtures import make_plan, make_slot, write_plan, write_trial


def _record(run_id: str) -> dict[str, object]:
    return {
        "schema_version": 5,
        "run_id": run_id,
        "case": "agentclinic-01-home-page",
        "case_sha256": "a" * 64,
        "agent": {
            "name": "satyrn-agent",
            "version": "0.1.0",
            "model": "satyrn-local/ternary-bonsai-2-9b",
            "reasoning": "off",
        },
        "model": "satyrn-local/ternary-bonsai-2-9b",
        "model_sha256": "b" * 64,
        "status": "failed",
        "mechanical_status": "valid",
        "agent_exit_code": 0,
        "checks": {
            "grader_tests/test_phase1_home.py::test_home_has_html5_doctype": {
                "status": "passed",
                "exit_code": 0,
            },
            "grader_tests/test_phase1_home.py::test_home_renders_the_shared_layout": {
                "status": "failed",
                "exit_code": 1,
            },
        },
        "metrics": {
            "turns": 12,
            "tool_calls": 11,
            "failed_tool_calls": 2,
            "tokens": {"input": 300, "output": 40, "total": 340},
            "compactions": {"count": 1},
            "trace": "measured",
        },
        "timing": {"started_at": "2026-12-27T18:09:13Z", "duration_seconds": 67.4},
        "layout": {
            "out_of_layout": [
                ".pydantic-ai-harness/tool-output/tool",
                "conftest.py",
            ]
        },
        "sandbox": {"hardware": {"qualified": True}},
        "error": {"stage": "agent", "message": "hidden message"},
        "artifacts": {"root": "/private/host/path"},
    }


def test_export_writes_one_sanitized_entry_per_record(tmp_path: Path) -> None:
    run_dir = tmp_path / "runs" / "run-one"
    run_dir.mkdir(parents=True)
    (run_dir / "result.json").write_text(json.dumps(_record("run-one")) + "\n")
    output = tmp_path / "entries"

    written = export_scorecard(tmp_path, output, arm="A0 v2")

    assert written == (output / "run-one.json",)
    raw = json.loads(written[0].read_text())
    entry = cast("dict[str, object]", raw)
    assert entry["schema_version"] == 4
    assert entry["id"] == "run-one"
    assert entry["date"] == "2026-12-27"
    assert entry["arm"] == "A0 v2"
    assert entry["case"] == "agentclinic-01-home-page"
    assert entry["effective_configuration_sha256"] is None
    assert entry["command_sha256"] is None
    assert entry["inputs_sha256"] is None
    assert entry["runtime_remediations"] is None
    assert entry["runtime_context_files"] is None
    assert entry["runtime_skills"] is None
    assert entry["runtime_model_profile"] is None
    assert entry["runtime_completion_followups"] is None
    assert entry["runtime_acceptance_verification"] is None
    assert entry["verification_redirects"] is None
    assert entry["goal_accepts"] is None
    assert entry["goal_rejections"] is None
    assert entry["goal_exhaustions"] is None
    assert entry["host_profile_sha256"] is None
    assert entry["agent_name"] == "satyrn-agent"
    assert entry["agent_version"] == "0.1.0"
    assert entry["valid"] is True
    assert entry["passed"] is False
    assert entry["checks_passed"] == 1
    assert entry["checks_total"] == 2
    assert entry["failed_checks"] == [
        "grader_tests/test_phase1_home.py::test_home_renders_the_shared_layout"
    ]
    assert entry["turns"] == 12
    assert entry["tool_errors"] == 2
    assert entry["wall_seconds"] == 67.4
    assert entry["tokens_total"] == 340
    assert entry["compactions"] == 1
    assert entry["followups"] is None
    assert entry["empty_turns"] is None
    assert entry["refused_finishes"] is None
    assert entry["question_turns"] is None
    assert entry["out_of_layout"] == [
        ".pydantic-ai-harness/tool-output/tool",
        "conftest.py",
    ]
    assert entry["out_of_layout_model"] == ["conftest.py"]
    assert entry["hardware_qualified"] is True
    assert entry["trace"] == "measured"
    assert entry["timeout_replacements"] is None
    assert entry["capability_registrations"] is None
    assert entry["capability_ids"] is None
    assert entry["error_stage"] == "agent"
    assert "artifacts" not in entry
    assert "hidden message" not in json.dumps(entry)


def test_export_keeps_missing_metrics_as_null_and_cli_exits_zero(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    run_dir = tmp_path / "runs" / "run-two"
    run_dir.mkdir(parents=True)
    record = _record("run-two")
    record["metrics"] = {}
    record["timing"] = {}
    record["status"] = "passed"
    record["sandbox"] = {
        "hardware": {"qualified": True},
        "host_profile_sha256": "c" * 64,
    }
    (run_dir / "result.json").write_text(json.dumps(record) + "\n")
    output = tmp_path / "entries"

    assert (
        main(
            [
                "export",
                "--run-root",
                str(tmp_path),
                "--output-dir",
                str(output),
                "--arm",
                "A1 v2",
            ]
        )
        == 0
    )
    entry = cast("dict[str, object]", json.loads((output / "run-two.json").read_text()))
    assert entry["turns"] is None
    assert entry["tokens_total"] is None
    assert entry["wall_seconds"] is None
    assert entry["passed"] is True
    assert entry["arm"] == "A1 v2"
    assert entry["host_profile_sha256"] == "c" * 64
    assert json.loads(capsys.readouterr().out)["entries"] == 1


def test_render_scorecard_shows_summary_and_full_records(tmp_path: Path) -> None:
    run_dir = tmp_path / "runs" / "run-one"
    run_dir.mkdir(parents=True)
    record = _record("run-one")
    record["status"] = "passed"
    (run_dir / "result.json").write_text(json.dumps(record) + "\n")
    entries_dir = tmp_path / "entries"
    export_scorecard(tmp_path, entries_dir, arm="A0 v2")

    page = render_scorecard(load_entries(entries_dir))

    assert "# Scorecard" in page
    assert "| A0 v2 | `agentclinic-01-home-page` |" in page
    assert "`aaaaaaaaaaaa`" in page
    assert "| `n/a` | 1/1 | 1 | 0 | 1/2 (50.0%) | 1/2 (50.0%) |" in page
    assert "| `run-one` | A0 v2 |" in page
    assert "`11`" not in page
    assert "test_home_renders_the_shared_layout" in page
    assert "67.4s" in page
    assert "340" in page


def test_render_keeps_arms_and_case_hashes_separate_and_labels_denominators(
    tmp_path: Path,
) -> None:
    entries = []
    for name, arm, case_hash, status, mechanical in (
        ("a0-valid", "A0 v2", "a" * 64, "passed", "valid"),
        ("a1-invalid", "A1 v2", "b" * 64, "agent_failed", "invalid"),
    ):
        record = _record(name)
        record["status"] = status
        record["mechanical_status"] = mechanical
        record["case_sha256"] = case_hash
        record["sandbox"] = {
            "hardware": {"qualified": True},
            "host_profile_sha256": ("c" if arm == "A0 v2" else "d") * 64,
        }
        if mechanical == "invalid":
            record["checks"] = {
                "grader_tests/test_phase1_home.py::test_home_has_html5_doctype": {
                    "status": "passed",
                    "exit_code": 0,
                }
            }
        run_dir = tmp_path / "runs" / name
        run_dir.mkdir(parents=True)
        (run_dir / "result.json").write_text(json.dumps(record) + "\n")
        entries.append(entry_from_record(record, name, arm=arm))

    page = render_scorecard(entries)

    assert (
        page.count("| A0 v2 |") == 2
    )  # header row plus one summary row, plus full record
    assert "| A1 v2 |" in page
    assert "1/1 (100.0%)" in page
    assert "| 1/1 |" in page
    assert "n/a" in page


def test_export_reads_configuration_and_intervention_fields(tmp_path: Path) -> None:
    record = _record("run-config")
    record["configuration"] = {
        "arm": "A1 v2",
        "command_sha256": "d" * 64,
        "inputs_sha256": "e" * 64,
        "runtime": {
            "remediations": "minimum",
            "context_files": False,
            "skills": False,
            "skill_paths": [],
            "extension_paths": [],
            "model_profile": {
                "context_window": 20480,
                "max_output_tokens": 4096,
                "seed": 1,
                "temperature": 0.7,
                "top_p": 0.8,
                "top_k": 20,
                "min_p": 0.0,
                "presence_penalty": 1.5,
                "thinking": "off",
            },
            "completion_followups": {
                "empty_reply_continues": 3,
                "refused_finish_continues": 1,
                "question_skips": 1,
                "continue_prompt": "Continue.",
                "skip_questions_prompt": "Skip the questions.",
            },
            "acceptance_verification": {
                "require_verification": True,
                "acceptance_goal": True,
                "verification_max_attempts": 2,
                "goal_output_retries": 2,
                "acceptance_file": "acceptance/test_phase2_acceptance.py",
                "acceptance_sha256": "a" * 64,
                "acceptance_command_sha256": "b" * 64,
                "acceptance_timeout_seconds": 60,
            },
        },
        "effective_sha256": "f" * 64,
    }
    metrics = cast("dict[str, object]", record["metrics"])
    metrics["timeout_replacements"] = 1
    metrics["followups"] = 2
    metrics["empty_turns"] = 1
    metrics["refused_finishes"] = 1
    metrics["question_turns"] = 1
    metrics["capability_registrations"] = 2
    metrics["capability_ids"] = [
        "minimum_remediations",
        "minimum_remediations_guard",
    ]
    metrics["verification_redirects"] = 1
    metrics["completion_unverified"] = 1
    metrics["acceptance_checks"] = 2
    metrics["acceptance_check_failures"] = 1
    metrics["acceptance_check_timeouts"] = 0
    metrics["goal_accepts"] = 1
    metrics["goal_rejections"] = 1
    metrics["goal_exhaustions"] = 1
    run_dir = tmp_path / "runs" / "run-config"
    run_dir.mkdir(parents=True)
    (run_dir / "result.json").write_text(json.dumps(record) + "\n")
    output = tmp_path / "entries"

    written = export_scorecard(tmp_path, output, arm="fallback label")
    entry = cast("dict[str, object]", json.loads(written[0].read_text()))

    assert entry["arm"] == "A1 v2"
    assert entry["effective_configuration_sha256"] == "f" * 64
    assert entry["command_sha256"] == "d" * 64
    assert entry["inputs_sha256"] == "e" * 64
    assert entry["runtime_remediations"] == "minimum"
    assert entry["runtime_context_files"] is False
    assert entry["runtime_skills"] is False
    assert entry["runtime_model_profile"] == {
        "context_window": 20480,
        "max_output_tokens": 4096,
        "seed": 1,
        "temperature": 0.7,
        "top_p": 0.8,
        "top_k": 20,
        "min_p": 0.0,
        "presence_penalty": 1.5,
        "thinking": "off",
    }
    assert entry["runtime_completion_followups"] == {
        "empty_reply_continues": 3,
        "refused_finish_continues": 1,
        "question_skips": 1,
        "continue_prompt": "Continue.",
        "skip_questions_prompt": "Skip the questions.",
    }
    assert entry["followups"] == 2
    assert entry["empty_turns"] == 1
    assert entry["refused_finishes"] == 1
    assert entry["question_turns"] == 1
    assert entry["timeout_replacements"] == 1
    assert entry["capability_registrations"] == 2
    assert entry["capability_ids"] == [
        "minimum_remediations",
        "minimum_remediations_guard",
    ]
    assert entry["runtime_acceptance_verification"] == {
        "require_verification": True,
        "acceptance_goal": True,
        "verification_max_attempts": 2,
        "goal_output_retries": 2,
        "acceptance_file": "acceptance/test_phase2_acceptance.py",
        "acceptance_sha256": "a" * 64,
        "acceptance_command_sha256": "b" * 64,
        "acceptance_timeout_seconds": 60,
    }
    assert entry["verification_redirects"] == 1
    assert entry["completion_unverified"] == 1
    assert entry["acceptance_checks"] == 2
    assert entry["acceptance_check_failures"] == 1
    assert entry["acceptance_check_timeouts"] == 0
    assert entry["goal_accepts"] == 1
    assert entry["goal_rejections"] == 1
    assert entry["goal_exhaustions"] == 1


def test_export_keeps_gate_events_null_for_an_old_record_without_them() -> None:
    record = _record("old-record")
    record["configuration"] = {
        "arm": "Old arm",
        "runtime": {
            "remediations": "none",
            "context_files": False,
            "skills": False,
        },
    }
    entry = entry_from_record(record, "old-record", arm="Old arm")
    assert entry["schema_version"] == 4
    assert entry["runtime_acceptance_verification"] is None
    assert entry["verification_redirects"] is None
    assert entry["acceptance_checks"] is None
    assert entry["goal_accepts"] is None
    assert entry["goal_rejections"] is None
    assert entry["goal_exhaustions"] is None


def test_render_groups_by_effective_configuration_and_shows_interventions(
    tmp_path: Path,
) -> None:
    entries = []
    for name, arm, effective in (
        ("plain", "A0 v2", None),
        ("arm", "A1 v2", "f" * 64),
    ):
        record = _record(name)
        metrics = cast("dict[str, object]", record["metrics"])
        metrics["timeout_replacements"] = 1 if arm == "A1 v2" else 0
        metrics["capability_registrations"] = 3 if arm == "A1 v2" else 0
        if effective is not None:
            record["configuration"] = {
                "arm": arm,
                "effective_sha256": effective,
            }
        run_dir = tmp_path / "runs" / name
        run_dir.mkdir(parents=True)
        (run_dir / "result.json").write_text(json.dumps(record) + "\n")
        entries.append(entry_from_record(record, name, arm=arm))

    page = render_scorecard(entries)

    assert "Effective config" in page
    assert "Timeout replacements" in page
    assert "Capabilities" in page
    assert "`ffffffffffff`" in page
    assert "| A0 v2 |" in page
    assert "| A1 v2 |" in page


def test_export_reads_report_json_with_the_same_sanitized_data(
    tmp_path: Path,
) -> None:
    design = tmp_path / "design"
    run_root = tmp_path / "runs"
    slot = make_slot(1, "arm-1", run_id="run-1", checks_total=13)
    write_plan(design, "1", make_plan("e05", [slot]))
    write_trial(
        run_root,
        "run-1",
        identity=cast("dict[str, object]", slot["expected"]),
        arm="arm-1",
        checks_total=13,
        checks_passed=11,
        status="failed",
        tokens_total=1500,
    )
    report_path = tmp_path / "report.json"
    report_path.write_text(
        json.dumps(build_report(design, run_root, command="report")) + "\n",
        encoding="utf-8",
    )
    output = tmp_path / "entries"

    assert (
        main(
            [
                "export",
                "--report-json",
                str(report_path),
                "--output-dir",
                str(output),
            ]
        )
        == 0
    )
    entry = cast("dict[str, object]", json.loads((output / "run-1.json").read_text()))
    assert entry["valid"] is True
    assert entry["checks_passed"] == 11
    assert entry["tokens_total"] == 1500
    assert (
        entries_from_report(
            cast("dict[str, object]", json.loads(report_path.read_text()))
        )[0]
        == entry
    )
