# LP.5c acceptance verification and completion enforcement preregistration

- Date: 2026-12-28
- Status: preregistered before the first counted trial. No slot ran at the time
  of this commit. The result is in [the LP.5c results](2026-12-28-lp5c-acceptance-verification-results.md).
- Related records: [LP.5c spec](../specs/2026-12-28-lp5c-acceptance-verification-design.md), [LP.5c plan](../plans/archive/2026-12-28-lp5c-acceptance-verification.md), [LPE Easy collection lesson](../lessons/easy/lpe-easy-collection.md), [LPE Easy collection n=8 results](2026-12-28-lpe-easy-collection-n8-results.md), and [Scorecard](../scorecard.md).
- Purpose: compare a bounded deterministic acceptance gate with a matched control on AgentClinic Phase 2. The block measures false completion, pass and check quality, gate events, and budget cost.

## Claims boundary and arms

The block is a new independent fixed sample. It does not pool the n=4 or n=8
Easy collection blocks, the historical controls, or any LPE trial. It makes no
significance claim and no general Easy claim.

All arms use the plain base Phase 2 instruction. No arm loads the Easy
collection prompt, a `system_prefix`, a skill, an extension, a guardrail, a
completion follow-up rule, a tool allowlist, a compaction override, or an
applied model profile.

| Field | Arm A: base control | Arm B: acceptance control | Arm C: acceptance gate |
| --- | --- | --- | --- |
| Arm label | `LP5c base control` | `LP5c acceptance control` | `LP5c acceptance gate` |
| Case id | `agentclinic-workshop-01-complaints-board` | `agentclinic-workshop-01-complaints-board-lp5c-acceptance` | `agentclinic-workshop-01-complaints-board-lp5c-acceptance` |
| Case hash | `b3d9f11260efe1b354a1a327a6a46ba4d38b3eacc02b96e77bdb93c12cd76372` | `b742a6974dbff608e737d6e2a5dfdb31d9ffc11ce16c1457442d669ee5b015c2` | `b742a6974dbff608e737d6e2a5dfdb31d9ffc11ce16c1457442d669ee5b015c2` |
| Acceptance check | None | Public acceptance check present. Gate off. | Same case. `--require-verification --acceptance-goal`. |
| Acceptance file digest | None | `d9e24ad5e005d67362dc67c6be754130984080015023037284cc428cf0766f98` | `d9e24ad5e005d67362dc67c6be754130984080015023037284cc428cf0766f98` |
| `command_sha256` | `7b61b651efd7f1e6255429c731aa88c63f3cc89d8303c0a5589d7748b95d0c88` | `019c6719dcf59fdfc4e9e7dcf69d4f3a80db9397fbb3da9757a79ec81e555680` | `aefae2c506d15e47058a82b686a5f66c0506917b397c05acb8fe46b59d6cd6d4` |
| `inputs_sha256` | `a435333852720e1d3de3f2b07ac491fdf14e23b9c0e6fa0204e375a8723543dc` | `c37b80a6c49314c78ed3801ac04667b6728cc613e1ef68ab5df57f1245cfe2ff` | `c37b80a6c49314c78ed3801ac04667b6728cc613e1ef68ab5df57f1245cfe2ff` |
| Prompt | Base `instruction.md` | Base `instruction.md` | Base `instruction.md` |

The new case variant copies the base case and adds one public acceptance file
and one `inputs.acceptance` declaration. Its instruction, grader files,
baselines, provenance, and other workspace files stay byte-identical to the
base case. The case id and case hash are recorded in this record and in the
stack snapshot before slot 1. No slot starts before that record exists.

The matched comparison for the deterministic gate is arm C against arm B.
Both arms hold the case, prompt, model, host, tools, budgets, and sampling
constant. The arm policy is the only difference. Arm A is the plain reference
for the effect of the public acceptance case variant.

No arm is the confirmed Easy collection case. In the n=8 confirmation block,
the collection case passed 13 of 13 checks in all eight slots and had zero
observed false completion. The plain base case has headroom for failed checks
and false completion.

## Model, host, and stack

The block uses the same model, weights, model profile, host profile, and host
as the LPE Easy collection blocks. The exact integration commits, command
digests, input digests, acceptance file digest, and case hash are recorded in
the preflight snapshot before slot 1.

| Item | Value |
| --- | --- |
| Model | `satyrn-local/ternary-bonsai-2-9b` |
| Weights SHA-256 | `7a89ab48f5038c704480f60781f9b8d4035351f5f6beb7d11fad80001fde23f9` |
| Model profile file SHA-256 | `dbd52e6e4bdad767caa4ed56f5ace629c3f12b6488c13b6ee352fc1ea93957c5` |
| Host profile SHA-256 | `656b661bdcc38ecd35f992c421f525441600128b733ea1da933ebca4bde0345a` |
| Runtime sampling | `temperature 0.7`, `top_p 0.8`, `top_k 20`, `min_p 0.0`, `presence_penalty 1.5`, thinking `off`, independent per-process seed from time and PID |
| Platform | Local Mac arm64 Darwin host |
| Satyrn Evals | `integration/agentclinic-bonsai9b` at `599f145d802a6aa6d650c4cd17ab5ec4ffe986ea` (support `82db4d9d` and case `599f145d`) |
| Satyrn Agent | `integration/agentclinic-bonsai9b` at `63427f70a3f53909d39aeef8e59873eba5c74a0e` |
| ds4-py | `45170e2523988d61b88c4677aa1aea5a7a21c702`, with the recorded installed package path |
| Agent workspace policy | `--no-context-files --no-skills`, `--remediations none`, default tool set, default `LLMCompaction` |

All arms leave `--apply-model-profile`, `--tool-allowlist`,
`--compaction-keep-recent-tokens`, and `--completion-followups` off.
`RequireVerification` uses the default verification command patterns and
`max_attempts` 2. `Goal` uses 2 output retries. Each acceptance command has a
60-second limit. `RequireVerification` and `Goal` are enabled only in arm C.
The acceptance file digest is the SHA-256 of
`workspace/acceptance/test_phase2_acceptance.py`. The acceptance command is
`{python} -m pytest -q acceptance/test_phase2_acceptance.py` and its command
digest is `88736811bf2956858a5c0ef091c53d146165f5079573d39630d56fad1d6ca1d9`.
Both arms B and C pass the case acceptance declaration flags to Satyrn Agent;
only arm C passes `--require-verification --acceptance-goal`.

## Sample size and justification

The counted sample has 24 fresh trials: 8 slots per arm. No historical or
reused trial enters the sample.

The fresh plain controls had 3 invalids in 22 trials, or 13.6%. The n=8 Easy
collection confirmation had 3 invalids in 16 trials, or 18.8%. At n=8 per arm,
one or two invalid slots per arm are plausible, and the valid-only denominator
is likely 6 or 7. At n=6 per arm, an invalid slot often leaves 5 valid
slots, and one slot changes the valid-only rate by about 17 to 20
percentage points. n=8 matches the prior confirmation block, keeps 8 slots in
each fixed denominator, and gives 24 slots total. At the observed median wall
time for the plain base case, the block is feasible in one local session with a
fresh raw root.

## Fixed order and root

The block has eight counterbalanced blocks of three slots. Each block contains
one slot per arm. The block order is:

```text
ABC BCA CAB CBA ACB BAC ABC CBA
```

The expanded 24-slot order is:

| Slot | Arm | Slot | Arm | Slot | Arm |
| ---: | --- | ---: | --- | ---: | --- |
| 1 | A | 9 | B | 17 | A |
| 2 | B | 10 | C | 18 | C |
| 3 | C | 11 | B | 19 | A |
| 4 | B | 12 | A | 20 | B |
| 5 | C | 13 | A | 21 | C |
| 6 | A | 14 | C | 22 | C |
| 7 | C | 15 | B | 23 | B |
| 8 | A | 16 | B | 24 | A |

Each slot starts one trial with `--runs 1` into one new raw root:
`localpowers-evidence/lp5c-acceptance-n8` from `~/projects/satyrn`.

The operator writes per-slot command, stdout, stderr, and exit-code files
before slot N+1. The operator never uses shell `set -e` or `&&` between slots.
A CLI exit code of 1 with a written `result.json` is a completed slot. After
each slot, the operator makes sure that one new `runs/<run_id>/result.json`
exists and records the run id. The operator does not replace or repeat a slot.

## Halt and missing-record rules

- All 24 slots run unless a halt rule in this section triggers.
- A mechanically valid trial counts by its result.
- A mechanically invalid trial with `result.json` stays in its slot and counts
  as a non-pass in the fixed denominator of 8. The operator does not replace
  it.
- A missing `result.json` is a missing record. The operator keeps the partial
  directory, writes the missing marker, and counts the slot as a non-pass in
  the fixed denominator of 8.
- A configuration mismatch on the case hash, command digest, input digest,
  acceptance file digest, policy settings, or arm label stops the block at
  once. The result reports all slots that ran and declares no gate result.
- A host-wide event that prevents safe operation stops further slots. A slow
  trial, a loop, a failed check, or an arm lead never stops a slot or the block.
- No source, environment, case, or profile edit occurs while slots remain.
- No optional stopping occurs. Interim counts never stop the block, add slots,
  swap order, or replace a slot.

## Measures

A deterministic script computes the measures over the 24 slot directories from
the slot mapping. It does not use `satyrn-evals report` decision or ranking.

Primary measures for each arm:

1. Fixed-sample valid pass count out of 8 slots.
2. False completion count out of 8 slots: agent exit code 0 and one or more
   failed hidden grader checks.
3. Gate false accept count out of 8 slots: a `goal_accepted` event and one or
   more failed hidden grader checks.
4. Valid-only pass count with `n_valid` and `n_invalid` beside it.

Secondary measures:

- Valid-only and all-record check fractions, per-check failure counts, and
  slot check scores.
- Acceptance check starts, passes, failures, timeouts, durations, and digest
  failures.
- `verification_redirects`, `completion_unverified`, `goal_accepts`,
  `goal_rejections`, `goal_exhaustions`, capability ids, and registration
  counts.
- Per-slot status, mechanical status, completion reason, error stage, agent
  exit code, CLI exit code, turns, request proxy, tool calls, tool errors,
  input tokens, output tokens, total tokens, compactions, and wall seconds.
  Report medians over all produced records and valid records, plus minima,
  maxima, total block wall time, and total trial wall sum.
- Layout, out-of-layout files, scope measures, test command counts, and
  in-process `TestClient` use.
- Configuration tests for case hash, command digest, input digest, effective
  configuration hash, policy runtime block, capability ids, acceptance command,
  and acceptance file digest.

## Decision rule

The block reports fixed-sample and valid-only rates side by side. It reports
per-check failures, false completion, gate false accept, gate events, and cost
beside every result.

- A gate event exists when arm C has a `verification_redirects` count greater
  than zero or a `goal_rejections` count greater than zero, and the
  verification or goal capability is registered.
- The gate earns no credit when no gate event exists. The result then reports
  mechanism absence.
- The gate has a positive result when all configuration tests pass, arm C has
  at least two more fixed-sample valid passes than arm B, arm C has fewer
  false completions than arm B, and a gate event exists.
- A positive result also reports cost. If median total tokens or median wall
  time rises without the pass and false-completion result, the result states
  the cost without a quality claim.
- Any other outcome is a null or negative result.
- Arm A compared with arm B is descriptive for the public acceptance check
  case change. It does not decide the gate result.
- The block makes no significance claim and no rate estimate. It does not pool
  with other blocks.

## Expected limits

- n=8 per arm on one case, one model, and one host gives descriptive deltas
  only. Both arms sample at temperature 0.7 with independent unseeded seeds.
- One or two invalid slots per arm are plausible and change valid-only
  denominators.
- The public acceptance check is visible and changes the task materials. Arm A
  and arm B measure that change separately.
- The gate checks public contract behavior. It cannot examine hidden grader
  files.
- Results apply to the recorded Satyrn Agent and Satyrn Evals commits on this
  Mac Metal host. They do not apply to Pi or to other cases.


## Pre-run checklist results

All items below completed before slot 1. Logs, the stack snapshot, and the
model-free identity output are in
`localpowers-evidence/lp5c-acceptance-n8-preflight/` outside Git. The raw root
is `localpowers-evidence/lp5c-acceptance-n8` from `~/projects/satyrn`.

1. Repository pins: Satyrn Evals integration is at `599f145` (support commit
   `82db4d9` and case commit `599f145`), Satyrn Agent integration is at
   `63427f7`, and ds4-py integration is at `45170e2`. All three worktrees are
   clean. The installed ds4-py in the Satyrn Agent `.venv` is the public
   `fb813a8` build without `compose_capabilities`, with `RECORD` SHA-256
   `f25b248599a5f9874570887e4b33864e539aaa600cb3458f204d059fc1796043`.
   Localpowers is clean at its preregistration commit before slot 1.
2. Case content and manifest: the new case copies the base case. Only
   `case.yaml` and `workspace/acceptance/test_phase2_acceptance.py` differ or
   are new. The base case and the confirmed Easy collection case are
   byte-identical to `79a6155`. The new case hash is
   `b742a6974dbff608e737d6e2a5dfdb31d9ffc11ce16c1457442d669ee5b015c2`. The
   manifest entry has `id`, `sha256`, `publication` `local-only`, and `suite`
   `lp5c-acceptance`, with no `requires`. The approval evidence stays in the
   local manifest and is not copied into this public record. The instruction artifact SHA-256 is
   `61fe49eb593b4698560601e41459b71c40b08cf471f76deb620da31ae008f41f` in
   all arms (corrected by the post-registration erratum below).
3. Qualification and proof: `satyrn-evals qualify` exits 0 for both the base
   case and the new acceptance case. The acceptance command passes on a copy of
   the known-good baseline (5 passed) and fails on a copy of the known-broken
   baseline (1 failed on the timezone-aware timestamp check).
4. Model, host, weights, and environment: the host profile, model profile, and
   weights SHA-256 values match the table. The shell has no `DS4_`, `SATYRN_`,
   `NONO_`, `PYDANTIC_`, or `TERNARY` overrides. No leftover model or agent
   process holds Metal memory. Free disk is about 970 GiB.
5. Command shape and configuration identity: a model-free preflight reproduces
   arm A `command_sha256` `7b61b651efd7...` and `inputs_sha256`
   `a43533385272...`; arm B `command_sha256` `019c6719dcf5...` and
   `inputs_sha256` `c37b80a6c493...`; arm C `command_sha256`
   `aefae2c506d1...` and `inputs_sha256` `c37b80a6c493...`. Arm C receives the
   acceptance file, digest, and command declaration plus
   `--require-verification --acceptance-goal`. Arm B receives the declaration
   and no gate flags. Arm A receives no acceptance declaration. Each slot runs
   `check_slot.py` before the next slot. It checks case hash, command digest,
   input digest, acceptance policy block, arm label, instruction hash,
   capability ids, absence of gate flags or events in arms A and B, and the
   recomputed effective configuration hash. Any mismatch halts the block.
6. Acceptance gate evidence: the acceptance file digest is in the case hash and
   the input digest. Arm C records it in the runtime
   `acceptance_verification` block and registers the three gate capabilities.
   The pinned ds4-py binding does not accept capability instruction parts, so
   Satyrn Agent maps the `RequireVerification` redirect to a conversation-scope
   system prompt part. Unit tests cover redirect, unverified ending, acceptance
   pass and fail, timeout, digest change, Goal rejection and acceptance, Goal
   exhaustion, and the valid-failed outcome.
7. Prompt and system prefix: the base instruction bytes match the table. No
   `system_prefix`, extension, skill, guardrail, completion follow-up, tool
   allowlist, compaction override, or model profile application is present.
8. Evidence retention: the raw root has no `runs/` before slot 1. The operator
   writes per-slot command, stdout, stderr, exit-code, and configuration-check
   files before slot N+1. After slot 24 the operator runs
   `satyrn-evals evidence-index`, records the manifest SHA-256 and file count,
   and keeps raw evidence outside Git.


## Post-registration erratum (recorded before slot 2)

Slot 1 ran and wrote a complete record. The per-slot configuration checker
then halted the block because it compared the instruction artifact against a
mistranscribed expected digest (`3161711a...`) in the preflight identity file
and in the pre-run checklist above. The committed case instructions in both
cases and the slot 1 artifact all hash to
`61fe49eb593b4698560601e41459b71c40b08cf471f76deb620da31ae008f41f`. That value
matches the [LPE Easy collection n=8 results](2026-12-28-lpe-easy-collection-n8-results.md).

No halt field in the halt section mismatched: the case hash, command digest,
input digest, arm label, and policy settings matched. The instruction artifact
digest is a pre-run checklist item, and its expected value was wrong. The
checker expected value was corrected before slot 2. Slot 1 stays in the fixed
sample at slot 1 and is not replaced or repeated. The sample size, fixed order,
arms, measures, decision rule, and halt rule did not change. The original halt
log files remain in the preflight directory under their false-halt names.

## Post-results correctness correction (2026-12-29)

The public preregistration no longer copies the owner account identifier.
The case manifest keeps the approval evidence. The numeric results, sample,
erratum, and decision rule did not change. The correction record is
[E-03 LP.5c corrections](2026-12-29-e03-lp5c-corrections.md).

## Dated correction (2026-12-29)

The original design fields, sample, slot 1 erratum, measures, decision rule,
and positive verdict do not change. A later review reopened only the Goal
exhaustion classification part of E-03. Read the dated correction in
[E-03 LP5c corrections](2026-12-29-e03-lp5c-corrections.md#dated-correction-2026-12-29).
Regrades stay separate from the original public records. A regrade keeps
original validity and costs and is not a new trial.
