"""Prove public record validation and shared summary rules."""

from __future__ import annotations

from pathlib import Path
from typing import cast

from localpowers.public_record import (
    grading_contract_sha256,
    summarize_record,
    validate_record,
)
from reporting_fixtures import (
    check_ids,
    contract_digest,
    write_trial,
)


def test_valid_public_record_passes_and_derives_shared_fields(
    tmp_path: Path,
) -> None:
    path, record = write_trial(
        tmp_path,
        "run-1",
        checks_total=13,
        checks_passed=11,
        status="failed",
        tokens_total=1200,
        turns=12,
        followups=0,
    )
    raw = dict(record)
    assert validate_record(raw) == []
    summary = summarize_record(raw)
    assert summary["valid"] is True
    assert summary["mechanical_status"] == "valid"
    assert summary["outcome"] == "failed"
    assert summary["checks_passed"] == 11
    assert summary["checks_total"] == 13
    measurements = cast("dict[str, object]", summary["measurements"])
    assert measurements["tokens_total"] == 1200
    assert measurements["followups"] == 0
    assert summary["grading_contract_sha256"] == contract_digest(check_ids(13))
    assert path.is_file()


def test_record_validation_rejects_contradictory_pass_and_wrong_check_status(
    tmp_path: Path,
) -> None:
    _, record = write_trial(tmp_path, "run-2", checks_total=13, checks_passed=12)
    bad = dict(record)
    bad["status"] = "passed"
    errors = validate_record(bad)
    assert any("passed" in error for error in errors)
    bad = dict(record)
    bad["check_status"] = "passed"
    errors = validate_record(bad)
    assert any("check_status" in error for error in errors)


def test_record_validation_treats_missing_metric_as_missing_not_zero(
    tmp_path: Path,
) -> None:
    _, record = write_trial(tmp_path, "run-3", followups=None)
    metrics = dict(record["metrics"]) if isinstance(record["metrics"], dict) else {}
    metrics.pop("followups", None)
    raw = dict(record)
    raw["metrics"] = metrics
    assert validate_record(raw) == []
    summary = summarize_record(raw)
    measurements = cast("dict[str, object]", summary["measurements"])
    telemetry = cast("dict[str, object]", summary["measurement_telemetry"])
    assert measurements["followups"] is None
    assert telemetry["followups"] == "missing"


def test_grading_contract_digest_uses_sorted_check_ids() -> None:
    ids = check_ids(3)
    assert grading_contract_sha256({"checks": {name: {} for name in ids}}) == (
        grading_contract_sha256({"checks": {name: {} for name in reversed(ids)}})
    )
