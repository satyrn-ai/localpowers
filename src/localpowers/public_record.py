"""Validate and summarize Satyrn Evals public records without third-party code."""

from __future__ import annotations

import hashlib
import json
import math
from typing import TYPE_CHECKING, cast

if TYPE_CHECKING:
    from pathlib import Path

SHA256_HEX_LENGTH: int = 64
"""The length of one SHA-256 digest in hexadecimal digits."""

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

STATUSES: frozenset[str] = frozenset(
    {
        "sandbox_failed",
        "passed",
        "failed",
        "stopped",
        "agent_failed",
        "grader_failed",
        "environment_failed",
        "engine_failed",
    }
)

SAMPLING_FIELDS: tuple[str, ...] = (
    "context_window",
    "max_output_tokens",
    "seed",
    "temperature",
    "top_p",
    "top_k",
    "min_p",
    "presence_penalty",
    "thinking",
)
"""The effective model settings that the runtime reports."""


def object_value(value: object) -> dict[str, object] | None:
    """Return a JSON object as a dictionary, or None."""
    if isinstance(value, dict):
        return cast("dict[str, object]", value)
    return None


def text_value(value: object) -> str | None:
    """Return a string value, or None."""
    return value if isinstance(value, str) else None


def int_value(value: object) -> int | None:
    """Return a non-negative integer value, and never a boolean."""
    if isinstance(value, bool) or not isinstance(value, int) or value < 0:
        return None
    return value


def num_value(value: object) -> float | None:
    """Return a finite non-negative number value, and never a boolean."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return None
    if not math.isfinite(value) or value < 0:
        return None
    return float(value)


def is_sha256(value: object, *, allow_empty: bool = False) -> bool:
    """Return whether a value has the Satyrn Evals digest form."""
    text = text_value(value)
    if text is None:
        return False
    if allow_empty and text == "":
        return True
    return len(text) == SHA256_HEX_LENGTH and all(
        character in "0123456789abcdef" for character in text
    )


def grading_contract_sha256(checks_or_record: object) -> str | None:
    """Return the digest over the sorted check ids of a check map or record."""
    raw = object_value(checks_or_record)
    if raw is None:
        return None
    checks = raw.get("checks") if "checks" in raw else raw
    mapping = object_value(checks)
    if mapping is None:
        return None
    if not all(isinstance(key, str) for key in mapping):
        return None
    payload = json.dumps(sorted(mapping), separators=(",", ":")).encode()
    return hashlib.sha256(payload).hexdigest()


def grading_contract_digest(ids: object) -> str | None:
    """Return the contract digest for a declared check id list."""
    if not isinstance(ids, list) or not all(isinstance(item, str) for item in ids):
        return None
    payload = json.dumps(sorted(cast("list[str]", ids)), separators=(",", ":")).encode()
    return hashlib.sha256(payload).hexdigest()


def expected_contract_digest(contract: object) -> str | None:
    """Return the digest of a declared grading contract value."""
    text = text_value(contract)
    if text is not None:
        return text if is_sha256(text) else None
    mapping = object_value(contract)
    if mapping is None:
        return None
    digest = text_value(mapping.get("sha256"))
    if digest is not None:
        return digest if is_sha256(digest) else None
    return grading_contract_digest(mapping.get("check_ids"))


def contract_matches(contract: object, record: object) -> bool:
    """Return whether a declared contract matches a public record."""
    expected = expected_contract_digest(contract)
    observed = grading_contract_sha256(record)
    return expected is not None and observed is not None and expected == observed


def _validate_agent(raw: dict[str, object], errors: list[str]) -> None:
    agent = object_value(raw.get("agent"))
    if agent is None:
        errors.append("agent must be an object")
        return
    for key in ("name", "version", "model", "reasoning"):
        if not isinstance(agent.get(key), str):
            errors.append(f"agent.{key} must be a string")


def _validate_checks_block(  # noqa: PLR0912 - one check map validation table
    raw: dict[str, object], errors: list[str]
) -> tuple[dict[str, object] | None, str | None]:
    checks = object_value(raw.get("checks"))
    if checks is None:
        errors.append("checks must be an object")
        return None, None
    statuses: list[str] = []
    for check_id, value in checks.items():
        if not check_id:
            errors.append("each check id must be a non-empty string")
            continue
        check = object_value(value)
        if check is None:
            errors.append(f"check {check_id} must be an object")
            continue
        check_status = text_value(check.get("status"))
        if check_status not in {"passed", "failed"}:
            errors.append(f"check {check_id} status must be passed or failed")
        else:
            statuses.append(check_status)
        exit_code = check.get("exit_code")
        if exit_code is not None and (
            isinstance(exit_code, bool) or not isinstance(exit_code, int)
        ):
            errors.append(f"check {check_id} exit_code must be an integer or null")
    check_status = text_value(raw.get("check_status"))
    if check_status not in {"passed", "failed", "incomplete"}:
        errors.append("check_status must be passed, failed, or incomplete")
        return checks, None
    if not checks:
        if check_status != "incomplete":
            errors.append("check_status must be incomplete without checks")
    elif len(statuses) != len(checks):
        errors.append("check_status cannot agree with invalid checks")
    elif all(status == "passed" for status in statuses):
        if check_status != "passed":
            errors.append("check_status must be passed when every check passed")
    elif check_status != "failed":
        errors.append("check_status must be failed when a check failed")
    return checks, check_status


def _validate_tokens(value: object, errors: list[str]) -> None:
    if value == "missing":
        return
    tokens = object_value(value)
    if tokens is None:
        errors.append("metrics.tokens must be an object or missing")
        return
    for key in ("input", "output", "total"):
        if int_value(tokens.get(key)) is None:
            errors.append(f"metrics.tokens.{key} must be a non-negative integer")


def _validate_metrics(raw: dict[str, object], errors: list[str]) -> None:
    metrics = object_value(raw.get("metrics"))
    if metrics is None:
        errors.append("metrics must be an object")
        return
    for key in ("turns", "tool_calls", "failed_tool_calls", "followups"):
        if key not in metrics:
            if key == "followups":
                continue
            errors.append(f"metrics.{key} is required")
            continue
        value = metrics.get(key)
        if value != "missing" and int_value(value) is None:
            errors.append(f"metrics.{key} must be a non-negative integer or missing")
    _validate_tokens(metrics.get("tokens"), errors)
    compactions = object_value(metrics.get("compactions"))
    if compactions is None:
        errors.append("metrics.compactions must be an object")
    else:
        count = compactions.get("count")
        if count != "missing" and int_value(count) is None:
            errors.append("metrics.compactions.count must be an integer or missing")
    if "trace" in metrics and text_value(metrics.get("trace")) not in {
        "measured",
        "missing",
        "corrupt",
    }:
        errors.append("metrics.trace must be measured, missing, or corrupt")


def _validate_sampling(value: object, field: str, errors: list[str]) -> None:
    model = object_value(value)
    if model is None:
        errors.append(f"{field} must be an object")
        return
    for key in ("context_window", "max_output_tokens", "seed", "top_k"):
        if int_value(model.get(key)) is None:
            errors.append(f"{field}.{key} must be a non-negative integer")
    if int_value(model.get("context_window")) == 0:
        errors.append(f"{field}.context_window must be positive")
    if int_value(model.get("max_output_tokens")) == 0:
        errors.append(f"{field}.max_output_tokens must be positive")
    for key in ("temperature", "top_p", "min_p"):
        if num_value(model.get(key)) is None:
            errors.append(f"{field}.{key} must be a finite non-negative number")
    penalty = model.get("presence_penalty")
    if (
        isinstance(penalty, bool)
        or not isinstance(penalty, (int, float))
        or not math.isfinite(penalty)
    ):
        errors.append(f"{field}.presence_penalty must be a finite number")
    if not isinstance(model.get("thinking"), str):
        errors.append(f"{field}.thinking must be a string")


def _validate_sandbox(raw: dict[str, object], errors: list[str]) -> None:
    sandbox = object_value(raw.get("sandbox"))
    if sandbox is None:
        errors.append("sandbox must be an object")
        return
    for key in ("provider", "package_revision", "inference_package_revision"):
        if not isinstance(sandbox.get(key), str):
            errors.append(f"sandbox.{key} must be a string")
    for key in ("platform", "architecture"):
        if not isinstance(sandbox.get(key), str):
            errors.append(f"sandbox.{key} must be a string")
    if not is_sha256(sandbox.get("host_profile_sha256")):
        errors.append("sandbox.host_profile_sha256 must be a SHA-256 digest")
    if not is_sha256(sandbox.get("model_profile_sha256")):
        errors.append("sandbox.model_profile_sha256 must be a SHA-256 digest")
    for key in ("agent_profile_sha256", "verifier_profile_sha256"):
        if not is_sha256(sandbox.get(key), allow_empty=True):
            errors.append(f"sandbox.{key} must be a digest or empty")
    if "inference_profile_sha256" in sandbox and not is_sha256(
        sandbox.get("inference_profile_sha256"), allow_empty=True
    ):
        errors.append("sandbox.inference_profile_sha256 must be a digest or empty")
    for key in ("hardware", "preflight", "cleanup"):
        if object_value(sandbox.get(key)) is None:
            errors.append(f"sandbox.{key} must be an object")


def _validate_configuration(raw: dict[str, object], errors: list[str]) -> None:
    configuration = object_value(raw.get("configuration"))
    if configuration is None:
        errors.append("configuration must be an object")
        return
    arm = configuration.get("arm")
    if arm is not None and (not isinstance(arm, str) or not arm):
        errors.append("configuration.arm must be a non-empty string or null")
    for key in ("command_sha256", "inputs_sha256", "effective_sha256"):
        value = configuration.get(key)
        if value is not None and not is_sha256(value):
            errors.append(f"configuration.{key} must be a SHA-256 digest or null")
    runtime = configuration.get("runtime")
    if runtime is None:
        return
    runtime_object = object_value(runtime)
    if runtime_object is None:
        errors.append("configuration.runtime must be an object")
        return
    if (
        "model_profile" in runtime_object
        and runtime_object.get("model_profile") is not None
    ):
        _validate_sampling(
            runtime_object.get("model_profile"),
            "configuration.runtime.model_profile",
            errors,
        )
    tools = runtime_object.get("tool_allowlist")
    if tools is not None and (
        not isinstance(tools, list) or not all(isinstance(item, str) for item in tools)
    ):
        errors.append("configuration.runtime.tool_allowlist must be a list or null")
    completion = runtime_object.get("completion_followups")
    if completion is not None and object_value(completion) is None:
        errors.append("configuration.runtime.completion_followups must be an object")


def validate_record(raw: object) -> list[str]:  # noqa: C901, PLR0912 - one schema validation table
    """Return validation errors for one Satyrn Evals public record."""
    record = object_value(raw)
    if record is None:
        return ["public record must be an object"]
    errors: list[str] = []
    if record.get("schema_version") not in {4, 5}:
        errors.append("schema_version must be 4 or 5")
    for key in ("case", "engine", "run_id"):
        if not isinstance(record.get(key), str) or not record.get(key):
            errors.append(f"{key} must be a non-empty string")
    for key in ("case_sha256", "model_sha256"):
        if not is_sha256(record.get(key)):
            errors.append(f"{key} must be a SHA-256 digest")
    if record.get("status") not in STATUSES:
        errors.append("status is not a known trial status")
    mechanical = record.get("mechanical_status")
    if mechanical not in {"valid", "invalid"}:
        errors.append("mechanical_status must be valid or invalid")
    check_status_raw = record.get("check_status")
    if check_status_raw not in {"passed", "failed", "incomplete"}:
        errors.append("check_status must be passed, failed, or incomplete")
    if not isinstance(record.get("model"), str) or not record.get("model"):
        errors.append("model must be a non-empty string")
    _validate_agent(record, errors)
    checks, check_status = _validate_checks_block(record, errors)
    del check_status
    if (
        mechanical == "valid"
        and record.get("status") == "passed"
        and checks is not None
    ):
        statuses: list[str | None] = []
        for value in checks.values():
            check = object_value(value)
            statuses.append(None if check is None else text_value(check.get("status")))
        if not statuses or any(status != "passed" for status in statuses):
            errors.append("a valid passed record needs a complete passed check set")
    _validate_metrics(record, errors)
    _validate_sandbox(record, errors)
    _validate_configuration(record, errors)
    layout = object_value(record.get("layout"))
    if layout is None:
        errors.append("layout must be an object")
    timing = object_value(record.get("timing"))
    if timing is None:
        errors.append("timing must be an object")
    else:
        if num_value(timing.get("duration_seconds")) is None:
            errors.append(
                "timing.duration_seconds must be a finite non-negative number"
            )
        if not isinstance(timing.get("started_at"), str):
            errors.append("timing.started_at must be a string")
    if object_value(record.get("artifacts")) is None:
        errors.append("artifacts must be an object")
    return errors


def _measured_value(value: object, state: list[str], name: str) -> float | None:
    if value is None or value == "missing":
        state.append("missing")
        return None
    number = int_value(value)
    if number is not None:
        state.append("measured")
        return float(number)
    state.append("invalid")
    return None


def _measurements(
    raw: dict[str, object],
) -> tuple[dict[str, float | None], dict[str, str], list[str]]:
    metrics = object_value(raw.get("metrics")) or {}
    timing = object_value(raw.get("timing")) or {}
    tokens = object_value(metrics.get("tokens")) or {}
    compactions = object_value(metrics.get("compactions")) or {}
    states: dict[str, str] = {}
    measurements: dict[str, float | None] = {}
    invalid: list[str] = []

    def set_measure(name: str, value: object, *, known_missing: bool = False) -> None:
        status: list[str] = []
        if known_missing:
            status.append("missing")
            number = None
        else:
            number = _measured_value(value, status, name)
        states[name] = status[-1] if status else "missing"
        if states[name] == "invalid":
            invalid.append(name)
        measurements[name] = number

    set_measure("tokens_input", tokens.get("input"))
    set_measure("tokens_output", tokens.get("output"))
    set_measure("tokens_total", tokens.get("total"))
    set_measure("turns", metrics.get("turns"))
    set_measure("tool_calls", metrics.get("tool_calls"))
    set_measure("failed_tool_calls", metrics.get("failed_tool_calls"))
    set_measure(
        "followups",
        metrics.get("followups"),
        known_missing="followups" not in metrics,
    )
    set_measure("compactions", compactions.get("count"))
    duration = num_value(timing.get("duration_seconds"))
    if duration is None:
        states["duration_seconds"] = "missing"
        if "duration_seconds" in timing:
            states["duration_seconds"] = "invalid"
            invalid.append("duration_seconds")
    else:
        states["duration_seconds"] = "measured"
    measurements["duration_seconds"] = duration
    ordered = {name: measurements[name] for name, _ in MEASURES}
    return ordered, states, invalid


def summarize_record(raw: object) -> dict[str, object]:
    """Return the shared validity, checks and measurement view of a record."""
    record = object_value(raw) or {}
    metrics = object_value(record.get("metrics")) or {}
    timing = object_value(record.get("timing")) or {}
    sandbox = object_value(record.get("sandbox")) or {}
    configuration = object_value(record.get("configuration")) or {}
    checks = object_value(record.get("checks")) or {}
    passed_checks = 0
    failed_checks: list[str] = []
    for check_id, value in checks.items():
        check = object_value(value) or {}
        if check.get("status") == "passed":
            passed_checks += 1
        else:
            failed_checks.append(check_id)
    failed_checks.sort()
    measurements, telemetry, invalid = _measurements(record)
    mechanical = text_value(record.get("mechanical_status"))
    status = text_value(record.get("status"))
    grace = object_value(record.get("agent")) or {}
    return {
        "case": text_value(record.get("case")),
        "case_sha256": text_value(record.get("case_sha256")),
        "run_id": text_value(record.get("run_id")),
        "model": text_value(record.get("model")),
        "model_sha256": text_value(record.get("model_sha256")),
        "agent": grace,
        "status": status,
        "mechanical_status": mechanical,
        "check_status": text_value(record.get("check_status")),
        "valid": mechanical == "valid",
        "outcome": status,
        "checks_passed": passed_checks,
        "checks_total": len(checks),
        "failed_checks": failed_checks,
        "measurements": measurements,
        "measurement_telemetry": telemetry,
        "invalid_measurements": invalid,
        "grading_contract_sha256": grading_contract_sha256(record),
        "started_at": text_value(timing.get("started_at")) or "",
        "duration_seconds": measurements.get("duration_seconds"),
        "sandbox": sandbox,
        "configuration": configuration,
        "trace": text_value(metrics.get("trace")),
    }


def record_date(record: object) -> str:
    """Return the date part of a record start time."""
    summary = summarize_record(record)
    started = text_value(summary.get("started_at")) or ""
    return started[:10]


def _optional_float(value: object) -> float | None:
    return num_value(value)


def _optional_int(value: object) -> int | None:
    return int_value(value)


def _optional_bool(value: object) -> bool | None:
    return value if isinstance(value, bool) else None


def _optional_texts(value: object) -> list[str] | None:
    if not isinstance(value, list):
        return None
    return [item for item in value if isinstance(item, str)]


def scorecard_fields(
    record: dict[str, object], run_id: str, *, arm: str
) -> dict[str, object]:
    """Return one sanitized scorecard entry from a public record."""
    checks = object_value(record.get("checks")) or {}
    failed_checks = sorted(
        check_id
        for check_id, value in checks.items()
        if (object_value(value) or {}).get("status") == "failed"
    )
    passed_checks = sum(
        1
        for value in checks.values()
        if (object_value(value) or {}).get("status") == "passed"
    )
    metrics = object_value(record.get("metrics")) or {}
    tokens = object_value(metrics.get("tokens")) or {}
    compactions = object_value(metrics.get("compactions")) or {}
    timing = object_value(record.get("timing")) or {}
    layout = object_value(record.get("layout")) or {}
    sandbox = object_value(record.get("sandbox")) or {}
    hardware = object_value(sandbox.get("hardware")) or {}
    error = object_value(record.get("error"))
    configuration = object_value(record.get("configuration")) or {}
    runtime = object_value(configuration.get("runtime")) or {}
    runtime_model_profile = object_value(runtime.get("model_profile"))
    runtime_completion_followups = object_value(runtime.get("completion_followups"))
    runtime_acceptance_verification = object_value(
        runtime.get("acceptance_verification")
    )
    record_arm = text_value(configuration.get("arm"))
    effective_arm = record_arm if record_arm not in (None, "") else arm
    started_at = text_value(timing.get("started_at")) or ""
    out_of_layout = sorted(
        item
        for item in cast("list[object]", layout.get("out_of_layout") or [])
        if isinstance(item, str)
    )
    out_of_layout_model = [
        path for path in out_of_layout if not path.startswith(".pydantic-ai-harness/")
    ]
    metrics_map = metrics
    agent = object_value(record.get("agent")) or {}
    mechanical_status = text_value(record.get("mechanical_status")) or "unknown"
    status = text_value(record.get("status")) or "unknown"
    return {
        "schema_version": 4,
        "id": run_id,
        "date": started_at[:10],
        "arm": effective_arm,
        "case": text_value(record.get("case")) or "unknown",
        "case_sha256": text_value(record.get("case_sha256")),
        "effective_configuration_sha256": text_value(
            configuration.get("effective_sha256")
        ),
        "command_sha256": text_value(configuration.get("command_sha256")),
        "inputs_sha256": text_value(configuration.get("inputs_sha256")),
        "runtime_remediations": text_value(runtime.get("remediations")),
        "runtime_context_files": _optional_bool(runtime.get("context_files")),
        "runtime_skills": _optional_bool(runtime.get("skills")),
        "runtime_model_profile": runtime_model_profile,
        "runtime_completion_followups": runtime_completion_followups,
        "runtime_acceptance_verification": runtime_acceptance_verification,
        "host_profile_sha256": text_value(sandbox.get("host_profile_sha256")),
        "agent_name": text_value(agent.get("name")),
        "agent_version": text_value(agent.get("version")),
        "agent_model": text_value(agent.get("model")),
        "agent_reasoning": text_value(agent.get("reasoning")),
        "model": text_value(record.get("model")),
        "model_sha256": text_value(record.get("model_sha256")),
        "status": status,
        "mechanical_status": mechanical_status,
        "valid": mechanical_status == "valid",
        "passed": mechanical_status == "valid" and status == "passed",
        "checks_passed": passed_checks,
        "checks_total": len(checks),
        "failed_checks": failed_checks,
        "turns": _optional_int(metrics_map.get("turns")),
        "tool_calls": _optional_int(metrics_map.get("tool_calls")),
        "tool_errors": _optional_int(metrics_map.get("failed_tool_calls")),
        "guard_blocks": _optional_int(metrics_map.get("guard_blocks")),
        "guard_replacements": _optional_int(metrics_map.get("guard_replacements")),
        "timeout_replacements": _optional_int(metrics_map.get("timeout_replacements")),
        "capability_registrations": _optional_int(
            metrics_map.get("capability_registrations")
        ),
        "capability_ids": _optional_texts(metrics_map.get("capability_ids")),
        "wall_seconds": _optional_float(timing.get("duration_seconds")),
        "tokens_input": _optional_int(tokens.get("input")),
        "tokens_output": _optional_int(tokens.get("output")),
        "tokens_total": _optional_int(tokens.get("total")),
        "compactions": _optional_int(compactions.get("count")),
        "followups": _optional_int(metrics_map.get("followups")),
        "empty_turns": _optional_int(metrics_map.get("empty_turns")),
        "refused_finishes": _optional_int(metrics_map.get("refused_finishes")),
        "question_turns": _optional_int(metrics_map.get("question_turns")),
        "verification_redirects": _optional_int(
            metrics_map.get("verification_redirects")
        ),
        "completion_unverified": _optional_int(
            metrics_map.get("completion_unverified")
        ),
        "acceptance_checks": _optional_int(metrics_map.get("acceptance_checks")),
        "acceptance_check_failures": _optional_int(
            metrics_map.get("acceptance_check_failures")
        ),
        "acceptance_check_timeouts": _optional_int(
            metrics_map.get("acceptance_check_timeouts")
        ),
        "goal_accepts": _optional_int(metrics_map.get("goal_accepts")),
        "goal_rejections": _optional_int(metrics_map.get("goal_rejections")),
        "goal_exhaustions": _optional_int(metrics_map.get("goal_exhaustions")),
        "out_of_layout": out_of_layout,
        "out_of_layout_model": out_of_layout_model,
        "hardware_qualified": hardware.get("qualified")
        if isinstance(hardware.get("qualified"), bool)
        else None,
        "trace": text_value(metrics_map.get("trace")),
        "agent_exit_code": _optional_int(record.get("agent_exit_code")),
        "error_stage": text_value(error.get("stage")) if error is not None else None,
    }


def read_record_file(path: Path) -> object:
    """Read one public record JSON file."""
    return json.loads(path.read_text(encoding="utf-8"))
