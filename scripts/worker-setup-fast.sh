#!/usr/bin/env bash
# Fast Localpowers worker bootstrap.
#
# It installs the pinned code and Python environments, verifies the archive
# tree, copies the pinned canonical native library and ABI manifest (no
# per-worker CUDA rebuild), runs the model-free four-prompt Pax check, and
# writes the host profile. Qualification still runs on the worker after setup.
#
# Required inputs (defaults are the standard uploaded paths):
#   SATYRN_CODE_ARCHIVE=/tmp/satyrn-worker/code.tgz
#   SATYRN_TREE_MANIFEST=/tmp/satyrn-worker/tree-manifest.json
#   SATYRN_CANONICAL_LIB=/tmp/satyrn-worker/libds4.so.gz
#   SATYRN_CANONICAL_ABI=/tmp/satyrn-worker/libds4.abi.json
#   SATYRN_EXPECTED_LIB_SHA256=<raw lib sha256>
#   SATYRN_EXPECTED_ABI_SHA256=<abi sha256>
# Optional digest checks:
#   SATYRN_EXPECTED_CODE_ARCHIVE_SHA256, SATYRN_EXPECTED_HOST_PROFILE_SHA256,
#   SATYRN_EXPECTED_MODEL_PROFILE_SHA256.
set -euo pipefail
export UV_CACHE_DIR=/root/.cache/uv
export UV_LOCK_TIMEOUT="${UV_LOCK_TIMEOUT:-600}"
CODE_ARCHIVE="${SATYRN_CODE_ARCHIVE:-/tmp/satyrn-worker/code.tgz}"
TREE_MANIFEST="${SATYRN_TREE_MANIFEST:-/tmp/satyrn-worker/tree-manifest.json}"
CANONICAL_LIB="${SATYRN_CANONICAL_LIB:-/tmp/satyrn-worker/libds4.so.gz}"
CANONICAL_ABI="${SATYRN_CANONICAL_ABI:-/tmp/satyrn-worker/libds4.abi.json}"
EXPECTED_LIB_SHA256="${SATYRN_EXPECTED_LIB_SHA256:?SATYRN_EXPECTED_LIB_SHA256 is required}"
EXPECTED_ABI_SHA256="${SATYRN_EXPECTED_ABI_SHA256:?SATYRN_EXPECTED_ABI_SHA256 is required}"
for required_file in "$CODE_ARCHIVE" "$TREE_MANIFEST" "$CANONICAL_LIB" "$CANONICAL_ABI"; do
  if [ ! -f "$required_file" ]; then
    echo "worker-setup-fast: missing required file: $required_file" >&2
    exit 1
  fi
done
mkdir -p /root/m01/satyrn /root/m01/tools /workspace/models /root/.cache/uv

cat > /root/m01/tools/pi <<'PI'
#!/bin/sh
echo 1.10.0
PI
chmod +x /root/m01/tools/pi

cat > /root/m01/model-profile.json <<'JSON'
{
  "schema_version": 1,
  "model": {
    "id": "ternary-bonsai-2-9b",
    "path": "/workspace/models/Ternary-Bonsai-2-9B-PTQ1_0.gguf",
    "sha256": "3561df7ac7d26a71ffa991ac2db740b10841c3a350aa2676ccd3ff5d428b4e8b",
    "context_window": 20480,
    "max_output_tokens": 4096,
    "seed": 1,
    "temperature": 0.0,
    "top_p": 1.0
  }
}
JSON

cat > /root/m01/toolchain-fragment.json <<'JSON'
{
  "schema_version": 1,
  "platform": "x86_64-linux",
  "revisions": {
    "pi": "1.10.0",
    "nono": "0.16.0+satyrn.1",
    "inference": "b9190+b64739ea393b3c9d07cc9907e0a611f707838051",
    "satyrn-agent": "0.1.0"
  },
  "inference_executable": "/bin/true",
  "toolchain_paths": {
    "pi": ["/root/m01/tools/pi"],
    "python": [
      "/root/m01/satyrn/satyrn-evals/.worktrees/integration-agentclinic/.venv/bin/python",
      "/root/m01/satyrn/satyrn-evals/.worktrees/integration-agentclinic/.venv/lib/python3.14/site-packages",
      "/usr/bin/uv"
    ],
    "llama.cpp": ["/bin/true", "/root/m01/satyrn/satyrn-evals/.worktrees/integration-agentclinic"],
    "shell": ["/bin/bash"],
    "satyrn-agent": [
      "/root/m01/satyrn/satyrn-agent/.worktrees/integration-agentclinic/.venv/bin/satyrn-agent",
      "/root/m01/satyrn/satyrn-agent/.worktrees/integration-agentclinic/.venv",
      "/root/m01/satyrn/satyrn-agent/.worktrees/integration-agentclinic/src",
      "/root/m01/satyrn/satyrn-agent/.worktrees/integration-agentclinic",
      "/root/m01/ds4cuda/libds4.so",
      "/root/m01/ds4cuda",
      "/usr/local/cuda-13.2"
    ]
  }
}
JSON

MODEL=/workspace/models/Ternary-Bonsai-2-9B-PTQ1_0.gguf
MODEL_SHA=3561df7ac7d26a71ffa991ac2db740b10841c3a350aa2676ccd3ff5d428b4e8b
if [ ! -f "$MODEL" ]; then
  partial="${MODEL}.partial"
  curl -fL --retry 3 --retry-delay 5 -sS -o "$partial" \
    https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf/resolve/82265ccc78ddaac4700286a35e9badcc32376dd9/Ternary-Bonsai-2-9B-PTQ1_0.gguf
  echo "$MODEL_SHA  $partial" | sha256sum -c -
  mv "$partial" "$MODEL"
fi
echo "$MODEL_SHA  $MODEL" | sha256sum -c -

sha256sum "$CODE_ARCHIVE" > /root/m01/code-archive.sha256
if [ -n "${SATYRN_EXPECTED_CODE_ARCHIVE_SHA256:-}" ]; then
  echo "${SATYRN_EXPECTED_CODE_ARCHIVE_SHA256}  $CODE_ARCHIVE" | sha256sum -c -
fi
rm -rf /root/m01/satyrn/satyrn-evals /root/m01/satyrn/satyrn-agent /root/m01/satyrn/ds4-py
tar --exclude=._* --no-same-owner --no-same-permissions -xzf "$CODE_ARCHIVE" -C /root/m01/satyrn
python3 - "$TREE_MANIFEST" /root/m01/satyrn <<'PYTREE' > /root/m01/tree-verification.json
import hashlib
import json
import sys
from pathlib import Path

manifest = json.loads(Path(sys.argv[1]).read_text())
root = Path(sys.argv[2])
ignored = {".venv", ".ds4", ".pytest_cache", "__pycache__", ".ruff_cache", ".mypy_cache", ".ty_cache"}
missing = []
bad = []
for relative, expected in manifest.items():
    path = root / relative
    if not path.is_file():
        missing.append(relative)
        continue
    if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
        bad.append(relative)
unexpected = []
for path in root.rglob("*"):
    if not path.is_file():
        continue
    relative = path.relative_to(root).as_posix()
    if any(part in ignored for part in path.relative_to(root).parts):
        continue
    if relative not in manifest:
        unexpected.append(relative)
summary = {"files": len(manifest), "missing": len(missing), "bad": len(bad), "unexpected": len(unexpected), "missing_sample": missing[:5], "bad_sample": bad[:5], "unexpected_sample": sorted(unexpected)[:10]}
print(json.dumps(summary, sort_keys=True))
raise SystemExit(1 if missing or bad or unexpected else 0)
PYTREE

git config --global user.email agent@satyrn.local
git config --global user.name "Satyrn Worker"

uv python install 3.14 > /root/m01/python-install.log 2>&1
uv venv --clear --python 3.14 /root/m01/grader-venv > /root/m01/grader-venv.log 2>&1
uv pip install --python /root/m01/grader-venv/bin/python "fastapi[standard]==0.115.10" turbohtml==1.5.0 httpx pytest==8.3.4 >> /root/m01/grader-venv.log 2>&1

cd /root/m01/satyrn/satyrn-evals/.worktrees/integration-agentclinic
uv sync --python 3.14 --frozen --no-dev > /root/m01/evals-sync.log 2>&1
cd /root/m01/satyrn/satyrn-agent/.worktrees/integration-agentclinic
uv sync --python 3.14 --frozen --no-dev > /root/m01/agent-sync.log 2>&1
uv pip install --python .venv/bin/python --no-deps --reinstall --no-cache /root/m01/satyrn/ds4-py/.worktrees/integration-agentclinic > /root/m01/ds4py-install.log 2>&1

/root/m01/satyrn/satyrn-agent/.worktrees/integration-agentclinic/.venv/bin/python - <<'PY2' > /root/m01/installed-ds4py.json
import hashlib
import json
import os
import tempfile
from pathlib import Path

import ds4py
from ds4py import pax_launcher
from ds4py import agent_cli
from ds4py.agent_composition import DefaultAgentExtension
import satyrn_agent
from satyrn_agent import pax_launcher as agent_pax_launcher

base = Path(ds4py.__file__).parent
ds4_source = Path('/root/m01/satyrn/ds4-py/.worktrees/integration-agentclinic/src/ds4py')
required = (
    'agent.py',
    'agent_cli.py',
    'binding_provenance.py',
    'capabilities/compaction_tail.py',
    'message_rendering.py',
    'pax_entrypoint.py',
    'pax_launcher.py',
    'pax_plugin.py',
)
files = {}
for name in required:
    source = ds4_source / name
    installed = base / name
    source_sha = hashlib.sha256(source.read_bytes()).hexdigest()
    installed_sha = hashlib.sha256(installed.read_bytes()).hexdigest() if installed.is_file() else None
    if source_sha != installed_sha:
        raise SystemExit(f'installed ds4py differs from reviewed source: {name}')
    files[name] = installed_sha
agent_base = Path(satyrn_agent.__file__).parent
agent_source = Path('/root/m01/satyrn/satyrn-agent/.worktrees/integration-agentclinic/src/satyrn_agent')
agent_files = {}
for name in ('pax_launcher.py', 'cli.py', 'capabilities/workspace.py'):
    source_sha = hashlib.sha256((agent_source / name).read_bytes()).hexdigest()
    installed_sha = hashlib.sha256((agent_base / name).read_bytes()).hexdigest()
    if source_sha != installed_sha:
        raise SystemExit(f'installed satyrn agent source differs from reviewed source: {name}')
    agent_files[name] = installed_sha
agent_pax_launcher._require_prompt_sequence_support()
assert callable(getattr(pax_launcher, '_run_pax_prompt', None))
with tempfile.TemporaryDirectory() as directory:
    root = Path(directory)
    sequence = root / 'prompts.json'
    prompts = ['one', 'two', 'three', 'four']
    sequence.write_text(json.dumps(prompts), encoding='utf-8')
    old_home = os.environ.get('DS4_PAX_HOME')
    os.environ['DS4_PAX_HOME'] = str(root / 'pax')
    args = agent_cli.parser(DefaultAgentExtension()).parse_args(
        ['--ui', 'pax', '--non-interactive', '--model', 'check.gguf', '--ctx', '4096']
    )
    args.prompt_sequence_file = sequence
    calls = []
    original_prompt = pax_launcher._run_pax_prompt
    original_child = pax_launcher._run_child
    try:
        pax_launcher._run_pax_prompt = lambda argv: calls.append(tuple(argv)) or 0

        def fail_child(*args, **kwargs):
            raise AssertionError('prompt sequence spawned a child process')

        pax_launcher._run_child = fail_child
        if pax_launcher.run_pax(args) != 0 or len(calls) != 4:
            raise SystemExit('model-free four-prompt Pax check failed')
    finally:
        pax_launcher._run_pax_prompt = original_prompt
        pax_launcher._run_child = original_child
        if old_home is None:
            os.environ.pop('DS4_PAX_HOME', None)
        else:
            os.environ['DS4_PAX_HOME'] = old_home
    session_id = calls[0][calls[0].index('--session-id') + 1]
    if '--resume' in calls[0]:
        raise SystemExit('first prompt must start a new session')
    for call, prompt in zip(calls[1:], prompts[1:], strict=True):
        if call[call.index('--resume') + 1] != session_id or f'--prompt={prompt}' not in call:
            raise SystemExit('model-free four-prompt Pax check failed')
print(json.dumps({
    'package': str(base),
    'files': files,
    'agent_package': str(agent_base),
    'agent_files': agent_files,
    'pax_sequence_check': {'passed': True, 'prompts': 4, 'session_id': session_id},
}, sort_keys=True))
PY2

mkdir -p /root/m01/ds4cuda/installs/canonical
if [[ "$CANONICAL_LIB" == *.gz ]]; then
  gzip -dc "$CANONICAL_LIB" > /root/m01/ds4cuda/installs/canonical/libds4.so
else
  cp "$CANONICAL_LIB" /root/m01/ds4cuda/installs/canonical/libds4.so
fi
chmod 0755 /root/m01/ds4cuda/installs/canonical/libds4.so
if [[ "$CANONICAL_ABI" == *.gz ]]; then
  gzip -dc "$CANONICAL_ABI" > /root/m01/ds4cuda/installs/canonical/libds4.abi.json
else
  cp "$CANONICAL_ABI" /root/m01/ds4cuda/installs/canonical/libds4.abi.json
fi
echo "${EXPECTED_LIB_SHA256}  /root/m01/ds4cuda/installs/canonical/libds4.so" | sha256sum -c -
echo "${EXPECTED_ABI_SHA256}  /root/m01/ds4cuda/installs/canonical/libds4.abi.json" | sha256sum -c -
ln -sfn installs/canonical/libds4.so /root/m01/ds4cuda/libds4.so
sha256sum /root/m01/ds4cuda/libds4.so /root/m01/ds4cuda/installs/canonical/libds4.abi.json > /root/m01/ds4cuda/canonical.sha256
cd /root/m01/satyrn/satyrn-evals/.worktrees/integration-agentclinic
SATYRN_DEVENV_TOOLCHAIN=/root/m01/toolchain-fragment.json SATYRN_GRADER_VENV=/root/m01/grader-venv uv run --frozen satyrn-evals host-profile --output /root/m01/host-profile.json > /root/m01/host-profile.log 2>&1

if [ -n "${SATYRN_EXPECTED_HOST_PROFILE_SHA256:-}" ]; then
  echo "${SATYRN_EXPECTED_HOST_PROFILE_SHA256}  /root/m01/host-profile.json" | sha256sum -c -
fi
if [ -n "${SATYRN_EXPECTED_MODEL_PROFILE_SHA256:-}" ]; then
  echo "${SATYRN_EXPECTED_MODEL_PROFILE_SHA256}  /root/m01/model-profile.json" | sha256sum -c -
fi
echo SETUP_DONE > /root/m01/setup.done
