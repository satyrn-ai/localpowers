#!/usr/bin/env bash
# Install the reviewed local ds4-py worktree into the Satyrn Agent worktree.
set -euo pipefail

satyrn_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
ds4py_dir="${SATYRN_DS4PY_WORKTREE:-$satyrn_root/ds4-py/.worktrees/integration-agentclinic}"
agent_dir="${SATYRN_AGENT_WORKTREE:-$satyrn_root/satyrn-agent/.worktrees/integration-agentclinic}"
expected_commit="${SATYRN_DS4PY_COMMIT:-03849bb}"

if ! command -v uv >/dev/null 2>&1; then
  echo "install-local-ds4py: run this command inside devenv shell" >&2
  exit 1
fi
if [ ! -d "$ds4py_dir/src/ds4py" ]; then
  echo "install-local-ds4py: ds4-py worktree not found: $ds4py_dir" >&2
  exit 1
fi
if [ ! -x "$agent_dir/.venv/bin/python" ]; then
  echo "install-local-ds4py: Satyrn Agent venv not found: $agent_dir/.venv" >&2
  exit 1
fi

actual_commit="$(git -C "$ds4py_dir" rev-parse --short HEAD)"
if [ "$actual_commit" != "$expected_commit" ]; then
  echo "install-local-ds4py: expected ds4-py $expected_commit, found $actual_commit" >&2
  exit 1
fi

cd "$agent_dir"
uv pip install --python .venv/bin/python --no-deps --reinstall "$ds4py_dir"
.venv/bin/python - "$ds4py_dir" <<'PY'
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
print("installed reviewed local ds4py into", installed)
PY
