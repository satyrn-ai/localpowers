"""Shared identity, design digest and observed-evidence checks."""

from __future__ import annotations

import hashlib
import json
import math
import re
from typing import TYPE_CHECKING, cast

if TYPE_CHECKING:
    from pathlib import Path

from localpowers.public_record import (
    SAMPLING_FIELDS,
    int_value,
    is_sha256,
    num_value,
    object_value,
    text_value,
)

_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")

REQUIRED_DESIGN_FIELDS: tuple[str, ...] = (
    "case",
    "case_sha256",
    "instruction_sha256",
    "arm",
    "command_sha256",
    "inputs_sha256",
    "model",
    "agent",
    "weights_sha256",
    "host_profile_sha256",
    "model_profile_sha256",
    "native_library_sha256",
    "installed_sources_sha256",
    "effective_tools",
    "sampling",
)

HASH_FIELDS: frozenset[str] = frozenset(
    {
        "case_sha256",
        "instruction_sha256",
        "command_sha256",
        "inputs_sha256",
        "weights_sha256",
        "host_profile_sha256",
        "model_profile_sha256",
        "native_library_sha256",
        "installed_sources_sha256",
    }
)


def canonical_bytes(value: object) -> bytes:
    """Return the canonical JSON bytes used for identity digests."""
    return json.dumps(value, sort_keys=True, separators=(",", ":")).encode()


def design_digest(plan: dict[str, object]) -> str:
    """Return the canonical digest of one approved block schedule."""
    normalized: dict[str, object] = {
        key: value
        for key, value in plan.items()
        if key not in {"working_directory", "proof_exception"}
    }
    slots = normalized.get("slots")
    if isinstance(slots, list):
        raw_slots = cast("list[object]", slots)
        objects = [
            value for item in raw_slots if (value := object_value(item)) is not None
        ]
        if len(objects) == len(raw_slots):
            normalized["slots"] = sorted(objects, key=_slot_sort_key)
    return hashlib.sha256(canonical_bytes(normalized)).hexdigest()


def _slot_sort_key(item: dict[str, object]) -> int:
    slot = item.get("slot")
    if isinstance(slot, int) and not isinstance(slot, bool):
        return slot
    return 1 << 30


def proof_exception_errors(value: object) -> list[str]:
    """Return errors for a dated proof exception object."""
    exception = object_value(value)
    if exception is None:
        return ["proof_exception must be an object"]
    errors: list[str] = []
    date = text_value(exception.get("date"))
    if date is None or _DATE_RE.fullmatch(date) is None:
        errors.append("proof_exception.date must use YYYY-MM-DD")
    reason = text_value(exception.get("reason"))
    if reason is None or not reason.strip():
        errors.append("proof_exception.reason must be non-empty")
    return errors


def normalize_expected(expected: dict[str, object]) -> dict[str, object]:
    """Return expected identities with field aliases normalized."""
    normalized: dict[str, object] = dict(expected)
    if "weights_sha256" not in normalized and "model_sha256" in normalized:
        normalized["weights_sha256"] = normalized["model_sha256"]
    sampling = object_value(normalized.get("sampling"))
    if sampling is not None:
        sampling = dict(sampling)
        if "seed" not in sampling and isinstance(normalized.get("seed"), int):
            sampling["seed"] = normalized["seed"]
        normalized["sampling"] = sampling
    if "effective_tools" not in normalized and "tool_allowlist" in normalized:
        normalized["effective_tools"] = normalized["tool_allowlist"]
    return normalized


def _sampling_errors(  # noqa: PLR0912 - one field validation table
    sampling: object,
) -> list[str]:
    values = object_value(sampling)
    if values is None:
        return ["sampling must be an object"]
    errors: list[str] = []
    for key in SAMPLING_FIELDS:
        if key not in values:
            errors.append(f"sampling lacks required field: {key}")
    for key in ("context_window", "max_output_tokens", "seed", "top_k"):
        if key in values and int_value(values.get(key)) is None:
            errors.append(f"sampling.{key} must be a non-negative integer")
    for key in ("context_window", "max_output_tokens"):
        value = int_value(values.get(key))
        if value is not None and value == 0:
            errors.append(f"sampling.{key} must be positive")
    for key in ("temperature", "top_p", "min_p"):
        if key in values:
            number = num_value(values.get(key))
            if number is None or not math.isfinite(number):
                errors.append(f"sampling.{key} must be a finite non-negative number")
    if "presence_penalty" in values:
        raw = values.get("presence_penalty")
        if (
            isinstance(raw, bool)
            or not isinstance(raw, (int, float))
            or not math.isfinite(raw)
        ):
            errors.append("sampling.presence_penalty must be a finite number")
    if "thinking" in values and not isinstance(values.get("thinking"), str):
        errors.append("sampling.thinking must be a string")
    return errors


def required_expected_errors(expected: dict[str, object]) -> list[str]:
    """Return missing or invalid expected identity fields."""
    values = normalize_expected(expected)
    errors: list[str] = []
    for field in REQUIRED_DESIGN_FIELDS:
        if field not in values:
            errors.append(f"missing required identity field: {field}")
    for field in HASH_FIELDS:
        if field in values and not is_sha256(values.get(field)):
            errors.append(f"identity field {field} must be a SHA-256 digest")
    for field in ("case", "arm", "model"):
        if field in values and (
            not isinstance(values.get(field), str) or not values.get(field)
        ):
            errors.append(f"identity field {field} must be a non-empty string")
    agent = object_value(values.get("agent"))
    if "agent" in values and agent is None:
        errors.append("identity field agent must be an object")
    elif agent is not None:
        for key in ("name", "version", "model", "reasoning"):
            if not isinstance(agent.get(key), str):
                errors.append(f"identity field agent.{key} must be a string")
    tools = values.get("effective_tools")
    if (
        "effective_tools" in values
        and tools is not None
        and (
            not isinstance(tools, list)
            or not all(isinstance(item, str) for item in tools)
        )
    ):
        errors.append(
            "identity field effective_tools must be a list of strings or null"
        )
    if "sampling" in values:
        errors.extend(_sampling_errors(values.get("sampling")))
    return errors


def preflight_identity_errors(identity: object) -> list[str]:
    """Return the preflight identity faults for one slot."""
    raw = object_value(identity)
    if raw is None:
        return ["preflight identity must be a JSON object"]
    errors = required_expected_errors(raw)
    if "effective_sha256" in raw and not is_sha256(raw.get("effective_sha256")):
        errors.append("identity field effective_sha256 must be a SHA-256 digest")
    return errors


def _hash_file(path: Path) -> str | None:
    if not path.is_file():
        return None
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _sidecar(trial_dir: Path | None) -> tuple[dict[str, object], list[str]]:
    if trial_dir is None:
        return {}, []
    path = trial_dir / "identity-evidence.json"
    if not path.is_file():
        return {}, []
    try:
        parsed = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        return {}, [f"cannot read identity-evidence.json: {type(error).__name__}"]
    values = object_value(parsed)
    if values is None:
        return {}, ["identity-evidence.json must be an object"]
    return values, []


def _observed_sampling(
    runtime: dict[str, object], sidecar: dict[str, object]
) -> dict[str, object] | None:
    runtime_model = object_value(runtime.get("model_profile"))
    if runtime_model is not None:
        return dict(runtime_model)
    sidecar_model = object_value(sidecar.get("sampling"))
    if sidecar_model is not None:
        return dict(sidecar_model)
    return None


def observe_record(
    record: object, trial_dir: Path | None
) -> tuple[dict[str, object], list[str]]:
    """Return observed identities and trial artifact faults."""
    raw = object_value(record) or {}
    sandbox = object_value(raw.get("sandbox")) or {}
    configuration = object_value(raw.get("configuration")) or {}
    runtime = object_value(configuration.get("runtime")) or {}
    sidecar, faults = _sidecar(trial_dir)
    instruction_sha = None
    model_profile_sha = text_value(sandbox.get("model_profile_sha256"))
    if trial_dir is not None:
        instruction_sha = _hash_file(trial_dir / "instruction.md")
        if instruction_sha is None:
            faults.append("instruction artifact missing")
        profile_path = trial_dir / "model-profile.json"
        profile_sha = _hash_file(profile_path)
        if profile_sha is None:
            faults.append("model-profile artifact missing")
        elif model_profile_sha is not None and model_profile_sha not in {
            "",
            profile_sha,
        }:
            faults.append("model-profile artifact hash mismatch")
        elif model_profile_sha in (None, ""):
            model_profile_sha = profile_sha
    else:
        faults.append("trial artifact directory missing")
    native_sha = text_value(sandbox.get("native_library_sha256")) or text_value(
        sidecar.get("native_library_sha256")
    )
    sources_sha = text_value(sandbox.get("installed_sources_sha256")) or text_value(
        sidecar.get("installed_sources_sha256")
    )
    if "effective_tools" in sidecar:
        tools = sidecar.get("effective_tools")
    elif "tool_allowlist" in runtime:
        tools = runtime.get("tool_allowlist")
    else:
        tools = None
    observed: dict[str, object] = {
        "case": text_value(raw.get("case")),
        "case_sha256": text_value(raw.get("case_sha256")),
        "instruction_sha256": instruction_sha,
        "arm": text_value(configuration.get("arm")),
        "command_sha256": text_value(configuration.get("command_sha256")),
        "inputs_sha256": text_value(configuration.get("inputs_sha256")),
        "effective_sha256": text_value(configuration.get("effective_sha256")),
        "model": text_value(raw.get("model")),
        "agent": object_value(raw.get("agent")),
        "weights_sha256": text_value(raw.get("model_sha256")),
        "host_profile_sha256": text_value(sandbox.get("host_profile_sha256")),
        "model_profile_sha256": model_profile_sha,
        "native_library_sha256": native_sha,
        "installed_sources_sha256": sources_sha,
        "effective_tools": tools,
        "sampling": _observed_sampling(runtime, sidecar),
    }
    return observed, faults


def _compare_simple(  # noqa: PLR0913 - one identity comparison needs both sides
    expected: dict[str, object],
    observed: dict[str, object],
    field: str,
    missing: list[str],
    mismatches: list[str],
    *,
    label: str | None = None,
) -> None:
    if field not in expected:
        return
    wanted = expected.get(field)
    if wanted is None:
        if field == "effective_tools" and observed.get(field) is not None:
            mismatches.append("effective_tools mismatch: expected default tools")
        return
    found = observed.get(field)
    name = label or field
    if found is None:
        missing.append(f"{name} observed evidence missing")
        return
    if found != wanted:
        if field == "instruction_sha256":
            mismatches.append(
                f"instruction artifact hash mismatch: expected {wanted}, got {found}"
            )
        else:
            mismatches.append(f"{name} mismatch: expected {wanted}, got {found}")


def _compare_agent(
    expected: object,
    observed: object,
    missing: list[str],
    mismatches: list[str],
) -> None:
    wanted = object_value(expected)
    if wanted is None:
        return
    found = object_value(observed)
    if found is None:
        missing.append("agent observed evidence missing")
        return
    for key in ("name", "version", "model", "reasoning"):
        if wanted.get(key) != found.get(key):
            mismatches.append(
                f"agent {key} mismatch: expected {wanted.get(key)!r}, "
                f"got {found.get(key)!r}"
            )


def _compare_tools(
    expected: object,
    observed: object,
    missing: list[str],
    mismatches: list[str],
) -> None:
    if expected is None:
        if observed is not None:
            mismatches.append(
                f"effective_tools mismatch: expected default, got {observed!r}"
            )
        return
    if observed is None:
        missing.append("effective_tools observed evidence missing")
        return
    if not isinstance(expected, list) or not isinstance(observed, list):
        mismatches.append("effective_tools mismatch: value is not a list")
        return
    wanted = sorted(cast("list[object]", expected), key=str)
    found = sorted(cast("list[object]", observed), key=str)
    if wanted != found:
        mismatches.append(
            f"effective_tools mismatch: expected {wanted!r}, got {found!r}"
        )


def _compare_sampling(
    expected: object,
    observed: object,
    missing: list[str],
    mismatches: list[str],
) -> None:
    wanted = object_value(expected)
    if wanted is None:
        return
    found = object_value(observed)
    if found is None:
        missing.append("sampling observed evidence missing")
        return
    for key in SAMPLING_FIELDS:
        if key not in wanted:
            continue
        if key not in found or found.get(key) is None:
            missing.append(f"sampling.{key} observed evidence missing")
            continue
        if wanted.get(key) != found.get(key):
            label = "seed" if key == "seed" else f"sampling.{key}"
            mismatches.append(
                f"{label} mismatch: expected {wanted.get(key)!r}, "
                f"got {found.get(key)!r}"
            )


def compare_identity(
    expected: dict[str, object], observed: dict[str, object]
) -> tuple[list[str], list[str]]:
    """Return missing evidence and mismatch errors for one identity."""
    wanted = normalize_expected(expected)
    missing: list[str] = []
    mismatches: list[str] = []
    for field in (
        "case",
        "case_sha256",
        "instruction_sha256",
        "arm",
        "model",
        "command_sha256",
        "inputs_sha256",
        "effective_sha256",
        "weights_sha256",
        "host_profile_sha256",
        "model_profile_sha256",
        "native_library_sha256",
        "installed_sources_sha256",
    ):
        if (
            field == "weights_sha256"
            and field not in wanted
            and "model_sha256" in expected
        ):
            wanted[field] = expected["model_sha256"]
        _compare_simple(wanted, observed, field, missing, mismatches)
    _compare_agent(wanted.get("agent"), observed.get("agent"), missing, mismatches)
    if "effective_tools" in wanted:
        _compare_tools(
            wanted.get("effective_tools"),
            observed.get("effective_tools"),
            missing,
            mismatches,
        )
    if "sampling" in wanted:
        _compare_sampling(
            wanted.get("sampling"), observed.get("sampling"), missing, mismatches
        )
    return missing, mismatches
