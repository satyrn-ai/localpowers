#!/usr/bin/env python3
"""Run model-free environment and runtime checks for a Satyrn stack."""

from __future__ import annotations

import argparse
import asyncio
import hashlib
import importlib.metadata
import importlib.util
import inspect
import json
import os
import shlex
import shutil
import subprocess
import tempfile
from pathlib import Path
from typing import cast

SCHEMA_VERSION = 1
DEFAULT_DOCUMENTED_COMMAND = "uv run --frozen python"
DEFAULT_IMPORTS = "app,fastapi,httpx,uvicorn"
DEFAULT_TEST_FILE = "tests/test_home.py"
IGNORED_SNAPSHOT_DIRS = frozenset(
    {".git", ".venv", ".devenv", "__pycache__", ".pytest_cache"}
)
REQUIRED_PACKAGES = (
    "pydantic-ai-slim",
    "pydantic-ai-pax",
    "pydantic-ai-harness",
    "ds4py",
    "satyrn-agent",
)
DS4_FILES = ("pax_launcher.py", "pax_plugin.py", "agent.py", "pax_entrypoint.py")
BASE_TOOLS = ("read_file", "write_file", "edit_file", "shell")
EXTRA_TOOLS = ("list_files", "grep")
HTTP_OK = 200
REQUEST_LIMIT_WRAP_REQUESTS = 2


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _run(
    command: list[str],
    *,
    cwd: Path,
    timeout: float,
    env: dict[str, str] | None = None,
) -> dict[str, object]:
    try:
        completed = subprocess.run(  # noqa: S603
            command,
            cwd=cwd,
            env=env,
            capture_output=True,
            text=True,
            timeout=timeout,
            check=False,
        )
    except (OSError, subprocess.TimeoutExpired) as error:
        return {
            "command": command,
            "returncode": None,
            "stdout": "",
            "stderr": str(error),
        }
    return {
        "command": command,
        "returncode": completed.returncode,
        "stdout": completed.stdout,
        "stderr": completed.stderr,
    }


def _snapshot(workspace: Path) -> dict[str, str]:
    files: dict[str, str] = {}
    for path in sorted(workspace.rglob("*")):
        if not path.is_file():
            continue
        relative = path.relative_to(workspace)
        if any(part in IGNORED_SNAPSHOT_DIRS for part in relative.parts):
            continue
        files[relative.as_posix()] = _sha256(path)
    return files


def _interpreter_script(imports: tuple[str, ...]) -> str:
    return (
        "import importlib.util, json, os, sys; "
        "from pathlib import Path; "
        "mods = {}; "
        "names = " + json.dumps(list(imports)) + "; "
        "\nfor name in names:\n"
        "    try:\n"
        "        spec = importlib.util.find_spec(name)\n"
        "        mods[name] = None if spec is None else spec.origin\n"
        "    except Exception as error:\n"
        "        mods[name] = f'error: {error}'\n"
        "print(json.dumps({"
        "'executable': str(Path(sys.executable).resolve()), "
        "'prefix': sys.prefix, "
        "'base_prefix': sys.base_prefix, "
        "'version': sys.version.split()[0], "
        "'cwd': os.getcwd(), "
        "'imports': mods"
        "}, sort_keys=True))"
    )


def _request_script(request_path: str) -> str:
    return (
        "import json; "
        "from fastapi.testclient import TestClient; "
        "from app import app; "
        "response = TestClient(app).get(" + json.dumps(request_path) + "); "
        "print(json.dumps({'status_code': response.status_code, "
        "'content_type': response.headers.get('content-type')}))"
    )


def _parse_interpreters(stdout: str) -> dict[str, object] | None:
    try:
        parsed = json.loads(stdout.strip().splitlines()[-1])
    except IndexError, json.JSONDecodeError:
        return None
    return parsed if isinstance(parsed, dict) else None


def _command_with_python(documented: list[str], arguments: list[str]) -> list[str]:
    return [*documented, *arguments]


def _test_command(documented: list[str], test_file: str) -> list[str]:
    return [*documented, "-m", "pytest", "-q", test_file]


def _offline_command(
    documented: list[str], imports: tuple[str, ...]
) -> list[str] | None:
    if documented[:2] == ["uv", "run"] and documented[-1:] == ["python"]:
        return [
            *documented[:-1],
            "--offline",
            "python",
            "-c",
            _interpreter_script(imports),
        ]
    return None


def _interpreter_check(
    label: str,
    command: list[str],
    *,
    workspace: Path,
    imports: tuple[str, ...],
    timeout: float,
) -> dict[str, object]:
    if shutil.which(command[0]) is None:
        return {"label": label, "available": False, "command": command}
    result = _run(
        _command_with_python(command, ["-c", _interpreter_script(imports)]),
        cwd=workspace,
        timeout=timeout,
    )
    parsed = _parse_interpreters(str(result["stdout"]))
    return {
        "label": label,
        "available": True,
        "command": command,
        "returncode": result["returncode"],
        "result": parsed,
        "stderr": str(result["stderr"])[-1000:],
        "ok": result["returncode"] == 0 and parsed is not None,
    }


def check_environment(  # noqa: PLR0912, PLR0913
    workspace: Path,
    *,
    documented_command: str,
    imports: tuple[str, ...],
    test_file: str,
    request_path: str | None,
    timeout: float,
) -> dict[str, object]:
    workspace = workspace.resolve()
    failures: list[str] = []
    if not workspace.is_dir():
        return {"ok": False, "failures": [f"workspace not found: {workspace}"]}

    documented = shlex.split(documented_command)
    if not documented:
        return {"ok": False, "failures": ["documented command is empty"]}
    lockfiles_before = {
        name: _sha256(workspace / name)
        for name in ("uv.lock", "pyproject.toml")
        if (workspace / name).is_file()
    }
    snapshot_before = _snapshot(workspace)

    checks: dict[str, object] = {}
    documented_check = _interpreter_check(
        "documented",
        documented,
        workspace=workspace,
        imports=imports,
        timeout=timeout,
    )
    checks["documented"] = documented_check
    if documented_check.get("ok") is not True:
        failures.append("documented command failed")

    for label, command in (("python", ["python"]), ("python3", ["python3"])):
        check = _interpreter_check(
            label,
            command,
            workspace=workspace,
            imports=imports,
            timeout=timeout,
        )
        checks[label] = check

    offline = _offline_command(documented, imports)
    if offline is None:
        checks["offline"] = {
            "ok": None,
            "reason": "documented command is not uv run python",
        }
    else:
        offline_result = _run(offline, cwd=workspace, timeout=timeout)
        offline_parsed = _parse_interpreters(str(offline_result["stdout"]))
        checks["offline"] = {
            "ok": offline_result["returncode"] == 0 and offline_parsed is not None,
            "command": offline,
            "returncode": offline_result["returncode"],
            "stderr": str(offline_result["stderr"])[-1000:],
            "result": offline_parsed,
        }
        if checks["offline"]["ok"] is False:
            failures.append("offline check failed")

    if (workspace / test_file).is_file():
        test_result = _run(
            _test_command(documented, test_file),
            cwd=workspace,
            timeout=timeout,
        )
        test_output = str(test_result["stdout"]) + str(test_result["stderr"])
        checks["home_test"] = {
            "ok": test_result["returncode"] == 0,
            "command": test_result["command"],
            "returncode": test_result["returncode"],
            "tail": test_output[-2000:],
        }
        if test_result["returncode"] != 0:
            failures.append("home test failed")
    else:
        checks["home_test"] = {"ok": None, "reason": "test file not present"}

    if request_path is None:
        checks["request"] = {"ok": None, "reason": "request path not supplied"}
    else:
        request_result = _run(
            _command_with_python(documented, ["-c", _request_script(request_path)]),
            cwd=workspace,
            timeout=timeout,
        )
        request_parsed = _parse_interpreters(str(request_result["stdout"]))
        request_ok = (
            request_result["returncode"] == 0
            and request_parsed is not None
            and request_parsed.get("status_code") == HTTP_OK
        )
        checks["request"] = {
            "ok": request_ok,
            "command": request_result["command"],
            "returncode": request_result["returncode"],
            "result": request_parsed,
            "stderr": str(request_result["stderr"])[-1000:],
        }
        if not request_ok:
            failures.append("in-process request failed")

    lockfiles_after = {
        name: _sha256(workspace / name)
        for name in ("uv.lock", "pyproject.toml")
        if (workspace / name).is_file()
    }
    snapshot_after = _snapshot(workspace)
    created = sorted(set(snapshot_after) - set(snapshot_before))
    deleted = sorted(set(snapshot_before) - set(snapshot_after))
    modified = sorted(
        name
        for name in set(snapshot_before) & set(snapshot_after)
        if snapshot_before[name] != snapshot_after[name]
    )
    lockfiles_unchanged = lockfiles_before == lockfiles_after
    if not lockfiles_unchanged:
        failures.append("lockfile or pyproject changed")
    return {
        "ok": not failures,
        "failures": failures,
        "workspace": str(workspace),
        "documented_command": documented,
        "imports": list(imports),
        "checks": checks,
        "lockfiles_unchanged": lockfiles_unchanged,
        "generated_files": {
            "created": created,
            "modified": modified,
            "deleted": deleted,
        },
    }


def _package_info() -> dict[str, object]:
    packages: dict[str, object] = {}
    for name in REQUIRED_PACKAGES:
        try:
            version = importlib.metadata.version(name)
        except importlib.metadata.PackageNotFoundError:
            packages[name] = {"installed": False}
            continue
        packages[name] = {"installed": True, "version": version}
    module_names = {
        "pydantic_ai": "pydantic_ai",
        "pydantic_ai_pax": "pydantic_ai_pax",
        "pydantic_ai_harness": "pydantic_ai_harness",
        "ds4py": "ds4py",
        "satyrn_agent": "satyrn_agent",
    }
    sources: dict[str, object] = {}
    for label, module_name in module_names.items():
        spec = importlib.util.find_spec(module_name)
        if spec is None or spec.origin is None:
            sources[label] = {"imported": False}
            continue
        location = Path(spec.origin).resolve()
        entry: dict[str, object] = {"imported": True, "file": str(location)}
        if label == "ds4py":
            base = location.parent
            entry["files"] = {
                name: _sha256(base / name)
                for name in DS4_FILES
                if (base / name).is_file()
            }
        sources[label] = entry
    return {"packages": packages, "sources": sources}


def _pax_static_checks() -> dict[str, object]:
    from pydantic_ai_harness.coder import Coder  # noqa: PLC0415
    from pydantic_ai_pax.builtin_plugins import coder as pax_coder  # noqa: PLC0415
    from pydantic_ai_pax.config.builtins import MINIMAL_PLUGINS  # noqa: PLC0415

    coder_source = inspect.getsource(pax_coder)
    wrap_default = inspect.signature(Coder).parameters["wrap_up_at_limits"].default
    return {
        "minimal_plugins": sorted(MINIMAL_PLUGINS),
        "detect_loops_in_minimal": "detect_loops" in MINIMAL_PLUGINS,
        "coder_detect_loops_false": "detect_loops=False" in coder_source,
        "coder_wrap_up_default": wrap_default,
        "ok": "detect_loops" not in MINIMAL_PLUGINS
        and "detect_loops=False" in coder_source
        and wrap_default is True,
    }


async def _tool_allowlist_probe() -> dict[str, object]:
    from pydantic_ai import Agent  # noqa: PLC0415
    from pydantic_ai.messages import ModelResponse, TextPart  # noqa: PLC0415
    from pydantic_ai.models.function import FunctionModel  # noqa: PLC0415
    from pydantic_ai_harness.coder import Coder  # noqa: PLC0415
    from satyrn_agent.capabilities.tool_allowlist import ToolAllowlist  # noqa: PLC0415

    async def probe(allowed: tuple[str, ...]) -> list[str]:
        exposed: list[str] = []

        def script(_messages: object, info: object) -> ModelResponse:
            tools = getattr(info, "function_tools", [])
            exposed[:] = [str(getattr(tool, "name", "")) for tool in tools]
            return ModelResponse(parts=[TextPart("done")])

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            agent = Agent(
                FunctionModel(script),  # ty: ignore[invalid-argument-type]
                capabilities=[
                    Coder(
                        working_dir=root,
                        skills=False,
                        sub_agents=False,
                        repo_context=False,
                    ),
                    ToolAllowlist(allowed=allowed),
                ],
            )
            await agent.run("inspect")
        return exposed

    base = await probe(BASE_TOOLS)
    extended = await probe((*BASE_TOOLS, *EXTRA_TOOLS))
    aliases = ("list_directory", "search_files")
    return {
        "base_tools": base,
        "extended_tools": extended,
        "base_ok": set(base) == set(BASE_TOOLS),
        "extended_ok": set(extended) == {*BASE_TOOLS, *EXTRA_TOOLS},
        "aliases_absent": not any(name in extended for name in aliases),
        "ok": set(base) == set(BASE_TOOLS)
        and set(extended) == {*BASE_TOOLS, *EXTRA_TOOLS}
        and not any(name in extended for name in aliases),
    }


async def _wrap_up_probe() -> dict[str, object]:
    from pydantic_ai import Agent, UsageLimits  # noqa: PLC0415
    from pydantic_ai.messages import (  # noqa: PLC0415
        ModelResponse,
        TextPart,
        ToolCallPart,
    )
    from pydantic_ai.models.function import FunctionModel  # noqa: PLC0415
    from pydantic_ai_harness.wrap_up_at_limits import (  # noqa: PLC0415
        WrapUpAtLimits,
        wrapped_up_by,
    )

    requests: list[dict[str, object]] = []

    def script(messages: object, info: object) -> ModelResponse:
        request_messages = cast("list[object]", messages)
        last_parts = getattr(request_messages[-1], "parts", [])
        content = " ".join(str(getattr(part, "content", "")) for part in last_parts)
        requests.append(
            {
                "tools": [
                    str(getattr(tool, "name", ""))
                    for tool in getattr(info, "function_tools", [])
                ],
                "wrap_up_prompt": "budget allows only" in content,
            }
        )
        if len(requests) == 1:
            return ModelResponse(
                parts=[ToolCallPart("ping", {}, tool_call_id="call-1")]
            )
        return ModelResponse(parts=[TextPart("done")])

    async def ping() -> str:
        return "pong"

    agent = Agent(
        FunctionModel(script),  # ty: ignore[invalid-argument-type]
        capabilities=[WrapUpAtLimits()],
        tools=[ping],
    )
    result = await agent.run("do it", usage_limits=UsageLimits(request_limit=2))
    wrapped = wrapped_up_by(result.all_messages())
    last = requests[-1] if requests else {}
    return {
        "request_count": len(requests),
        "wrapped_up_by": wrapped,
        "last_request": last,
        "ok": wrapped == "request_limit"
        and len(requests) == REQUEST_LIMIT_WRAP_REQUESTS
        and bool(last.get("wrap_up_prompt")),
    }


def _ds4py_source_check(
    source: Path, installed: dict[str, object]
) -> dict[str, object]:
    root = source / "src" / "ds4py"
    files: dict[str, object] = {}
    mismatches: list[str] = []
    for name in DS4_FILES:
        expected_path = root / name
        actual_path = Path(str(installed.get("file", ""))).parent / name
        if not expected_path.is_file():
            mismatches.append(name)
            continue
        expected = _sha256(expected_path)
        actual = _sha256(actual_path) if actual_path.is_file() else None
        files[name] = expected
        if actual != expected:
            mismatches.append(name)
    commit: str | None = None
    try:
        result = subprocess.run(  # noqa: S603
            [  # noqa: S607
                "git",
                "-C",
                str(source),
                "rev-parse",
                "HEAD",
            ],
            capture_output=True,
            text=True,
            timeout=10,
            check=False,
        )
        if result.returncode == 0:
            commit = result.stdout.strip()
    except OSError, subprocess.TimeoutExpired:
        commit = None
    return {
        "source": str(source.resolve()),
        "commit": commit,
        "files": files,
        "mismatches": mismatches,
        "ok": not mismatches,
    }


def check_runtime(ds4py_source: Path | None = None) -> dict[str, object]:
    failures: list[str] = []
    packages = _package_info()
    package_entries = cast("dict[str, object]", packages["packages"])
    missing = [
        name
        for name in REQUIRED_PACKAGES
        if not isinstance(package_entries.get(name), dict)
        or not cast("dict[str, object]", package_entries[name]).get("installed")
    ]
    if missing:
        return {
            "ok": False,
            "failures": [f"missing packages: {', '.join(missing)}"],
            "packages": packages,
        }
    source_check: dict[str, object] | None = None
    if ds4py_source is not None:
        sources = cast("dict[str, object]", packages["sources"])
        installed = cast("dict[str, object]", sources["ds4py"])
        source_check = _ds4py_source_check(ds4py_source, installed)
        if source_check["ok"] is not True:
            failures.append("ds4-py source differs from installed files")
    try:
        pax_static = _pax_static_checks()
    except Exception as error:  # noqa: BLE001 - collect check failure
        pax_static = {"ok": False, "error": str(error)}
    if pax_static.get("ok") is not True:
        failures.append("Pax minimal or Coder settings failed")
    try:
        tool_allowlist = asyncio.run(_tool_allowlist_probe())
    except Exception as error:  # noqa: BLE001 - collect check failure
        tool_allowlist = {"ok": False, "error": str(error)}
    if tool_allowlist.get("ok") is not True:
        failures.append("tool allowlist probe failed")
    try:
        wrap_up = asyncio.run(_wrap_up_probe())
    except Exception as error:  # noqa: BLE001 - collect check failure
        wrap_up = {"ok": False, "error": str(error)}
    if wrap_up.get("ok") is not True:
        failures.append("wrap-up probe failed")
    return {
        "ok": not failures,
        "failures": failures,
        "packages": packages,
        "ds4py_source": source_check,
        "pax": pax_static,
        "tool_allowlist": tool_allowlist,
        "wrap_up": wrap_up,
    }


def _arguments() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Run model-free environment and runtime checks."
    )
    parser.add_argument("--workspace", type=Path)
    parser.add_argument("--documented-command", default=DEFAULT_DOCUMENTED_COMMAND)
    parser.add_argument("--imports", default=DEFAULT_IMPORTS)
    parser.add_argument("--test-file", default=DEFAULT_TEST_FILE)
    parser.add_argument("--request-path", default="/")
    parser.add_argument("--no-request", action="store_true")
    parser.add_argument("--timeout", type=float, default=120.0)
    parser.add_argument("--skip-environment", action="store_true")
    parser.add_argument("--skip-runtime", action="store_true")
    parser.add_argument("--ds4py-source", type=Path)
    return parser.parse_args()


def main() -> int:
    os.environ.setdefault("PYDANTIC_AI_NO_BANNER", "1")
    args = _arguments()
    document: dict[str, object] = {"schema_version": SCHEMA_VERSION}
    failures: list[str] = []
    if args.workspace is not None and not args.skip_environment:
        imports = tuple(
            name.strip() for name in args.imports.split(",") if name.strip()
        )
        environment = check_environment(
            args.workspace,
            documented_command=args.documented_command,
            imports=imports,
            test_file=args.test_file,
            request_path=None if args.no_request else args.request_path,
            timeout=args.timeout,
        )
        document["environment"] = environment
        if environment.get("ok") is not True:
            failures.append("environment checks failed")
    if not args.skip_runtime:
        runtime = check_runtime(args.ds4py_source)
        document["runtime"] = runtime
        if runtime.get("ok") is not True:
            failures.append("runtime checks failed")
    document["ok"] = not failures
    document["failures"] = failures
    print(json.dumps(document, indent=2, sort_keys=True))
    return 0 if not failures else 1


if __name__ == "__main__":
    raise SystemExit(main())
