"""Exercise the model-free runtime check command against small workspaces."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path
from typing import cast

SCRIPT = Path(__file__).parents[1] / "scripts" / "model-free-runtime-checks.py"


def _run(workspace: Path) -> tuple[int, dict[str, object]]:
    completed = subprocess.run(
        [
            sys.executable,
            str(SCRIPT),
            "--workspace",
            str(workspace),
            "--documented-command",
            sys.executable,
            "--imports",
            "json",
            "--no-request",
            "--skip-runtime",
        ],
        capture_output=True,
        text=True,
        check=False,
    )
    parsed = json.loads(completed.stdout)
    assert isinstance(parsed, dict)
    return completed.returncode, cast("dict[str, object]", parsed)


def test_environment_checks_pass_on_a_small_workspace(tmp_path: Path) -> None:
    (tmp_path / "tests").mkdir()
    (tmp_path / "tests" / "test_home.py").write_text(
        "def test_home():\n    assert True\n", encoding="utf-8"
    )
    (tmp_path / "uv.lock").write_text("", encoding="utf-8")

    code, document = _run(tmp_path)

    assert code == 0
    assert document["ok"] is True
    environment = cast("dict[str, object]", document["environment"])
    assert environment["ok"] is True
    assert environment["lockfiles_unchanged"] is True
    checks = cast("dict[str, object]", environment["checks"])
    home_test = cast("dict[str, object]", checks["home_test"])
    assert home_test["ok"] is True


def test_environment_checks_fail_when_the_home_test_fails(tmp_path: Path) -> None:
    (tmp_path / "tests").mkdir()
    (tmp_path / "tests" / "test_home.py").write_text(
        "def test_home():\n    assert False\n", encoding="utf-8"
    )

    code, document = _run(tmp_path)

    assert code == 1
    assert document["ok"] is False
    assert "environment checks failed" in cast("list[object]", document["failures"])
    environment = cast("dict[str, object]", document["environment"])
    assert "home test failed" in cast("list[object]", environment["failures"])
