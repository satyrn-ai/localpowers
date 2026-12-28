# LP.5c acceptance verification and completion enforcement preregistration draft

- Date: 2026-12-28
- Status: draft for approval. No slot ran at the time of this commit.
- Related records: [LP.5c spec](../specs/2026-12-28-lp5c-acceptance-verification-design.md), [LP.5c plan](../plans/2026-12-28-lp5c-acceptance-verification.md), [LPE Easy collection lesson](../lessons/easy/lpe-easy-collection.md), [LPE Easy collection n=8 results](2026-12-28-lpe-easy-collection-n8-results.md), and [Scorecard](../scorecard.md).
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
| Case hash | `b3d9f11260efe1b354a1a327a6a46ba4d38b3eacc02b96e77bdb93c12cd76372` | Recorded below before slot 1. | Recorded below before slot 1. |
| Acceptance check | None | Public acceptance check present. Gate off. | Same case. `--require-verification --acceptance-goal`. |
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
| Satyrn Evals | LP.5c integration commit recorded in the preflight snapshot |
| Satyrn Agent | LP.5c integration commit recorded in the preflight snapshot |
| ds4-py | `45170e2523988d61b88c4677aa1aea5a7a21c702`, with the recorded installed package path |
| Agent workspace policy | `--no-context-files --no-skills`, `--remediations none`, default tool set, default `LLMCompaction` |

Both arms leave `--apply-model-profile`, `--tool-allowlist`,
`--compaction-keep-recent-tokens`, and `--completion-followups` off.
`RequireVerification` uses the default verification command patterns and
`max_attempts` 2. `Goal` uses 2 output retries. Each acceptance command has a
60-second limit. `RequireVerification` and `Goal` are enabled only in arm C.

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
