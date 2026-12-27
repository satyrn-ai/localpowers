# Satyrn Agent workshop overnight screen

Date: 2026-12-27

Status: prepared

This is an exploratory screen of the AgentClinic cases with Satyrn Agent
`0.1.0` and Ternary Bonsai 2 9B on Metal. It replaces the Pi plus llama.cpp
screen for the next overnight run. It starts with the easiest case and runs
the Phase 2 workshop case next. It makes no comparative claim and does not
decide a product change.

## Inputs

- Harness: Satyrn Evals worktree
  `satyrn-evals/.worktrees/integration-agentclinic`, branch
  `integration/agentclinic-bonsai9b` at `f6d7121a2756dc5157f138bf0d3331d95d155aa0`
- Agent: Satyrn Agent `0.1.0`
- Agent worktree: `satyrn-agent/.worktrees/integration-agentclinic`, branch
  `integration/agentclinic-bonsai9b` at `584a722`
- Agent native library: `.ds4/ds4py/lib/libds4.dylib` and its Metal sources
  from the Satyrn Agent integration worktree
- Model: `ternary-bonsai-2-9b`, weights digest
  `7a89ab48f5038c704480f60781f9b8d4035351f5f6beb7d11fad80001fde23f9`
- Host profile SHA-256:
  `c12ef8a8e644a0c8ba6e3dbf297b40dc0b6a6669009f4a5af468385e6bfd3b7f`
- Model profile SHA-256:
  `dbd52e6e4bdad767caa4ed56f5ace629c3f12b6488c13b6ee352fc1ea93957c5`
- Raw evidence root: `localpowers-evidence/satyrn-agent-workshop-overnight-2026-12-27`
  from `~/projects/satyrn`

Case order, starting with the easiest case:

1. `agentclinic-01-home-page`
2. `agentclinic-workshop-01-complaints-board` (Phase 2)
3. `agentclinic-workshop-02-add-complaint` (Phase 3)
4. `agentclinic-workshop-03-resolve-complaint` (Phase 4)
5. `agentclinic-medium`
6. `agentclinic-hard`

## Preparation checks

Two smoke trials already ran in the new raw evidence root with the hosted
Satyrn Agent profile:

- `agentclinic-01-home-page`: valid, 98.3 seconds, 12 of 14 checks passed.
- `agentclinic-workshop-01-complaints-board`: valid, 540.4 seconds, 6 of 13
  checks passed.

The local runner is
`localpowers-evidence/satyrn-agent-workshop-overnight-2026-12-27/run-agent-screen.sh`.
It repeats the case order until the time budget ends. The supervisor script
keeps the fixed deadline if the runner stops early. The previous Pi plus
llama.cpp raw evidence root and its manifest were removed at the user request;
only its aggregate report remains at
`localpowers-evidence/agentclinic-overnight-2026-12-26.report.json`.

## Result

Pending the next overnight run.

## macOS integration smoke test

On 2026-12-27 the integration branches passed this smoke test on macOS:

- Satyrn Agent integration branch: `satyrn-agent --version` reports `0.1.0`;
  `satyrn-agent acp` with empty stdin exits `0`.
- Satyrn Evals integration branch: `qualify` passes for all six AgentClinic
  cases; `check-inference` passes for the Prism host and Bonsai 2 9B model
  profile.
- Satyrn Evals tests: 669 passed, 21 skipped, 34 subtests passed.
- Satyrn Agent model-free tests: 651 passed.
- `report` reads the two smoke trial records in the new raw evidence root and
  reports both cases.
- Live smoke runs through Satyrn Agent and Bonsai 2 9B on Metal produce valid
  records with release offload evidence, measured traces, token usage, and
  complete cleanup. The home page passed 12 of 14 checks; Phase 2 passed 6 of
  13 checks.
