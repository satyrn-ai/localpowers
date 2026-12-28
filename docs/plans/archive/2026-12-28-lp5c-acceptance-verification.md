# LP.5c Acceptance verification and completion enforcement implementation plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans or superpowers:subagent-driven-development to implement this plan task-by-task. Steps use checkbox (`- [x]`) syntax for tracking.

**Goal:** Add a default-off deterministic acceptance policy to Satyrn Agent eval arms, declare one public acceptance check in a new Satyrn Evals case variant, record gate events and outcomes, and run one preregistered comparison.

**Architecture:** The case owns the public acceptance file and command. Satyrn Agent composes Harness `RequireVerification` and `Goal` through the existing `apply_runtime_inputs` path. Satyrn Evals passes the case declaration as arm flags, maps new session events into the public trace and metrics, and classifies Goal exhaustion as a valid failed completion. The hidden grader stays the final oracle.

**Tech Stack:** Python 3.14, Satyrn Agent, Satyrn Evals, ds4-py, Pydantic AI Harness `RequireVerification` and `Goal`, Nono, pytest, Ruff, ty, prek, Zensical.

**Spec:** [LP.5c Acceptance verification and completion enforcement design](../../specs/2026-12-28-lp5c-acceptance-verification-design.md)

- Status: closed
- Date: 2026-12-28
- Cycle: LP.5c Acceptance verification and completion enforcement
- Approval: No implementation starts before human approval of the spec, the user documentation draft, and this plan.

## User documentation

The cycle changes user-facing evaluation behavior. The draft page is
[Acceptance verification](../../acceptance-verification.md). It is in the
`zensical.toml` navigation.

After implementation, update the page to match the exact flags, record fields,
metrics, and outcome behavior. Add the measured result only after the
preregistered block completes. Do not add a placeholder page.

## Global Constraints

- Use ASD-STE100 Simplified Technical English, Issue 9, Strict mode for Localpowers documents.
- Do not implement code or run trials during the design approval step.
- Keep the base case `agentclinic-workshop-01-complaints-board` and the confirmed Easy collection case `agentclinic-workshop-01-complaints-board-lpe-collection` byte-identical, including grader files and hashes.
- Do not expose hidden grader files to the agent sandbox.
- Keep the new policy default off. Default-off commands, records, and configuration hashes must not change.
- Do not stack the confirmed Easy collection prompt with the gate in the first experiment.
- Do not reuse a historical baseline under a changed case hash or agent policy.
- Keep raw telemetry and large trial output outside Git under the raw evidence rule.
- File no GitHub issues and do not push without user approval.
- Apply the Testing Value Gate before adding a test. Use direct commands for static records and docs.
- Use the local integration worktrees recorded in `PATHS.md`. Do not edit their source in this docs step.

## Review Focus

- An agent changes the acceptance file or writes weak self-written tests. The gate must fail the digest condition and must not accept self-tests as authoritative.
- The acceptance command hangs, writes large output, or cannot start. The gate must bound time and output, return a gap, and record the failure kind.
- Goal exhaustion exits with code 1. Satyrn Evals must record a valid failed completion, not an invalid infrastructure fault.
- A case lacks an acceptance declaration, or a Pi arm selects the gate. The commands must refuse before a trial starts and must not fall back.
- A background command or an edit after a check races with verification. `RequireVerification` must ignore background checks and mark earlier results stale after an edit.

## Tasks

### Task 1: Add the Satyrn Agent acceptance capability

**Files:**
- Create: `satyrn-agent/.worktrees/integration-agentclinic/src/satyrn_agent/capabilities/acceptance.py`
- Modify: `satyrn-agent/.worktrees/integration-agentclinic/src/satyrn_agent/capabilities/minimum_remediations.py`
- Modify: `satyrn-agent/.worktrees/integration-agentclinic/src/satyrn_agent/cli.py`
- Test: `satyrn-agent/.worktrees/integration-agentclinic/tests/e2e/model_free/test_acceptance.py`

**Interfaces:**
- Consumes: `RuntimeInputs`, `apply_runtime_inputs`, and `emit_runtime_evidence` in `minimum_remediations.py`.
- Produces: CLI flags `--require-verification`, `--acceptance-goal`, `--acceptance-file PATH`, `--acceptance-sha256 HEX`, and repeatable `--acceptance-command TOKEN`. The `RuntimeInputs` fields are `require_verification`, `acceptance_goal`, `acceptance_file`, `acceptance_sha256`, and `acceptance_command`.
- Produces session events: `verification_redirect`, `completion_unverified`, `acceptance_check`, `goal_accepted`, `goal_rejected`, and `goal_exhausted`.
- Produces constants: `ACCEPTANCE_CHECK_TIMEOUT_SECONDS = 60`, `VERIFICATION_MAX_ATTEMPTS = 2`, and `GOAL_OUTPUT_RETRIES = 2`.

- [x] **Step 1: Write model-free tests for flag validation and capability registration.**
  Tests cover a missing acceptance file, an outside-project path, an invalid digest, an empty command, and a command without `{python}`. Tests also cover the default-off path, the two capability ids, and the runtime configuration block only when a flag is on.
  Apply the Testing Value Gate: these tests cover validation, configuration identity, and registration behavior.

- [x] **Step 2: Write scripted-model tests for completion behavior.**
  Tests cover a passing acceptance command, a failing command, a timeout, a changed acceptance file, a Goal rejection followed by a pass, Goal exhaustion, and a `RequireVerification` redirect. Assert the event kinds and counts, the Agent output retry value of 2, and the default retry value when the goal is off.
  Use a small scripted agent and temporary workspace. Do not start live model inference.

- [x] **Step 3: Implement the acceptance capability.**
  Put the digest check, bounded command start, gap message, event emit helpers, and `acceptance_capabilities` in `acceptance.py`. Compose `RequireVerification` with the default verification command patterns and `max_attempts=2`. Compose `Goal(goal=..., verify=..., id="acceptance_goal")` when `acceptance_goal` is on. Resolve `{python}` with `sys.executable`. Cap captured output. Emit `verification_redirect` from a thin wrapper and `completion_unverified` through a `Hooks` listener for `CompletionUnverifiedEvent`.

- [x] **Step 4: Wire the policy into RuntimeInputs, apply_runtime_inputs, and CLI.**
  Append the capabilities in `apply_runtime_inputs`. Rebuild `components.agent` with `retries={"output": 2}` only when the goal is on. Add the policy block to `configuration_effective` only when a flag is on. Add the flags in `configure_parser` and `resolve_extension_config`. Reject a policy flag without an acceptance declaration.

- [x] **Step 5: Run the Satyrn Agent tests and quality gate.**
  Run the new test file and the full Satyrn Agent test suite in the integration worktree. Run the Satyrn Agent prek gate.
  Expected: all tests pass and the gate passes.

- [x] **Step 6: Commit in the Satyrn Agent integration worktree.**
  Commit only the capability, CLI, and test files with a focused message.

### Task 2: Add the Satyrn Evals case acceptance declaration and case variant

**Files:**
- Modify: `satyrn-evals/.worktrees/integration-agentclinic/src/satyrn_evals/cases/model.py`
- Modify: `satyrn-evals/.worktrees/integration-agentclinic/src/satyrn_evals/cases/loader.py`
- Modify: `satyrn-evals/.worktrees/integration-agentclinic/src/satyrn_evals/sandbox/agent.py`
- Modify: `satyrn-evals/.worktrees/integration-agentclinic/src/satyrn_evals/runtime/attempt.py`
- Create: `satyrn-evals/.worktrees/integration-agentclinic/cases/agentclinic-workshop-01-complaints-board-lp5c-acceptance/`
- Modify: `satyrn-evals/.worktrees/integration-agentclinic/cases/manifest.json`
- Modify: `satyrn-evals/.worktrees/integration-agentclinic/src/satyrn_evals/runtime/sandbox.py`
- Test: `satyrn-evals/.worktrees/integration-agentclinic/tests/cases/test_acceptance_inputs.py`

**Interfaces:**
- Consumes: `CaseSpec`, `InstructionInputs`, `PromptsInputs`, `LoadedCase`, `_input_digests`, and `AgentInputs`.
- Produces: `AcceptanceInputs` with `file: RelativePosixPath` and `command: tuple[AcceptanceToken, ...]`. `LoadedCase` fields `acceptance_file`, `acceptance_command`, and `acceptance_sha256`.
- Produces Satyrn Agent flags from the case declaration: `--acceptance-file`, `--acceptance-sha256`, and repeated `--acceptance-command`.

- [x] **Step 1: Write loader and digest tests.**
  Tests cover a valid declaration, a missing file, a file outside the workspace, an empty command, a command without `{python}`, a case hash change when the acceptance file changes, and the acceptance digest entry in `inputs_sha256`.
  Apply the Testing Value Gate: the tests cover validation, hashing, and command construction.

- [x] **Step 2: Add the acceptance model and loader fields.**
  Extend `Inputs` with optional `acceptance`. Extend both input models. Validate the file and command in the loader. Read the file bytes and compute the SHA-256 digest. Add the digest under `inputs_sha256` in `attempt.py`. Add the flags in `sandbox/agent.py` command builders for single prompts and prompt sequences.

- [x] **Step 3: Add the case variant and public acceptance check.**
  Copy the base case directory. Keep every existing file byte-identical except `case.yaml`, which adds the acceptance declaration. Add `workspace/acceptance/test_phase2_acceptance.py`. The check tests the public Phase 2 contract: `GET /complaints` returns 200, the heading and shared layout, one card per seeded complaint with name, text, and date, positional `Complaint`, a timezone-aware timestamp, the module-level `complaints` list with three to five items, and the exact seed text. Keep private grader helpers and internal check detail out of the file. Do not change `instruction.md`, the grader, or the baselines. Add one local-only manifest entry with suite `lp5c-acceptance`.

- [x] **Step 4: Qualify the case and prove the acceptance check.**
  Run `satyrn-evals qualify` for the new case and the base case. Run the acceptance command against the known-good baseline copy and the known-broken baseline copy in a temporary workspace. Expected: the known-good copy passes and the known-broken copy fails.
  Apply the Testing Value Gate: use the qualification command and a focused scripted check of the case declaration and digest, not a new test of static YAML text.

- [x] **Step 5: Run the Satyrn Evals tests and quality gate.**
  Run the new test file, the relevant case and attempt tests, and the full Satyrn Evals prek gate.
  Expected: all tests pass and the gate passes.

- [x] **Step 6: Commit in the Satyrn Evals integration worktree.**
  Commit the declaration, the case variant, the manifest entry, and tests with a focused message.

### Task 3: Add Satyrn Evals arm settings, trace events, metrics, and outcome handling

**Files:**
- Modify: `satyrn-evals/.worktrees/integration-agentclinic/src/satyrn_evals/runtime/config.py`
- Modify: `satyrn-evals/.worktrees/integration-agentclinic/src/satyrn_evals/cli.py`
- Modify: `satyrn-evals/.worktrees/integration-agentclinic/src/satyrn_evals/runtime/engine.py`
- Modify: `satyrn-evals/.worktrees/integration-agentclinic/src/satyrn_evals/runtime/sandbox.py`
- Modify: `satyrn-evals/.worktrees/integration-agentclinic/src/satyrn_evals/runtime/attempt.py`
- Modify: `satyrn-evals/.worktrees/integration-agentclinic/src/satyrn_evals/runtime/record.py`
- Modify: `satyrn-evals/.worktrees/integration-agentclinic/src/satyrn_evals/runtime/record.schema.json`
- Modify: `satyrn-evals/.worktrees/integration-agentclinic/src/satyrn_evals/runtime/trajectory.py`
- Modify: `satyrn-evals/.worktrees/integration-agentclinic/src/satyrn_evals/runtime/metrics.py`
- Modify: `satyrn-evals/.worktrees/integration-agentclinic/src/satyrn_evals/sandbox/satyrn_agent_trace.py`
- Test: `satyrn-evals/.worktrees/integration-agentclinic/tests/runtime/test_acceptance_verification.py`

**Interfaces:**
- Consumes: `EngineConfig`, `AgentInputs`, `RuntimeConfigurationBlock`, `RunMetrics`, `parse_trace`, and `write_satyrn_agent_trace`.
- Produces: Satyrn Evals flags `--require-verification` and `--acceptance-goal`. Engine config fields `require_verification` and `acceptance_goal`.
- Produces runtime block `acceptance_verification` with `require_verification`, `acceptance_goal`, `verification_max_attempts`, `goal_output_retries`, `acceptance_file`, `acceptance_sha256`, `acceptance_command_sha256`, and `acceptance_timeout_seconds`.
- Produces metrics fields `verification_redirects`, `completion_unverified`, `acceptance_checks`, `acceptance_check_failures`, `acceptance_check_timeouts`, `goal_accepts`, `goal_rejections`, and `goal_exhaustions`.
- Produces status rule: a trial with a `goal_exhausted` event and agent exit code 1 records `status: "failed"` and `mechanical_status: "valid"`.

- [x] **Step 1: Write CLI and refusal tests.**
  Tests cover Pi refusal for both flags, refusal for a case without an acceptance declaration, default-off command shape unchanged, and the command and input digest changes when the flags are on.
  Apply the Testing Value Gate: these tests cover public CLI behavior and configuration identity.

- [x] **Step 2: Write trace, metrics, and outcome tests.**
  Tests cover each new session event mapped to the public trace, metric counts, corrupt and missing trace states, the runtime block in `effective_sha256`, and a Goal exhaustion record that stays valid and failed. Also test that request-limit and cleanup faults keep invalid status.
  Apply the Testing Value Gate: these tests cover reusable parsing, classification, and failure handling.

- [x] **Step 3: Wire arm flags and configuration evidence.**
  Add the CLI flags in `cli.py` with Pi refusal. Pass them through `EngineConfig`, `Engine`, `AttemptSandbox`, `AgentInputs`, and `attempt.py`. Add the runtime block to `record.py` and write it only when a flag is on. Add the acceptance digest and command digest evidence. Regenerate `record.schema.json` with the repository command.

- [x] **Step 4: Map events and metrics.**
  Map the six new Satyrn Agent session events in `satyrn_agent_trace.py`. Add trajectory event classes in `trajectory.py`. Add counters and defaults in `metrics.py`, with `missing` for an absent trace and `0` for a measured trace with no event. Add the metrics fields to the public record schema.

- [x] **Step 5: Classify Goal exhaustion.**
  Read the new event state in the attempt outcome logic. Map `goal_exhausted` with agent exit code 1 to a valid failed completion with a completion reason. Keep request-limit, wall-limit, parser, cleanup, verifier, and engine faults separate.

- [x] **Step 6: Run tests and quality gate.**
  Run the new test file, the record schema check, and the full Satyrn Evals test suite and prek gate.
  Expected: all tests pass and the gate passes.

- [x] **Step 7: Commit in the Satyrn Evals integration worktree.**
  Commit the arm settings, trace, metrics, outcome handling, schema, and tests with a focused message.

### Task 4: Add Localpowers scorecard fields for acceptance evidence

**Files:**
- Modify: `src/localpowers/scorecard.py`
- Modify: `docs/scorecard.md` only through the scorecard render command.
- Test: `tests/test_scorecard.py`

**Interfaces:**
- Consumes: Public record `metrics` and `configuration.runtime.acceptance_verification`.
- Produces: Scorecard entry schema version 4 with the gate event and policy fields. Old entries keep null values.

- [x] **Step 1: Write scorecard mapping tests.**
  Cover a record with gate events, a record with a measured zero count, a record with no trace, and an old record without the block.
  Apply the Testing Value Gate: the test covers conversion and backward compatibility of the public evidence feed.

- [x] **Step 2: Update the entry schema and render path.**
  Add the new fields, keep old entries valid with null values, and render the new columns in the generated scorecard page. Render `docs/scorecard.md` with the documented command.

- [x] **Step 3: Run the Localpowers tests and quality gate.**
  Run `uv run --frozen pytest` and the read-only Localpowers files.
  Expected: tests and the gate pass.

- [x] **Step 4: Commit the Localpowers source and generated scorecard change.**
  Commit the scorecard source, tests, and regenerated page separately from the design records.

### Task 5: Finalize documentation and preregistration

**Files:**
- Modify: `docs/acceptance-verification.md`
- Modify: `docs/research/2026-12-28-lp5c-acceptance-verification-preregistration.md`
- Modify: `PATHS.md` only if an integration commit pin changes.
- Modify: `docs/glossary.md` only if implementation resolves a new term.
- Modify: `docs/lessons/README.md` only after a measured result exists.

**Interfaces:** None.

- [x] **Step 1: Update the user page to match the implementation.**
  Replace draft labels with the exact flags, record fields, metrics, and outcome behavior. State that no measured result exists before the run.

- [x] **Step 2: Fill the preregistration before slot 1.**
  Add the new case hash, Satyrn Evals commit, Satyrn Agent commit, ds4-py commit, host profile, model profile, command digests, input digests, and acceptance file digest. Commit the final preregistration before the first counted trial.

- [x] **Step 3: Make sure that the docs pass.**
  Run the complete Localpowers quality gate, `uv run --frozen pytest`, and `uv run --frozen zensical build --strict --clean`.
  Expected: all pass. Use direct verification for static documentation under the Testing Value Gate.

- [x] **Step 4: Commit the docs and preregistration.**
  Commit the documentation update and final preregistration locally.

### Task 6: Run the preregistered experiment

**Files:**
- Create outside Git: raw root `localpowers-evidence/lp5c-acceptance-n8` from `~/projects/satyrn`.
- Create outside Git: preflight logs and slot logs under `localpowers-evidence/lp5c-acceptance-n8-preflight`.
- Create: `docs/research/2026-12-28-lp5c-acceptance-verification-results.md` after the block.

**Interfaces:** None.

- [x] **Step 1: Complete the pre-run checklist.**
  Record repository pins, case hashes, manifest entry, acceptance file digest, command digests, input digests, profiles, weights digest, and clean worktree state.
  Run `satyrn-evals qualify` for the base case and the new case. Run the acceptance command against known-good and known-broken baselines.

- [x] **Step 2: Run all 24 slots in the fixed preregistered order.**
  Use one slot at a time with `--runs 1`. Write per-slot logs before the next slot. Do not stop for an interim outcome. Stop only on a configured halt rule.
  This step needs explicit user approval after the design step.

- [x] **Step 3: Compute the preregistered measures and write the results record.**
  Report fixed-sample and valid-only pass counts, false completion, gate false accept, check rates, gate events, acceptance check results, cost, invalids, and missing records. Apply the preregistered decision rule. Do not pool with earlier blocks.

- [x] **Step 4: Run the evidence index.**
  Run `satyrn-evals evidence-index` on the raw root after the last slot. Record the manifest path and SHA-256 in the results record. Keep raw evidence outside Git.

- [x] **Step 5: Commit the results record and sanitized evidence.**
  Commit only the results record and selected sanitized excerpts. Do not commit raw telemetry or full prompts.

### Task 7: Close the cycle

**Files:**
- Modify: `docs/acceptance-verification.md`
- Modify: `docs/lessons/easy/` or create a lesson page if the result supports one.
- Modify: `ROADMAP.md`
- Modify: `docs/plans/2026-12-28-lp5c-acceptance-verification.md`
- Move: this plan to `docs/plans/archive/` with `- Status: closed` or `- Status: superseded` and a `## Result` section.
- Update: `docs/plans/README.md`.

**Interfaces:** None.

- [x] **Step 1: Update user documentation with the measured result and limits.**
  Keep the page in ASD-STE100 Strict. State the sample size, case, model, host, and limits.

- [x] **Step 2: Update the roadmap and plan result.**
  Record the cycle result, the remaining follow-ups, and any proposed split of the combined gate arm.

- [x] **Step 3: Run the complete quality gate, tests, and strict site build.**
  Expected: all pass.

- [x] **Step 4: Commit the closure records locally.**
  Do not push and do not file GitHub issues.


## Result

LP.5c is implemented and the preregistered n=8 block is complete. Satyrn Agent
`63427f7` adds the default-off acceptance verification gate with Harness
`RequireVerification` and `Goal`, bounded time and retries, digest checks, and
the six gate events. Satyrn Evals `82db4d9` adds the case acceptance
declaration, arm flags, runtime policy block, trace mapping, metrics, and valid
failed Goal-exhaustion outcome. The local-only acceptance case is Satyrn Evals
`599f145`. Both worktrees stay at the integration branch, with the support and
case commits separate. The base case and confirmed Easy collection case are
unchanged.

The 24 fixed-order slots all wrote `result.json`; no record is missing; all 24
configuration checks pass. Arm C had 5/8 fixed-sample valid passes against arm
B 2/8 and arm A 2/8, and 1 false completion against B 3 and A 5. Arm C has one
`verification_redirect`, seven accepted acceptance checks, no Goal rejections
or exhaustions, and one gate false accept. The preregistered decision rule
returns a positive result because the gate event condition is met by that one
redirect. The result keeps the limits: Goal never rejected an output, the gate
false accept came from a `models/` package that shadowed `models.py`, and the
cost medians are mixed. The full record is in
[the LP.5c results](../../research/2026-12-28-lp5c-acceptance-verification-results.md).

A preflight identity transcription error caused a false halt after slot 1.
Slot 1 stayed in the sample. The erratum is in the preregistration and results
record. Future preflight identity files must be generated automatically from
qualified case manifests and loaded case data, not hand-entered.
