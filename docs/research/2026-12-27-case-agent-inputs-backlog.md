# Case agent inputs and Pax code quality backlog

- Date: 2026-12-27
- Source: Pax code quality tools thread
- Status: implementation started; issues filed after user approval

## Proposed Satyrn Evals feature request

Title: `feat(cases): let cases declare and record Pi and Satyrn Agent extensions, skills, and context`

### Problem

Satyrn Evals ADR 0007 makes every sandboxed trial extension-free. A case cannot
declare Pi extensions, skills, or context files, and the fixed agent commands
cannot load them. Satyrn Agent has no matching policy flag: its native profile
loads workspace `AGENTS.md` through `RepoContext` and workspace skills through
`Skills`, while Pi disables both. A case therefore cannot test an extension or
skill arm, and the current policy is accidental for Satyrn Agent.

### Required result

A case can declare and select agent inputs, and the harness can test them:

- Pi extension paths and Pi or Satyrn Agent skill paths.
- Satyrn Agent workspace skill and `AGENTS.md` policy, and a project extension
  loader.
- Trust and approval behavior for executable extension code.
- Public evidence records that state exactly what was installed and used.

This feature needs a new ADR that replaces ADR 0007's blanket extension-free
rule, a sandbox and trust review, case schema and loader changes, agent command
changes, and deterministic tests.

### Suggested first slice

- Add case `inputs.extensions` and `inputs.skills` path selection.
- Load declared Pi extensions and skills while keeping discovery disabled.
- Add explicit Satyrn Agent context-file and skill policy flags.
- Add a Satyrn Agent project extension loader.
- Add model-free scripted tests and document the trust boundary.

Related records: Satyrn Evals ADR 0007, Satyrn Evals issue #60, and the
Satyrn Agent extension protocol.

## Localpowers backlog additions

Record these for later LP.5 work, not as new roadmap cycles.

- Harness `RequireVerification`: checks `pytest`, `mypy`, `pyright`,
  `basedpyright`, `ty check`, and `ruff`. It does not cover `pyrefly`; extend
  through `verification_commands` while preserving defaults. The Phase 2 traces
  show the last edit before the last shell in all A0 and A1 runs, and agents
  pass weak self-written tests. Pair it with an authoritative public check.
  The Satyrn Agent integration point is the capability composition hook used
  by `minimum_remediations`. The native profile works with harness `Shell` and
  `FileSystem`, but the `--tool-profile pi` `PiToolset` replaces `bash`
  metadata, so it needs an adapter.
- Harness `Goal`: a caller-defined completion verifier for acceptance and spec
  checks.
- Harness `DetectLoops`, `ToolBudgets`, and `WrapUpAtLimits`: address the
  200-request, loop, and parser-error invalid runs. Tune `ClearToolResults` and
  compaction for quiet test output and the existing 0 to 5 compactions. The
  existing `ToolOutputLimits` and `LLMCompaction` capabilities are already
  present. `Guardrails` is already used by the minimum remediations arm.
- Pax `coder` plugin: builds Localpowers workflows with a Harness `Coder`
  wrapper, sub-agents and task control, skills and commands, repo context,
  session recall, cache notices, and optional `require_verification` (off by
  default). Configure settings through `/plugins configure coder`. It is not
  loaded in Satyrn Agent eval runs or in `--minimal -x ds4` Pax runs.
- Python quality plugin gap: no Pydantic or community Pax plugin or Harness
  capability ships `ruff`, `ty`, `pyrefly`, `pytest`, coverage, `pyupgrade`,
  or debugger tools. Only built-in `hooks` configuration and a documentation
  example (`ruff format`), plus `coder`'s optional `RequireVerification`,
  exist. Code Puppy 1.0 and a few demos make up the community Pax plugin
  ecosystem. `haiku.rag` is an unrelated third-party RAG capability by Yiorgis
  Gozadinos (`ggozad`), not a Pax plugin.

## Local implementation started

- Satyrn Agent branch `feat/agent-input-policy` at `7fcf5fe` adds
  `--no-context-files`, `--no-skills`, `--skill PATH`, and `--extension PATH`
  with project-relative validation and explicit capability extension loading.
  Model-free suite: 704 passed, 100% coverage, static gate passed.
- Satyrn Evals branch `feat/case-agent-inputs` at `3f45c05` adds case
  `inputs.extensions` and `inputs.skills`, validates and hashes declared paths,
  changes Pi and Satyrn Agent commands, records inputs in `agent-config.json`,
  and includes ADR 0012, a spec, user guide, plan, and tests. Full suite: 680
  passed, 21 skipped, 34 subtests; static gate and strict site build passed.
- User approved branch merge, grader repair first, and inclusion of the timeout
  cap fix and intervention telemetry before the n=2 preview.

## Filed issues

- Satyrn Evals `#100` Phase 2 grader repair, `#101` timeout/outcome causes and
  cleanup diagnostics, `#102` fixed-sample report across roots, `#103` guard
  and timeout metrics, `#104` explicit context and rules inputs.
- Satyrn Agent `#114` explicit input policy, `#115` guard execution tests,
  `#116` capability and intervention events, `#117` explicit rules loading,
  `#118` TMPDIR and workspace-absolute paths, `#119` headless Pax plugin
  configurations.
- ds4-py `#95` supported capability composition and discovery hooks.
- Satyrn Evals `#98` extended with arm and configuration identity scope.

## Follow-ups from the Phase 2 deep review

- Satyrn Evals timeout reporting: keep deadline timeouts distinct from sandbox
  failures and preserve cleanup diagnostics in `result.json`.
- Satyrn Evals model outcomes: separate mechanical validity from model parser
  errors and request-limit exits, or report both fixed-sample and valid-only
  rates.
- Satyrn Evals report: use the preregistered fixed-sample decision rule, label
  arms explicitly, and compare multiple run roots or store arms in one root.
- Satyrn Evals agent evidence: include effective agent arguments and input
  hashes in the command digest and public agent block; copy host-profile
  evidence after credential review.
- Satyrn Evals trace metrics: carry guard block/replace and timeout
  replacement events into public metrics.
- Localpowers scorecard: add arm, case hash, agent version, and host profile
  hash to entries and grouping before exporting A1 or n=2 entries.
- Satyrn Agent tests: add an execution-level test that proves a guard refusal
  reaches the scripted model and a timeout argument is replaced during a real
  tool call.
- Satyrn Agent composition: move from the `__dict__` hook and process-global
  context state to a supported capability extension seam when ds4-py exposes
  one; keep the temporary hook only when non-default inputs are needed.
- Harness/runtime friction: investigate `TMPDIR` propagation to child shells,
  leading-slash workspace paths, and trace session selection when an arm uses
  more than one session.
