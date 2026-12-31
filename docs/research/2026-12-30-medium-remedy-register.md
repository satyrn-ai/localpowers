# Medium remedy register

- Date: 2026-12-30
- Status: M-04 candidate register. No paid M-04 trial is authorized.
- Purpose: record observed Medium failures that persist with the frozen Easy
  bundle, merge overlapping candidates, and select one candidate for a draft
  spec, user documentation, and plan.
- Sources: [M-02 results](2026-12-30-m02-plain-medium-baseline-results.md),
  [Easy-to-Medium transfer results](2026-12-30-easy-to-medium-transfer-results.md),
  [M-03 results](2026-12-30-m03-feature-edition-results.md),
  [M-03 repaired control results](2026-12-30-m03-repaired-control-results.md),
  [LP.5c acceptance verification results](2026-12-28-lp5c-acceptance-verification-results.md),
  [harvest inventory](2026-12-25-harvest-inventory.md),
  [workshop extension inventory](2026-12-25-ai-dev-workshop-harvest.md#extension-inventory),
  [AgentClinic harvest](2026-12-25-agentclinic-harvest.md),
  [Tinypowers harvest](2026-12-25-tinypowers-harvest.md), and
  [Superpowers harvest](2026-12-25-superpowers-harvest.md).

## Observed failure evidence

| Failure pattern | M-02 plain baseline | Easy-to-Medium transfer | M-03 Feature edition |
| --- | --- | --- | --- |
| False completion with unmet requirements | 7/8 slots; 0/8 passes | 6/8 slots; control 2/4, treatment 4/4; 0/8 passes | F1: 1/2 valid slots false completion; F1 3/18 checks |
| Expensive Feature 3/4 loops and repeated work | Feature 4 held 335,418 of 464,389 tokens and 26 of 31 compactions | Treatment still used 135,176 tokens and 188 turns in T4; control 174,051 tokens and 371 turns | 500,615 tokens, 953 turns, 33 compactions across 4 slots; F4 hit `request_limit` |
| Feature 4 contract failures | 0/40 checks | Control 0/20; treatment 4/20 (all T4) | 0/20 observed |
| Compaction history integrity | No failure in 8 slots | No mechanical compaction fault | F2 and F3 mechanical invalid, exit 1, no outcome reason; `compaction history does not cover the bound transcript: missing ['ec4969bd...']` |
| Public acceptance gate behavior | Not applied | Not applied | Not applied |
| Live-server spiral | No dominant live-server trace in this block | No dominant live-server trace | No dominant live-server trace |

The false-completion pattern is the most persistent model failure across all
three Medium blocks. Detailed session events also identify repeated successful
tool calls with identical arguments as an observed failure pattern:

| Trial | Configuration | Feature | Repeated calls |
| --- | --- | --- | --- |
| C3 | Plain transfer control | 4 | 52 identical TestClient shell calls, all exit 0; request limit reached |
| F4 | Feature edition with Easy | 3 | 176 identical TestClient shell calls, all exit 0, over about 16 minutes; request limit reached |
| F3 | Feature edition with Easy | 2 | 134 identical cat calls, all exit 0; a separate compaction fault later invalidated the trial during Feature 3 |

F3 supplies trace evidence of the pattern; exclude its grade from valid-only
comparisons. The original Easy transfer treatment did not show a comparable
sequence in its traces. The M-03 compaction fault is an infrastructure
failure, not a model remedy target. It is repaired at ds4-py `0f17468` and did
not recur in the repaired M-03 control. The repaired control has 3 valid and 1
invalid timeout slot, 0/4 passes, 19/72 all-record checks, 18/54 valid-only
checks, and 2/4 false completions. F3 Feature 3 used 200 turns and 170,589
tokens before timeout during Feature 4; F4 Feature 3 used 200 turns and
153,398 tokens before `request_limit`. These long tool loops agree with MR-2.

## Candidate register

| ID | Failure pattern | Source commit and path | Historical evidence | Current equivalent | Proposed disposition |
| --- | --- | --- | --- | --- | --- |
| MR-1 | Agent declares completion while public requirements fail | LP.5c gate at `63427f7`; `docs/acceptance-verification.md`; `docs/specs/2026-12-28-lp5c-acceptance-verification-design.md`; `cases/agentclinic-workshop-01-complaints-board-lp5c-acceptance-r2` | LP.5c on Easy Phase 2: gate arm 5/8 fixed-sample passes, acceptance control 2/8, base control 2/8; false completions dropped 3 to 1; one gate false accept | Satyrn Agent `RequireVerification` + `Goal` flags; Evals `inputs.acceptance`; one check per case; not active on Medium Feature edition | **Selected for M-04 draft**: extend to per-feature public acceptance contracts on the Feature edition, then compare a fresh matched plain Pax control with the gate arm under the frozen Easy bundle. Compaction repair and fresh M-03 repaired control are complete; M-04 MR-1 n=1 screen completed 2026-12-31 with both slots invalid (C1 timeout, G1 compaction bind fault); diagnose fault before retry; no valid gate result. |
| MR-2 | Repeated successful tool calls with identical arguments consume the request budget | LP.5d candidate; Harness repetition detector; `ToolErrorRecovery`, `LLMCompaction`, compaction-tail capabilities; harvest loop-detector and wrap-up controls | Observed repeats: C3 52 TestClient shell calls (Feature 4), F4 176 TestClient shell calls (Feature 3), F3 134 cat calls (Feature 2); all exit 0; C3 and F4 hit request limit; F3 excluded from valid-only due MR-3. Repaired control: 200-turn Features in F2, F3, and F4; F3 timeout and F4 request limit | Existing Harness repetition detector; replay the observed sequences and legitimate test reruns after file changes | **Promote to a separate M-04 loop follow-up**: replay the repeated sequences through the existing Harness repetition detector; measure interruptions, resumed progress, false interruptions, overall grading, and expensive failures; if the detector needs a change, add the smallest capability or configuration; repaired stack ready. |
| MR-3 | Compaction checkpoint loses a bound transcript message | Satyrn Agent/ds4-py compaction path; [fault record](2026-12-30-m03-compaction-history-fault.md); M-03 F2 and F3 stderr | First observed in M-03 F2 and F3; 2/4 slots mechanical invalid, exit 1, no outcome reason | Repaired at ds4-py `0f17468`; [repaired control](2026-12-30-m03-repaired-control-results.md) showed no recurrence in 4 slots | **Complete prerequisite**: repaired and verified; keep original invalid slots and the repaired-control record separate. Treat it as infrastructure, not a remedy. |
| MR-4 | Feature 4 identity, resolve, reopen, and order checks fail | M-02 and transfer grader results; `cases/agentclinic-medium-r2-feature-easy/grader/` | M-02 0/40 checks; transfer control 0/20, treatment 4/20; M-03 0/20 observed | Hidden grader checks; public acceptance contract absent | Merge into MR-1 for the public contract surface. Do not create a second Feature 4 remedy before the contract gate is measured. |
| MR-5 | Missing or duplicated turns, trace gaps, or completion follow-up faults | Satyrn Agent/evals integration; LP.5c history; prior integration repairs | Earlier fixes restored four-prompt continuity and model-free checks; transfer and M-03 traces show all prompt spans started except failures recorded above | Current stack passes model-free four-prompt and prompt continuity checks | Closed for the current stack; MR-3 is also complete. Keep the model-free checks in qualification; do not reopen without new trace evidence. |
| MR-6 | Live-server spiral and broad search/tool loops | Easy harvest: workshop server controls and search controls; `EASY-PATHOLOGY-REVIEW.tmp.md` | Easy event search and Easy bundle work addressed live-server and discovery behavior | Frozen Easy bundle `AGENTS.md` prohibits live servers and scopes verification; no dominant live-server evidence in Medium blocks | Deferred. Keep the Easy controls in the frozen base; do not add a Medium server guard without observed Medium evidence. |

## Selected candidate and scope

MR-1 is selected as the first M-04 quality experiment: a **per-feature public
acceptance contract** for the Feature edition on top of the existing LP.5c
acceptance gate. It targets the persistent false-completion pattern with the
strongest evidence across M-02, transfer, and M-03. It reuses the existing
public acceptance trust boundary: the case owns public checks and digests, the
arm owns gate policy, and the hidden grader remains the final oracle. Use a
matched control with the same public check files and frozen Easy bundle; only
the enforcement policy differs. Count checks, rejections, repairs, false
accepts, premature stops, later-feature effects, and budget. A lower
false-completion count alone can mean forced failure, so require independent
grading evidence for a quality claim.

MR-2 is a separate M-04 loop follow-up, not combined with the acceptance
experiment. Replay the observed repeated successful calls through the existing
Harness repetition detector and replay normal test reruns after file changes
before adding another capability. The compaction repair and fresh M-03 control
are complete. If the refreshed control gives too few opportunities, record the
evidence gap and defer the loop experiment.

The draft must solve one gap from LP.5c: the current case declaration has one
acceptance check, while the Medium task has four ordered prompts and needs a
check at each feature boundary. Do not expose hidden grader files. Do not
change the frozen Easy bundle. Do not combine the contract gate with a loop
remedy, a wording change, a model profile, or a new compaction policy.

## Merge, ownership, and permissions

- Merge MR-4 into MR-1 because both describe unmet public requirements.
- Keep MR-2 as a separate M-04 loop follow-up with its own preregistration.
- Keep MR-3 complete as an infrastructure repair prerequisite.
- MR-5 is closed for the current stack; MR-6 stays in Easy history unless
  Medium evidence appears.
- Keep M-03a (pinned Superpowers reference) in parallel on the repaired stack.
  Do not make M-03a a blanket dependency for MR-1 unless a remedy is tied to a
  Superpowers stage. Keep remaining Mellum and Workshop candidates in this
  register for evidence review.
- No workshop code is proposed for redistribution in MR-1. The gate builds on
  local Satyrn Agent, Satyrn Evals, and Pydantic AI Harness code already in
  this repository's local integration. Any later reuse of workshop code needs
  its source-specific permission recorded before redistribution.

## Draft records

- [M-04 per-feature acceptance contract design](../specs/2026-12-30-m04-per-feature-acceptance-contract-design.md)
- [Feature acceptance contract user documentation](../feature-acceptance-contract.md)
- [M-04 per-feature acceptance contract plan](../plans/2026-12-30-m04-per-feature-acceptance-contract.md)

These are drafts for review. They do not authorize a paid M-04 trial.
