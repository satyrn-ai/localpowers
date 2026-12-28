# LP.5c Acceptance verification and completion enforcement design

- Status: implemented
- Date: 2026-12-28
- Cycle: LP.5c Acceptance verification and completion enforcement
- Related records: `ROADMAP.md`, [LP.5c plan](../plans/archive/2026-12-28-lp5c-acceptance-verification.md), [preregistration](../research/2026-12-28-lp5c-acceptance-verification-preregistration.md), [LP.5c results](../research/2026-12-28-lp5c-acceptance-verification-results.md), [LPE Easy collection lesson](../lessons/easy/lpe-easy-collection.md), [Easy deep analysis](../research/2026-12-28-lpe-easy-deep-analysis.md), [case agent inputs backlog](../research/2026-12-27-case-agent-inputs-backlog.md), and [effective configuration design](2026-12-27-lp5b-effective-configuration-evidence-design.md).

## Purpose

A hidden grader is the final authority for a trial. The agent cannot see the grader, and the grader decides the result only after the agent stops. The agent can stop after it writes weak self-written tests, or after it edits code with no new test result. The harness cannot then tell the model that its code has an unmet requirement before the model ends its turn.

This cycle adds authoritative acceptance verification and bounded completion enforcement to Satyrn Agent eval arms. It uses the Pydantic AI Harness `RequireVerification` and `Goal` capabilities. It records the effective settings and the events that show whether the requirement acted.

False completion is a trial where the agent ends with exit code 0 while the hidden grader finds one or more failed checks. The cycle measures false completion, check quality, and budget cost.

## Scope

In scope:

- One default-off Satyrn Agent eval policy that composes Harness `RequireVerification` and `Goal`.
- One case-owned declaration for an authoritative public acceptance check and one declared case variant for AgentClinic Phase 2.
- Satyrn Evals arm settings, configuration identity, public record metrics, and mechanical outcome handling for the policy.
- A preregistered comparison on the Phase 2 case with failure, quality, and budget evidence.
- User documentation for the declaration, the policy flags, the trust boundary, and the evidence.

Out of scope:

- Exposing the hidden grader or its files to the agent sandbox.
- Changing the base case `agentclinic-workshop-01-complaints-board` or the confirmed Easy collection case `agentclinic-workshop-01-complaints-board-lpe-collection`.
- Changing any grader file, baseline, or case hash of the base case or the collection case.
- A new model, host profile, or hardware target.
- Loop recovery, tool budgets, wrap-up limits, and compaction tuning. LP.5d owns those mechanisms.
- Pi support for the new policy. Pi refuses the new options in this cycle.
- A general claim about Easy work, other cases, other models, or other hosts.

## Starting-line evidence

The confirmed Easy collection result is the current Easy starting line for Phase 2. In the n=8 confirmation block, the collection arm had 6 of 8 fixed-sample valid passes against control 2 of 8. All eight collection slots passed all 13 checks, including two slots that hit the 200-request limit. The collection arm had zero check failures in the n=8 block.

The historical fresh plain controls on the base case had 2 of 22 valid passes, 3 of 22 mechanical invalids, and many failed checks. The plain base case therefore has headroom for false completion and check-quality failures. The confirmed Easy collection case has no observed false completion in n=8, and its check score is already 100% across all records.

This spec recommends the plain base case, with a shared public acceptance case variant, as the experiment starting point. The confirmed Easy collection case stays unchanged as the Easy starting line for a later combination experiment. Approval can select the other option in the open decisions section.

## Investigation: what exists today and what must be implemented

### Available in the current stack

- Pydantic AI Harness `RequireVerification` and `Goal` are in the installed `pydantic-ai-harness` package at revision `396e93f27`. The installed package exposes both classes.
- `RequireVerification` tracks successful file edits and shell edit commands. It records foreground verification commands that match `verification_commands`. It sends the run back when an edit has no passing verification result, up to `max_attempts`. It emits `CompletionUnverifiedEvent` after the final attempt. The default command patterns cover `pytest`, `mypy`, `pyright`, `basedpyright`, `ty check`, and `ruff`. They do not cover `pyrefly`, and they treat the Phase 1-only `pytest tests` command as verification.
- `RequireVerification` reads tool kinds for `write_file` and `edit_file`, and it reads shell tool metadata for commands. The native ds4-py tool profile uses `DS4FileSystem`, which extends the Harness `FileSystem`, and the Harness `Shell`. The Pi tool profile replaces the `bash` metadata, so it needs an adapter.
- `Goal` adds a goal instruction and calls a caller-defined async verifier on a final output. A rejection returns a gap and raises `ModelRetry`, which lets the model continue with tools. It uses the Agent output retry budget. The default output retry budget is 1. Goal exhaustion raises `UnexpectedModelBehavior` instead of returning an unverified answer. The `Goal` verifier can start a trusted command and examine the workspace.
- Satyrn Agent has one capability composition path in `apply_runtime_inputs` in `capabilities/minimum_remediations.py`. The ds4-py worktree exposes the `CapabilityAgentExtension.compose_capabilities` seam. The installed ds4-py public pin `fb813a8` lacks that seam, and Satyrn Agent keeps a fallback hook with the same behavior. Both paths use `RuntimeInputs` and `apply_runtime_inputs`.
- Satyrn Agent already emits `configuration_effective`, `capability_registered`, `guardrail_block`, `guardrail_replace`, `completion_check`, and `completion_followup` session events. Satyrn Evals maps the events into public trace metrics and configuration records.
- Satyrn Evals case inputs support `extensions`, `skills`, and `system_prefix`. The loader validates and hashes those inputs. The case hash covers case file bytes, so any new acceptance file changes the case hash.
- Satyrn Evals has an explicit `--arm` label, effective configuration hashing, record schema version 5, scorecard schema version 3, hidden grader isolation, and layout reporting.
- A case extension can load one Python file below the workspace that returns capabilities. This is not enough for authoritative acceptance for LP.5c because the extension file sits in the agent-writable workspace and has no protected completion evidence.

### Missing and required

- No Satyrn Agent policy flag or runtime input for `RequireVerification` or `Goal`.
- No Satyrn Agent acceptance capability that verifies the declared check file digest, starts the declared acceptance command with a timeout, emits accept and reject events, and restores a fresh capability per run.
- No explicit Goal output retry setting in the Satyrn Agent Agent construction. The default budget of 1 is not enough for a bounded two-rejection completion gate.
- No Satyrn Agent events for verification redirects, unverified endings, acceptance command results, or Goal acceptance and rejection. The Harness capabilities emit tracer spans and one Hooks event, not the Satyrn Agent session event kinds that Satyrn Evals records.
- No Satyrn Evals case input for an acceptance check path and command. No loader validation, input digest, or case variant.
- No Satyrn Evals arm flags for the policy. No runtime configuration block, capability ids, trace mapping, metrics, record schema fields, or scorecard fields.
- No completion outcome classification. A Goal rejection exhaustion currently exits with code 1 and becomes `agent_failed` with `mechanical_status: invalid`. A rejected completion is a model outcome, not an infrastructure fault.
- No preregistered experiment, raw evidence root, or results record.

## Brainstorm and design decisions

Three approaches were considered.

| Approach | Trade-off | Decision |
| --- | --- | --- |
| Load a case workspace extension that adds `RequireVerification` and `Goal` | Uses existing case `inputs.extensions`. The extension file is agent-writable and visible, and the harness cannot prove which gate acted. Weak evidence and a weak trust boundary. | Rejected. |
| Use the hidden grader as the live completion verifier | Gives strong authority. It requires grader files or a check service inside the agent sandbox. This weakens verifier isolation and is much larger than one cycle. | Rejected for LP.5c. |
| Case-owned public acceptance check plus default-off Satyrn Agent policy built on Harness `RequireVerification` and `Goal` | Keeps the hidden grader as the final oracle. A case variant makes the public check explicit. The arm holds only enforcement settings. The harness records command results and gate events. | Selected. |

The selected design has these parts.

1. Case and arm separation. The case declaration owns the authoritative acceptance command, the acceptance file paths, and their content digests. The case hash covers the acceptance files. The arm owns the enforcement flags. A case change changes task materials and the case hash. An arm change changes the policy flags and the effective configuration hash.

2. One authoritative public check. The acceptance check tests the public contract through the application interface and model module. The hidden grader stays separate and remains the oracle. Self-written tests under workspace `tests/` and the Phase 1-only `pytest tests` command are not authoritative for completion. The acceptance check is public by design, and the case variant makes its presence explicit.

3. Tamper protection. Satyrn Evals computes the acceptance file digest from the approved case bytes and passes the digest to Satyrn Agent. The capability recomputes the digest before it accepts a completion and before it starts the check. A changed acceptance file fails the completion gate. An agent can restore the approved file bytes, and restored bytes pass.

4. Harness `RequireVerification` for edit and check discipline. The capability composes `RequireVerification` with the default verification command patterns, so the agent can meet it with tests, lint, or type tests. The capability emits a `verification_redirect` event for each redirect. It emits a `completion_unverified` event when the run ends unverified. `max_attempts` is fixed at 2 and recorded in the configuration.

5. Harness `Goal` for completion enforcement. The capability composes `Goal` with a verifier that starts the declared acceptance command after the final output. The verifier returns `None` when the check exits 0 inside its time limit and the file digest matches. It returns a nonempty gap when the check fails, times out, cannot start, or the digest differs. The verifier emits an acceptance event with the exit code, timeout state, digest state, and duration. The Agent output retry budget is fixed at 2 when the gate is on. Each rejection emits a `goal_rejected` event, and each accepted final output emits a `goal_accepted` event. Exhaustion emits `goal_exhausted`.

6. Bounded time and loops. The acceptance command has a 60-second time limit and bounded output. The existing 200-request limit and 1200-second agent wall limit stay in force. An edit makes earlier verification results stale. A background shell command does not count as verification. The gate does not add its own unbounded loop.

7. Outcome and evidence. Satyrn Evals maps the new events into the public trace and metrics. It records the policy in `configuration.runtime` and adds it to `effective_sha256`. It adds capability ids for the new capabilities. A completion gate exhaustion becomes a valid failed outcome with a completion rejection reason, not an invalid agent fault. Request-limit, wall-limit, proxy, cleanup, and grader faults keep their current handling. Fixed-sample and valid-only rates are reported side by side.

8. No credit without an event. A gate or guard earns no credit unless its event count is greater than zero and its capability is registered. A trial with zero gate events is mechanism absence, not evidence of gate effect.

## Public behavior and trust boundaries

### Case declaration

A case can declare one acceptance check under `inputs.acceptance`. The declaration names one check file path below the workspace and one command token list. The command uses `{python}` for the trusted interpreter path. The loader rejects a missing file, a path outside the case, an empty command, and a command without `{python}`. The case hash includes the acceptance file bytes and the declaration. Input digests include the acceptance file digest.

The new case variant copies the base Phase 2 case and adds the acceptance file and declaration. It does not change the base case, the collection case, the instruction, the grader, or the baselines. Its instruction stays byte-identical to the base case instruction. The public acceptance file is visible in the workspace. The hidden grader files stay outside the agent sandbox.

### Authoritative check

Only the declared acceptance command decides completion acceptance. The model can write and start its own tests. Those tests help the model, but they do not satisfy the completion gate as acceptance. The Phase 1-only `pytest tests` command can satisfy `RequireVerification` because that capability measures verification discipline, not contract quality. `Goal` independently starts the declared acceptance command, so weak tests cannot make the final output accepted.

The hidden grader remains the final oracle. A `goal_accepted` event does not make a trial pass. The grader can still fail a trial that the gate accepted. That case is a gate false accept if the grader finds a failed check.

### Completion accepted or rejected

The completion gate accepts an output only when the acceptance check passes after the last edit, the acceptance file digest matches the declared digest, and the run stays inside the retry and time limits. A rejection returns a concise gap to the model. The gap names the failed check summary or the timeout or the digest condition, not private grader content.

When the output retry budget is exhausted, Satyrn Agent ends with a recorded `goal_exhausted` event. Satyrn Evals records the trial as a valid failed completion with the rejection reason. This keeps a model that cannot satisfy the acceptance check in the valid failure denominator. A request limit or wall limit still records an invalid trial under the current H1 rules. Results report both fixed-sample and valid-only denominators.

### Trust and isolation

The agent sandbox reads and writes only its workspace, scratch, runtime state, toolchains, and model file as the current profile permits. The verifier sandbox keeps the hidden grader outside the agent sandbox. The acceptance check runs inside the agent sandbox because the workspace is there. The check file is public and hash-pinned, and the hidden grader is not visible to the agent or the gate. The gate cannot change grader files or the trial result.

## Starting line and arms

Recommended experiment design:

| Field | Arm A: base control | Arm B: acceptance control | Arm C: acceptance gate |
| --- | --- | --- | --- |
| Arm label | `LP5c base control` | `LP5c acceptance control` | `LP5c acceptance gate` |
| Case | `agentclinic-workshop-01-complaints-board` | `agentclinic-workshop-01-complaints-board-lp5c-acceptance` | `agentclinic-workshop-01-complaints-board-lp5c-acceptance` |
| Gate policy | Off | Off | `--require-verification --acceptance-goal` |
| Prompt | Base instruction | Base instruction | Base instruction |
| Authoritative check | None | Public acceptance check present, no gate | Public acceptance check enforced by the gate |

Arm B and arm C hold the case, prompt, model, host, tools, budgets, and sampling constant. Only the arm policy differs. This isolates the deterministic requirement from persuasion and from the public-check case change. Arm A is the plain reference for the public acceptance check case change.

The confirmed Easy collection case is not in this first block. Its all-record check score is already 13 of 13 in all eight confirmation slots, and it has zero observed false completion. The plain base case has headroom for failed checks and false completion. A later cycle can test the gate on the confirmed Easy starting line after this cycle shows whether the gate acts and lowers false completion.

No arm adds Easy prompt language, a `system_prefix`, a skill, an extension, a guardrail, a completion follow-up rule, a tool allowlist, a compaction override, or a model profile application.

## Measurements and preregistration outline

The exact preregistration draft is in [the LP.5c preregistration draft](../research/2026-12-28-lp5c-acceptance-verification-preregistration.md). The plan uses these measures.

Primary measures for each arm:

1. Fixed-sample valid pass count out of 8 slots.
2. False completion count out of 8 slots: agent exit code 0 and one or more failed hidden grader checks.
3. Gate false accept count: `goal_accepted` event and one or more failed hidden grader checks.
4. Valid-only pass count with `n_valid` and `n_invalid` beside it.

Secondary measures:

- Valid-only and all-record check rates, per-check failure counts, and check scores.
- Acceptance check starts, passes, failures, timeouts, duration, and digest failures.
- `verification_redirects`, `completion_unverified`, `goal_accepts`, `goal_rejections`, `goal_exhaustions`, and capability ids.
- Turns, request proxy, tool calls, tool errors, input tokens, output tokens, total tokens, compactions, and wall seconds. Report medians and ranges over all records and valid records.
- Invalid and missing-record counts with causes. Request-limit, wall-limit, parser, cleanup, and infrastructure faults stay separate.
- Configuration tests for case hash, command digest, input digest, effective configuration hash, policy runtime block, capability ids, and acceptance file digest.

The block reports fixed-sample and valid-only rates side by side. Invalid slots and missing records stay in the fixed denominator and are never replaced. The block makes no significance claim and no general Easy claim.

## Non-goals and risks

| Risk | Effect | Control |
| --- | --- | --- |
| Acceptance check is coupled to test details | A correct implementation can fail on a non-contract detail. | Write checks against the public contract and keep private grader details out. Prove the checks on the known-good and known-broken baselines. Review the check text before the run. |
| Gate never fires | An unused gate can cause a null result. | Record redirect, reject, unverified, accept, and exhaustion events. Give no gate credit when the event count is zero. |
| Guard or gate counted without action | A gate can look effective with zero interventions. | Apply the no-credit rule to the public record and scorecard. |
| Budget blow-up | Redirects and repeated acceptance commands add turns, tokens, and wall time. | Use a 60-second check time limit, two verification attempts, two output retries, and the current request and wall limits. Report cost beside every gain. |
| Prompt stacking | Gate instructions plus Easy persuasion can hide which factor acted. | Hold the prompt and case constant between arm B and arm C. Do not use the Easy collection prompt in this block. |
| Public check changes difficulty | The model can read and satisfy the public check. | Compare arm B with arm A for the public-check effect. Compare arm C with arm B for the gate effect. |
| Acceptance file tamper | The model can weaken the public check. | Recompute the approved digest before the check and before acceptance. Fail the gate on a digest mismatch. |
| Completion rejection marked invalid | Gate exhaustion leaves the valid denominator. | Record `goal_exhausted` as a valid failed completion. Keep infrastructure and request-limit faults separate. |
| False completion remains after gate accept | The gate can accept code that the hidden grader rejects. | Report gate false accepts separately and keep the hidden grader as the oracle. |
| Request-limit loops hide quality | Two Easy collection invalids passed all checks. | Report fixed-sample and valid-only rates and keep the invalids in the fixed denominator. |

## Open decisions for human approval

1. Starting line. The recommendation is the plain base case with a shared public acceptance case variant. The alternative is the confirmed Easy collection case. If the human selects the collection case, the cycle must add an acceptance case variant of the collection case and disclose the low headroom for false completion.
2. Arm split. The recommendation uses one gate arm with both `RequireVerification` and `Goal`. The alternative has separate arms for `RequireVerification` only and `Goal` only. The combined arm keeps the block at 24 slots and uses separate events to show which mechanism acted.
3. Acceptance check form. The recommendation uses a public acceptance check file in a declared case variant with a pinned digest. A hidden live acceptance service is a later design and needs a separate trust review.
4. Retry limits. The recommendation uses two `RequireVerification` attempts and two `Goal` output retries. Each acceptance check has a 60-second limit. Change these values only before preregistration.
5. Case publication state. The new acceptance case variant can start as a local-only manifest entry, like the LPE collection case. Publication follows a separate review.

## Acceptance for the implementation cycle

- The base case, the confirmed Easy collection case, and their grader files stay byte-identical.
- A new acceptance case variant loads, qualifies, and has a stable case hash.
- A case without an acceptance declaration refuses the gate flags.
- Pi refuses the gate flags.
- A gate arm emits configuration, capability, verification redirect, unverified ending, acceptance command, Goal accept, Goal reject, and Goal exhaustion events where the conditions occur.
- A modified acceptance file does not pass the gate.
- A Goal rejection exhaustion records a valid failed completion, not an infrastructure fault.
- Public records and scorecards separate arms, case hashes, commands, input digests, runtime settings, capability ids, and gate events.
- The Localpowers quality gate, unit tests, and strict site build pass.
- The preregistration is committed before slot 1. The results record reports failure, quality, and budget measures with fixed-sample and valid-only denominators.
