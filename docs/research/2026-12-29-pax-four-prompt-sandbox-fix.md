# Pax four-prompt sandbox fix

- Date: 2026-12-29
- Status: implemented and confirmed in a fresh-worker Linux CUDA smoke.
  See [M-01 Medium smoke fresh-worker results](2026-12-29-m01-medium-smoke-fresh-results.md).
  M-02 still needs new cost approval.
- Related records: [M-01 Medium smoke results](2026-12-29-m01-medium-smoke-results.md),
  [M-01 Medium smoke plan](2026-12-29-m01-medium-smoke-plan.md), and
  [SATYRN local integration continuation](2026-12-29-satyrn-local-integration-fixes-continuation.md).

## Cause

The M-01 Pax four-prompt smoke failed before the first prompt. Its stderr
showed `ds4: failed to set Linux cuda backend oom_score_adj=1000: Permission denied`,
`ds4: CUDA init set device failed`, and `Plugin 'ds4': EngineError: ds4_engine_open failed (1)`.
The single-prompt Pax validation on the same worker passed.

The Linux Nono profile grants `/proc/self` to the sandboxed launcher process
and keeps the rest of `/proc` narrow. The single-prompt path execs the Pax
child in place, so the engine keeps the launcher PID. The four-prompt path
kept the launcher as a parent and spawned a new child process for each prompt.
Each child had a different PID. The `/proc/self` grant named the parent, so
the child `/proc/self` was denied. This also caused the CUDA start failure.

## Change

The fix keeps all prompts in one process and one saved conversation. It does
not open `/proc` to all processes.

- Satyrn Evals is unchanged.
- ds4-py `65584c7` runs the Pax prompt sequence in the current process through
  `pydantic_ai_pax.__main__.main`. `pax_launcher` applies the Pax environment
  values for the sequence and restores them after the sequence. It saves and
  restores the working directory. It gives the first prompt `--session-id` and
  later prompts `--resume` with that one ID. It stops at the first non-zero
  status. The single-prompt child path is unchanged.
- Satyrn Agent `faf06ea` requires both `_prompt_sequence` and
  `_run_pax_sequence` in the installed ds4-py. The wrapper delegates a sequence
  without replacing the parent or spawning an agent child. A single headless
  prompt still execs in place.
- Localpowers `scripts/install-local-ds4py.sh` now expects ds4-py `65584c7`,
  installs with `--no-cache`, verifies the installed source digests, and runs
  a model-free four-prompt Pax check. The check fails if `_run_child` runs and
  confirms four prompt calls with one session ID.

## Verification

- ds4-py `tests/agent/test_pax_launcher.py`: 32 passed. The tests prove that a
  sequence calls one in-process prompt function per prompt, uses one session
  ID with `--resume` after the first prompt, stops on failure, never calls
  `_run_child`, and restores the Pax environment. A real model-free
  `pydantic_ai_pax` CLI check with `TestModel` ran two prompts in one process
  and saved one conversation with four messages.
- ds4-py Pax, prompt-sequence, and plugin tests: 67 passed. Full non-live
  suite: 3,356 passed, 23 skipped with a temporary HOME. `prek run --all-files` passed.
- A direct model-free probe with the real `pydantic_ai_pax` CLI, the real ds4
  plugin, and a fake engine ran two prompts in one process. It opened the
  engine twice and wrote one native session directory with two step snapshots.
- Satyrn Agent model-free and abnormal suites: 814 passed against both the
  locked ds4-py and the local overlay. `prek run --all-files` passed. The new
  sequence tests cover the old-launcher refusal and delegation without process
  replacement; they do not require the local overlay.
- Localpowers tests, static gate, and strict site build passed after the
  records update.

## Limits and next step

The model-free checks cannot prove Linux Nono `/proc/self` access or CUDA
startup. The fake-engine probe proves that repeated Pax runs in one process
can open and close the plugin twice and keep one native session. The fresh-worker
Linux CUDA smoke completed on 2026-12-29 with Satyrn Evals `7e2f888`, Satyrn
Agent `caaaadd`, and ds4-py `65584c7`. Both smoke trials were mechanically
valid. The Pax trial completed four prompts in one conversation. Do not widen
`/proc` to make a smoke pass.

This fix changes no user-facing behavior. No user documentation change is
needed.
