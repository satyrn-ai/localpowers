#!/usr/bin/env bash
# Install the reviewed local ds4-py worktree into the Satyrn Agent worktree.
set -euo pipefail

satyrn_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
ds4py_dir="${SATYRN_DS4PY_WORKTREE:-$satyrn_root/ds4-py/.worktrees/integration-agentclinic}"
agent_dir="${SATYRN_AGENT_WORKTREE:-$satyrn_root/satyrn-agent/.worktrees/integration-agentclinic}"
expected_commit="${SATYRN_DS4PY_COMMIT:-baed864}"

if ! command -v uv >/dev/null 2>&1; then
  echo "install-local-ds4py: run this command inside devenv shell" >&2
  exit 1
fi
if [ ! -d "$ds4py_dir/src/ds4py" ]; then
  echo "install-local-ds4py: ds4-py worktree not found: $ds4py_dir" >&2
  exit 1
fi
target_venv="$agent_dir/.venv"
if [ ! -x "$target_venv/bin/python" ]; then
  echo "install-local-ds4py: Satyrn Agent venv not found: $target_venv" >&2
  exit 1
fi

actual_commit="$(git -C "$ds4py_dir" rev-parse --short HEAD)"
if [ "$actual_commit" != "$expected_commit" ]; then
  echo "install-local-ds4py: expected ds4-py $expected_commit, found $actual_commit" >&2
  exit 1
fi

cd "$agent_dir"
uv pip install --python "$target_venv/bin/python" --no-deps --reinstall --no-cache "$ds4py_dir"
"$target_venv/bin/python" - "$ds4py_dir" <<'PY'
import hashlib
import pathlib
import sys

import ds4py

source = pathlib.Path(sys.argv[1]) / "src" / "ds4py"
installed = pathlib.Path(ds4py.__file__).parent
for relative in (
    "binding_provenance.py",
    "message_rendering.py",
    "pax_launcher.py",
    "agent_cli.py",
    "capabilities/compaction_tail.py",
):
    expected = hashlib.sha256((source / relative).read_bytes()).hexdigest()
    actual = hashlib.sha256((installed / relative).read_bytes()).hexdigest()
    if expected != actual:
        raise SystemExit(f"installed ds4py differs from the reviewed worktree: {relative}")
import json
import os
import tempfile

import ds4py.pax_launcher as pax_launcher
from ds4py import agent_cli
from ds4py.agent_composition import DefaultAgentExtension

assert callable(getattr(pax_launcher, "_run_pax_sequence", None))
with tempfile.TemporaryDirectory() as directory:
    root = pathlib.Path(directory)
    sequence = root / "prompts.json"
    sequence.write_text(json.dumps(["one", "two", "three", "four"]), encoding="utf-8")
    os.environ["DS4_PAX_HOME"] = str(root / "pax")
    args = agent_cli.parser(DefaultAgentExtension()).parse_args(
        ["--ui", "pax", "--non-interactive", "--model", "check.gguf", "--ctx", "4096"]
    )
    args.prompt_sequence_file = sequence
    calls = []
    original_prompt = pax_launcher._run_pax_prompt
    try:
        pax_launcher._run_pax_prompt = lambda argv: calls.append(tuple(argv)) or 0
        pax_launcher._run_child = lambda *args, **kwargs: (_ for _ in ()).throw(
            AssertionError("prompt sequence spawned a child process")
        )
        if pax_launcher.run_pax(args) != 0 or len(calls) != 4:
            raise SystemExit("model-free four-prompt Pax check failed")
    finally:
        pax_launcher._run_pax_prompt = original_prompt
    session_id = calls[0][calls[0].index("--session-id") + 1]
    for call, prompt in zip(calls[1:], ["two", "three", "four"], strict=True):
        if call[call.index("--resume") + 1] != session_id or f"--prompt={prompt}" not in call:
            raise SystemExit("model-free four-prompt Pax check failed")
print("installed reviewed local ds4py into", installed)
PY
