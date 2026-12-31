# Localpowers roadmap

## Product direction

> Localpowers is a Superpowers-compatible Pax plugin that moves workflow
> responsibilities into deterministic Python capabilities, developed through
> measured experiments with small models.

The owner approved this statement. The product commitments map as follows.

| Product commitment | Cycle | Responsible package or project | Roadmap action | Evidence for completion |
| --- | --- | --- | --- | --- |
| Superpowers compatibility | M-05 and M-06 | `localpowers-core` | Require the two-way handoff and record every exception. | Both executors resume the same task with the same remaining checks. |
| Pax plugin | M-05 | `localpowers-pax` | Make the plugin the primary installation and user interface. | A clean Pax session loads the plugin. Interactive and headless runs use the same controller. |
| Deterministic Python capabilities | M-04 and M-05 | `localpowers-core` and `localpowers-harness` | Name the workflow decision that moves from the model to Python in each experiment. | A scripted run proves the transition, refusal, and recovery paths without Pax. |
| Measured small-model experiments | E-03 through E-07, M-01 through M-06, and H-01 | Satyrn Evals and Localpowers | Link each proposed capability to a baseline failure and a matched comparison. | Publish the observed effect, cost, limitations, and any null result. |

This file is the proposed development plan for Localpowers. It groups work by
difficulty: Easy, Medium, and Hard. Shared infrastructure and Learning Center
work stay outside the difficulty bands. Each cycle needs a human decision
before implementation, its own design record, a plan when needed, and a
review. The order is a proposal. Change it when evidence requires a change.

The roadmap becomes a GitHub Milestones plan after the repository has a remote.
Until then, this file is the single roadmap record. The working rule is:
measure the failure before selecting the remedy. Publish the outcome when a
remedy fails. Keep every measured lesson.

Technical rationale and detailed findings are in the
[roadmap revision research record](docs/research/2026-12-28-roadmap-easy-medium-hard-revision.md).

## Goals

- Preserve and use the prior art from Mellum Worker, AI Dev Workshop,
  AgentClinic, and the Tinypowers tickets.
- Build a trusted baseline for small models with no help.
- Deliver Localpowers as a Pax plugin with reusable Python packages, while
  Satyrn Agent supplies the first inference integration.
- Keep Superpowers artifact formats and workflow compatibility as a release
  condition.
- Follow the escalation path from Easy persuasion and configuration, through
  Medium deterministic controls and workflows, to a measured Hard transfer.
- Test or disprove deterministic Pi extensions, Pax workflows, Pydantic AI
  Harness capabilities, and ds4 low-level controls.
- Make RunPod the routine execution platform for Easy transfer and Medium.
  Measure efficiency, speed, cost, and trustworthiness as first-class outcomes.
- Drive Satyrn Evals development from gaps found in this work.
- Build reusable workflows from measured failures, not assumptions about which
  remedy comes next.

## Sequence

Independent work can run in parallel. Divide large rows into bounded cycles
before implementation.

| Reference and name | Dependency and purpose | Exit evidence | Status |
| --- | --- | --- | --- |
| Foundations and historical controls | LP.0 through LP.3. Preserve harvest, gaps, Pi baseline, and original records. | Retained baseline and quality records. | complete |
| Shared agent inputs and evidence | LP.5a and LP.5b. Keep explicit discovery, configuration identity, and intervention records. | Satyrn Evals and Satyrn Agent records with model-free tests. | complete |
| Shared host and gap work | Continue the post-E-05 gaps in the [continuation](docs/research/2026-12-29-satyrn-local-integration-fixes-continuation.md). Qualify the host and close integration blockers. | Qualified CUDA artifact, runtime profile, hardware identity, cost estimate, local reporting evidence, and one headless trial per frontend. | in progress, in parallel |
| E-01 Complaints board | Preserve LP.3b. | Qualified workshop case and baseline. | complete |
| E-02 Easy lessons | Preserve LP.5f and all LPE references. | 12 screens and both Mac collection blocks. | complete |
| E-03 Acceptance verification and corrections | Preserve LP.5c results. Close the review corrections. | Cause-specific outcome tests, corrected narrative, contract correction, and review evidence. | counted experiment complete, five original corrections closed, Goal attribution implemented locally and integrated locally in the integration worktrees and review open: [corrections](docs/research/2026-12-29-e03-lp5c-corrections.md) |
| E-04 Establish CUDA controls | Qualify one-prompt stock and Pax operation. Transfer the Easy collection to RunPod. | Matched host comparison and fresh Easy collection result on RunPod. | counted block complete, paired regrade complete: [results](docs/research/2026-12-29-e04-cuda-controls-results.md) |
| E-05 Repeat the Easy lessons | E-05 used stock Satyrn Agent only and excluded Pax. Freeze the stock configuration. Define lesson pairs. | Register of all 12 lessons, fixed samples for approved comparisons, recorded omissions, and costs. | counted block complete, paired regrade complete: [results](docs/research/2026-12-29-e05-easy-lesson-repeats-results.md) |
| Retrospective Easy event search | Extend the pathology event search to all 192 E-05 trials. Reconcile E-04 and Mac n=8. Update the planning rules. | Sanitized event-search record with counts by worker and condition, opportunities, false positives, and missing limits. | implemented locally and integrated locally at `1bec288`: [record](docs/research/2026-12-29-easy-pathology-event-search.md) |
| Terminology and reporting rules | Start in Localpowers. Propose the common terms to Satyrn Evals. | Both projects use the same example. A reader can identify the scheduled count, public records, and valid trials. | implemented locally and integrated locally in Localpowers at `a29582c`; Satyrn Evals proposal open |
| Grader isolation and contract | Satyrn Evals. Do this before the next model trial with these cases. | Trusted tests read data only. Correct, broken, and equivalent submissions give the expected grades in the real sandbox. | implemented locally and integrated locally at `7e90951`; paired regrade complete; review open |
| E-03 Goal attribution | Satyrn Agent and Satyrn Evals. This work can proceed independently. | Scripted mixed retries keep their cause through the public record. | implemented locally and integrated locally in the integration worktrees: Agent `be15c7b`, Evals `a515d85` (tests `06f38fd`); review open |
| Public-record reporting and case composition | Prototype reporting in Localpowers. Design the reusable parts for Satyrn Evals. | Reproduce E-04 and E-05 from retained evidence. Prove the acceptance checks. Produce a case composition decision. | reporting CLI implemented locally and integrated locally at `a29582c` (through `b59eee8`); Evals contract, regrade, and case composition open |
| E-04 and E-05 corrections | Localpowers with the corrected grader and reporting CLI. | Publish paired regrades, limits, corrected measures, scorecards, and both reviews. Record evidence that cannot be recovered. | corrected measures and 224 scorecards at `f855434`; paired regrade completed at `7e90951`: 271/272 retained, 223/224 counted, slot 111 missing, one valid change `f03679`: [assessment](docs/research/2026-12-29-e04-e05-regrade-assessment.md) |
| CUDA and Pax investigation | Satyrn Agent, ds4-py, and Satyrn Evals. Prepare locally in parallel. | Capture effective settings and worker identities. Explain or bound variation. Prove the one-prompt path before a new comparison. | active, parallel; model-free runtime checks prepared at `782b8ab`; not integrated or run on CUDA |
| Single-feature Easy confirmation | After the corrections and the CUDA pre-baseline qualification, with separate cost approval. | A fresh matched comparison on the complaints board answers the Pax suitability question. | planned |
| E-06 Identify contributions | After single-feature readiness. | A registered interaction study, targeted removals, and a fresh confirmation identify what merits transfer. | planned |
| E-07 Easy-All | After a reproducible single-feature path and a frozen treatment. | One new three-prompt case measures retention, compaction, and cumulative correctness. | planned |
| Easy follow-up studies | After the corrections and CUDA pre-baseline qualification. Keep the LPE3 efficiency study. | Registered separate comparisons for repetition, specification wording, shell instruction, tool discovery, and conditional environment instruction. No Easy result enters M-02. | planned; no new trial or spend authorized |
| M-01 Qualify Medium | Prepare in parallel. Require grader and runtime evidence before counting M-02. | Exact identities, isolated grading, continuity, event order, evidence retrieval, and spend estimate. | complete: fresh-worker smoke on Satyrn Evals `7e2f888`, Agent `caaaadd`, ds4-py `65584c7` passed qualification and validation; stock was valid and failed 0/18 checks; Pax completed four prompts in one valid conversation and failed 1/18 checks; estimated spend `$1.45`; M-02 approval pending |
| M-02 Measure plain Medium | After M-01 and the gate order. A fresh no-help model baseline precedes any selected remedy. No Easy result automatically enters M-02. | Final grades, observed stops, frontend differences, invalids, and earliest supported failure diagnosis. | exploratory n=4 per frontend iteration complete on 2026-12-30 with `$12` cap: 8/8 valid, 0/8 passes, 23/144 checks, 7/8 false completions; stock 0/4 and 7/72, Pax 0/4 and 16/72; estimated `$4.65`; [results](docs/research/2026-12-30-m02-plain-medium-baseline-results.md); final M-02 baseline stays separate |
| Easy-to-Medium transfer | After the exploratory M-02 iteration. Compare fresh plain Pax with Pax plus the measured Easy bundle on the same Medium task and grader. | A registered comparison with fixed sample and cap, measured final grades, false completion, resource use, and a frozen Easy bundle for later Medium work. | complete exploratory n=4 per arm: 8/8 valid, 0/8 passes, control 15/72 checks, treatment 18/72; false completions 2/4 versus 4/4; treatment used about 44% fewer tokens and 45% less wall time; adapted Easy bundle frozen as common base with mixed-evidence caveat; estimated `$4.23`; [results](docs/research/2026-12-30-easy-to-medium-transfer-results.md) |
| M-03 Establish the Feature edition | Use the qualified Feature edition and frozen Easy base after a runtime repair. | Qualified wording and a fresh plain Pax control on that edition, with prompt entry, successful prompt end, and final grader checks reported separately. | complete on repaired stack, with a later native sampling deviation finding: case `agentclinic-medium-r2-feature-easy` (`d2db34d5...`, qualified); original block 2 valid and 2 mechanical invalid (compaction history bind fault); repaired stack (`c9efad2` / `caaaadd` / `0f17468`) fresh control 3 valid and 1 invalid timeout (F3), 0/4 passes, 19/72 all-record checks, 18/54 valid-only, 2/4 false completions; compaction fault did not recur; Feature 4 checks 0/20; pre-fix patch `0117` seeded the Bonsai 2 9B presence window in `note_output`, active at `presence_penalty=1.5` on both arms; repaired at Agent `3a7a775` patch `0123` and native library `645155...`; historical records keep their pre-fix identity; fresh post-fix control completed with 2 valid and 2 invalid slots (F3 timeout, F4 `agent_failed` after `clear_tool_results` compaction), 0/4 passes, 13/72 all-record checks, 5/36 valid-only, 1/4 false completions, no compaction history fault; F4 error repaired at ds4-py `4f89b08` (text-only compaction content false positive; images still refused), F4 record stays invalid; next post-fix control on full stack completed: 3 valid and 1 invalid timeout (F3), 0/4 passes, 6/72 all-record checks, 4/54 valid-only, 1/4 false completions, F4 valid request_limit with 15 compactions, 0/20 Feature 4 checks; [M-03 post-fix results](docs/research/2026-12-30-m03-presence2-control-results.md), [F4 fix](docs/research/2026-12-30-f4-compaction-vision-fix.md), [earlier post-fix results](docs/research/2026-12-30-m03-presence-repaired-control-results.md), [repaired results](docs/research/2026-12-30-m03-repaired-control-results.md), [original results](docs/research/2026-12-30-m03-feature-edition-results.md), [fault record](docs/research/2026-12-30-m03-compaction-history-fault.md), [presence repair](docs/research/2026-12-30-bonsai-presence-window-repair.md) |
| M-03a Establish the Superpowers reference | Use the repaired stack, the frozen Easy bundle, the Feature edition, and actual pinned skills. Can start in parallel after the stack is ready; not a blanket dependency for M-04. | Reproducible reference run, artifact review, stage omissions, and cost per feature. Require the reference first only for a remedy tied to a Superpowers stage. | block stopped at the validation gate: validation smoke invalid timeout; R1 was launched in error and is kept as a protocol deviation, not a compliant reference trial; ds4-py binder repairs `4ee357e`/`45e4cc2`; R1 invalid timeout, only `using-superpowers` loaded twice, no stage artifacts, 14/18 checks, estimated `$1.59`; [results](docs/research/2026-12-30-m03a-superpowers-reference-results.md), [preregistration](docs/research/2026-12-30-m03a-superpowers-preregistration.md), [readiness](docs/research/2026-12-30-m03a-superpowers-readiness.md); validation speed follow-up implemented and verified at Evals `2763503`/Localpowers `6bc1441`: one-prompt smoke, request limit 40, 300 s agent timeout measured 140.25 s with mechanical validity, CUDA full offload, and complete cleanup; no counted slot; estimated `$0.17`; evidence root `m03a-validation-speedup-2026-12-31`; before a later counted attempt, preregister any counted timeout change |
| M-04 Address one observed failure | After the repaired stack and fresh M-03 control, measure per-feature public acceptance (MR-1) against a fresh matched control with the same public check files, frozen Easy bundle, and grading. | One intervention per comparison, activation record, checks, rejections, repairs, false accepts, premature stops, later-feature effects, budget, and independent grading verdict. | MR-1 per-feature acceptance contract implemented and merged into integration stack at Evals `6c5ef59` / Agent `63c4078` / ds4-py `45e4cc2`; acceptance case `agentclinic-medium-r2-feature-easy-acceptance` (`b293b194...`) qualified; archive `m04-code-clean.tgz` SHA-256 `2d57d098...`; [register](docs/research/2026-12-30-medium-remedy-register.md), [spec](docs/specs/2026-12-30-m04-per-feature-acceptance-contract-design.md), [docs](docs/feature-acceptance-contract.md), [plan](docs/plans/2026-12-30-m04-per-feature-acceptance-contract.md), [frozen preregistration](docs/research/2026-12-31-m04-mr1-acceptance-preregistration.md); screen C1/G1 completed **both invalid** and stays in the fixed denominator: C1 timeout 3/18 checks, G1 compaction history bind fault after 1 failed acceptance check and 1 goal rejection with 4/18 checks; 0/2 valid, 0/2 passes, 7/36 checks, estimated `$0.98`; [results](docs/research/2026-12-31-m04-mr1-acceptance-screen-results.md); Goal retry-feedback and transient framework-note projection repaired at ds4-py `c22e0a4`; second rerun C1 valid failed 6/18 and G1 invalid compaction bind fault before the final repair; [fixed-stack results](docs/research/2026-12-31-m04-mr1-acceptance-fixed-screen-results.md): G1 valid failed 4/18 with one rejection, C1 invalid `ClearToolResults` note-count bind fault; fixed at ds4-py `a3bc941`; [cleared-note screen 2 results](docs/research/2026-12-31-m04-mr1-acceptance-cleared-note-screen2-results.md): both invalid, three runtime faults fixed at ds4-py `1d17b2b` and Agent `25b9154`; [screen 3 preregistration frozen](docs/research/2026-12-31-m04-mr1-acceptance-cleared-note-screen3-preregistration.md); [screen 3 results](docs/research/2026-12-31-m04-mr1-acceptance-cleared-note-screen3-results.md): 2/2 valid, 0/2 passes, 1/36 checks, one real acceptance check rejection, estimated `$0.69`; [larger-n confirmation preregistration frozen](docs/research/2026-12-31-m04-mr1-acceptance-confirmation-preregistration.md); [confirmation results](docs/research/2026-12-31-m04-mr1-acceptance-confirmation-results.md): 3/4 valid each arm, 0/4 passes each, control 23/72 checks and 2 false completions, gate 10/72 checks and 0 false completions, gate 13 checks/5 rejections, C2 timeout and G3 verifier symlink fault stay invalid, estimated `$3.10`; [overnight work plan](docs/research/2026-12-31-overnight-work-plan.md) active with `$20` GPU cap; [overnight results](docs/research/2026-12-31-overnight-results.md) recorded, zero live pods, open compaction binder blocker |
| Separate M-04 follow-up: loop interruption | After the repaired stack and fresh M-03 control, where the refreshed control gives sufficient opportunities. Replay repeated successful tool calls (C3, F4, F3) and normal test reruns after file changes through the existing Harness repetition detector. | Separate preregistration, matched control, interruptions, resumed progress, false interruptions, overall grading, and expensive-failure results. If opportunities are insufficient, record the gap and defer. | MR-2 promoted from resource signal to observed failure pattern; repaired stack and fresh M-03 control complete; [model-free replay](docs/research/2026-12-31-mr2-loop-replay.md) complete; smallest configuration implemented at ds4-py `e895aa9` (`-x detect_loops`); [screen 3 results](docs/research/2026-12-31-mr2-loop-detector-screen3-results.md): control invalid stale-key bind fault, treatment valid parser_error; [screen 4 preregistration frozen](docs/research/2026-12-31-mr2-loop-detector-screen4-preregistration.md) after ds4-py `f1e3bc9`; [screen 4 results](docs/research/2026-12-31-mr2-loop-detector-screen4-results.md): both slots invalid; caused by nudge capability projection and missing env forwarding; repaired at ds4-py `4fd49a8` and Evals `5cf99ae`; [screen 5 preregistration frozen](docs/research/2026-12-31-mr2-loop-detector-screen5-preregistration.md); [screen 5 results](docs/research/2026-12-31-mr2-loop-detector-screen5-results.md): control valid 6/18 with zero nudges, treatment invalid late compaction fault after 15 nudges; local repair at ds4-py `9a85927` reproduced and fixed the post-compaction baseline/nudge case without GPU; [screen 6 preregistration frozen](docs/research/2026-12-31-mr2-loop-detector-screen6-preregistration.md); [screen 6 results](docs/research/2026-12-31-mr2-loop-detector-screen6-results.md): control valid failed 6/18 with one false completion and zero observable detector events, treatment invalid `ContextReserveError` after 38 turns and 4 compactions with zero observable detector events; 0/2 passes, 7/36 all-record checks, 6/18 valid-only; invalid slot stays in fixed denominator; estimated `$0.56`; no detector effect claim; detector event observability gap remains; local repair at ds4-py `7412ddb` reproduced and fixed the zero-progress reserve compaction without GPU; screen 6 T1 stays invalid in the fixed two-slot denominator; [screen 7 preregistration frozen](docs/research/2026-12-31-mr2-loop-detector-screen7-preregistration.md) on Evals `a2a5e2a` / Agent `25b9154` / ds4-py `7412ddb`, archive SHA-256 `d42380af...`; RunPod execution awaits owner ok |
| M-05 Deliver the first Localpowers workflow | After measured standalone remedy results. Build a small Pax plugin on the frozen Easy bundle base. Covers the LP.5e direction. | One bounded repair, independent Harness test, and two-way Superpowers handoff. Keep remedy activation explicit. | candidate |
| M-06 Compare Localpowers and Superpowers | After M-05 and the M-03a reference. Freeze both implementations on one Pax host with the same Easy base, case, grading, and budgets. | Interleaved fresh trials with predeclared remedy settings in both conditions and the same inputs, decision rules, budgets, and grading. | planned |
| H-01 Measure transfer | Freeze the complete M-06 candidate and the Medium configuration, including its Easy bundle, before Hard. | Fresh control and candidate across 11 prompts and 34 checks. Keep tuning in a later block. | planned |
| Learning Center | Publish measured lessons, scorecards, challenges, and reproduction steps. Covers LP.8a to LP.8c. | Public pages that pass the strict site build and cite retained evidence. | LP.8a complete. LP.8b current. LP.8c next |

## Historical crosswalk

Keep old file paths, case IDs, grader identifiers, evidence roots, and issue
references unchanged. Use this crosswalk for navigation only.

| Historical ID | New reference | Note |
| --- | --- | --- |
| LP.0 to LP.2 | Foundations and shared infrastructure | Bootstrap, harvest, Satyrn Evals gaps, and evidence rules. |
| LP.3 | Foundations and historical controls | Trusted Pi baseline. |
| LP.3b | E-01 Complaints board | Qualified starting line. |
| LP.5a and LP.5b | Shared agent inputs and evidence | Case inputs and capability records. |
| LP.5c | E-03 Acceptance verification and corrections | Experiment complete. Goal attribution reopened in E-03. |
| LP.5d | Separate M-04 loop follow-up after the repaired M-03 control | Replay the existing Harness repetition detector before adding a capability; do not schedule it ahead of the refreshed Medium control. |
| LP.5e | M-05 Deliver the first Localpowers workflow | Workflow direction. |
| LP.5f | E-02 Easy persuasion and configuration lessons | 12 screens and collection confirmation complete. |
| LP.6 | Deferred engine stream | Low-level ds4 experiments stay deferred. |
| LP.7 | Shared compatibility stream | Superpowers compatibility continues across cycles. |
| LP.8a | Learning Center skeleton | Complete. |
| LP.8b | Learning Center measured lessons and scorecards | Current. |
| LP.8c | Learning Center challenges and progression | Next. |
| LP.4 | Held Pi extension stream | Satyrn Agent and Pax host work come first. |

Use `H-01` for the Hard transfer cycle to avoid confusion with the old H1
home-page finding.

## Difficulty bands and terms

| Band | What changes | Current evidence |
| --- | --- | --- |
| Easy | Prompts, project notes, specs, project files, tool policy, or model settings only. No extensions, guards, acceptance gates, or workflow hooks. | The Mac n=8 block had 6/8 fixed-sample passes against 2/8 for control. E-04 found a descriptive CUDA transfer. E-05 repeated 12 lesson pairs with stock Satyrn Agent only and excluded Pax. E-04 and E-05 corrections and paired regrades are complete; open gaps stay visible. |
| Medium | Deterministic controls and workflows: guards, gates, acceptance contracts, loop and budget controls, verification, and reusable workflows. | LP.5c tested an acceptance gate on one case and host. Corrected `agentclinic-medium-r2` is integrated at `7e90951`. The fresh-worker non-counted M-01 smoke on 2026-12-29 passed qualification and validation. Stock was valid and failed 0/18 checks; Pax completed four prompts in one valid conversation and failed 1/18 checks. M-01 qualification is complete. The exploratory n=4 per frontend M-02 iteration completed on 2026-12-30: 8/8 valid, 0/8 passes, 23/144 checks, 7/8 false completions, estimated `$4.65`; final M-02 baseline and remedy selection remain open. The Easy-to-Medium transfer completed 8/8 valid and 0/8 passes; control 15/72 checks and treatment 18/72, treatment lower resource use; the adapted Easy bundle is frozen as the common base with a mixed-evidence caveat; estimated `$4.23`. The first M-03 control had 2 valid and 2 mechanically invalid slots (compaction history bind fault). The compaction repair at ds4-py `0f17468` passed verification, and the fresh repaired-stack control completed with 3 valid and 1 invalid timeout slot, 0/4 passes, 19/72 all-record checks, 18/54 valid-only checks, and 2/4 false completions; the fault did not recur. A later review found the Bonsai 2 9B presence-window seed in `note_output`; the effective Satyrn Agent non-thinking profile sets `presence_penalty=1.5` on both arms. Agent `3a7a775` patch `0123` fixes the seed at `begin_sampling`, and the native library `645155...` is rebuilt. Historical blocks keep their recorded native identities; a fresh control on the new native library is required before M-04. Observed long tool loops support a separate loop follow-up; per-feature acceptance remains the first quality remedy. |
| Hard | Transfer of a frozen Medium candidate to a larger task set. | No fresh Hard control yet. |

Easy here means the Localpowers workshop learning path. Mellum Easy builds a
home page. Localpowers used an existing home page and added a board. The Mac
result is a starting line for its case and stack, not a general Easy result.
LP.5c used a plain case and a separate public acceptance variant. It did not
add the gate to the Easy collection.

The [retrospective event search](docs/research/2026-12-29-easy-pathology-event-search.md)
is complete locally. It covers all 192 E-05 trials and reconciles the 32 E-04
trials and 16 Mac n=8 trials. Keep hosts separate. Preserve original validity
labels and denominators.

### Configuration-in-Easy rule (2026-12-29)

Easy includes a static selection of existing model, Pax, Agent, project, and
tool settings. Static instructions and project configuration belong in Easy.
A switch that starts a controller after a model action changes the workflow.
Keep that switch in Medium under the difficulty rules. Runtime intervention
belongs in Medium. A broken environment or a misleading measurement belongs to
the infrastructure owner. One observed problem can lead to work in more than
one category.

Do not assign LPE13 to LPE20. The earlier discussion used those numbers for
different ideas. Keep proposed Easy questions as named studies until the owner
approves a cycle.

Use the [evidence admission threshold](docs/glossary.md#evidence-admission-threshold)
before a retrospective signal justifies a general lesson or a new default.
Record independent affected trials by worker and condition, opportunity counts,
false positives, and missing opportunities. Do not pool hosts. Require two
affected trials on different seeds or workers, or a reproducible software
mechanism plus a fresh affected trial. The threshold sets priority only. A
fresh comparison must confirm a proposed default. If the control never shows
the behavior, report insufficient evidence.

Standard Medium is four sequential prompts for Home Page, Complaints Board,
Add Complaint, and Resolve and Reopen. It uses one continuing session and no
enforced review workflow. The separate Mellum flow runner joins the prompts
and gives custom planning, examination, code, review, and test tools. It is
not standard Medium, and it does not run the upstream Superpowers skills. Keep
those experiments in separate arms.

Use these terms in new records:

- Feature: a product increment, such as Add Complaint. New case editions use
  Feature in place of Phase. Do not rename old files or historical records.
- Stage: a workflow action, such as planning, implementation, verification,
  or review.
- Cycle: one bounded research or development result.
- Trial: one execution of one evaluation case with one configuration.
- Skill: instructions from a pinned skill set. A custom prompt is not a skill
  execution.
- Plain: the reference Easy condition without a Remedy. In a comparison, Plain
  is the control. Keep `LPE Easy collection` as a searchable alias.
- Remedy: a candidate change for a measured problem. A bundle combines
  changes. Leave `--remediations minimum` off for Easy.

Use the [glossary](docs/glossary.md) for the full vocabulary. New learner text
uses case, trial, Plain, Remedy, and passed. Introduce control only when a
comparison needs it. Operator records use planned trial, arm, control,
treatment, worker, cell, pair, block, campaign, public record, fixture proof,
host qualification, smoke trial, and the baseline terms. Preserve `block_id`
and `slot` for runner compatibility.

The imported Medium prompts still use Phase wording. Preserve that wording for
the first reference baseline unless the owner selects the Feature edition
first. A new edition needs its own hash and provenance. Do not combine a
wording change, a grader repair, and a workflow intervention in one claimed
effect.

## Product decision and research order

Make Localpowers a Pax plugin for small models. Give it a reusable Python
implementation that can run without the Pax UI. Satyrn Agent supplies the
first inference integration. Satyrn Evals owns the experiment. Keep stock
Satyrn Agent as a reference. Keep Pi as a later portability comparison.

The first Easy question now has the E-04 descriptive result, subject to
corrections. The open research question is where a small model first fails
during a four-feature Medium job.

Post-E-05 update (2026-12-29): E-04 and E-05 completed their counted blocks.
Keep the original records and denominators. E-05 used stock Satyrn Agent only
and excluded Pax. Repair the [gate order](#post-e-05-gate-order) before new
inference. Prepare Medium in parallel. Do not wait for the Easy corrections
to start independent Medium preparation.

Retrospective update (2026-12-29): The
[event search](docs/research/2026-12-29-easy-pathology-event-search.md) covers
all 192 E-05 trials and reconciles E-04 and Mac n=8. The five-call threshold
finds only invalid request-limit trials in E-05 and Mac n=8, plus one passing,
two valid failing, and one invalid request-limit trial in E-04. Keep
repeated writes, shell metadata,
provisional Python annotations, time API errors, template errors, and bare
Python usage separate. Do not pool hosts. No Easy result automatically enters
M-02. No paid trial is authorized.

Do independent work in parallel where possible. Freeze the measured stack for
each block. A change to a shared dependency needs a new identity and a new
block.

Use the Medium baseline to select one failure before selecting a remedy. Build
the tiers cumulatively. Medium starts from the measured Easy bundle. Hard
starts from the frozen Medium configuration, which includes Easy. Measure the
Easy bundle on Medium next. Freeze it as the common base for Medium remedies
and both workflow comparisons. Carry the resulting configuration into Hard.
Keep plain Pax as a reference for qualification and transfer measurement.

Later compare Localpowers with Superpowers on application correctness, workflow
compatibility, and cost. Use the original Medium prompts first, subject to
grader qualification. If the grader fails qualification, keep the original for
diagnostic runs only, repair it, and establish a fresh control.

## Easy transfer to RunPod

Post-E-05 update (2026-12-29): E-04 and E-05 completed their counted blocks.
Keep the original records, sample sizes, and denominators. E-05 used stock
Satyrn Agent only and excluded Pax. Publish corrections and paired regrades
before new inference. See the [gate order](#post-e-05-gate-order) and the
[E-04](docs/research/2026-12-29-e04-cuda-controls-results.md) and
[E-05](docs/research/2026-12-29-e05-easy-lesson-repeats-results.md) records.

Preserve the Mac Easy results. LPE1 used three trials per arm. LPE2 to LPE5
and LPE10 to LPE12 used two in their main screens. Some used earlier controls.
LPE6 to LPE9 used four. The collection had separate n=4 and n=8 blocks. The
n=8 block recorded 6/8 against 2/8 on the Mac. A CUDA campaign measures
transfer. It cannot increase the Mac sample. The Mac used Metal and `PQ2_0`.
RunPod changes hardware, backend, and model format.

Use the qualified Localpowers Complaints Board case for Easy. Mellum Easy used
a different home page case. Keep historical wording for direct repeats.

### E-04 four cells

E-04 proposes 8 slots per cell, for 32 counted trials:

| Frontend on one pinned CUDA stack | Plain workshop | Exact Easy collection |
| --- | --- | --- |
| Stock Satyrn Agent | 8 | 8 |
| Satyrn Agent through Pax | 8 | 8 |

A slot is one independent trial, including any invalid outcome. Keep
qualification runs separate. Obtain a cost decision before launch. Compare
collection with plain inside each row. Compare frontends within each column.
Use stock for a connection to historical work. Use Pax to select settings for
transfer research.

Preserve the five case file differences and all 13 checks. Keep automatic
context and skill discovery off in both arms. Distinguish the supplied prompt,
files available to the agent, files it reads, and the pytest configuration it
uses. Do not inject `AGENTS.md` to force a read. The Mac runs used Bonsai
sampling defaults and process seeds. They did not apply the recorded profile.
Compare actual runtime values before counting a slot. Give each adaptation a
separate identity.

If cost permits only 16 slots, label the Pax row a partial transfer study and
keep E-04 open. For a full frontend comparison, preregister a fresh matched
block with all four cells. Do not combine separate campaigns to close E-04.

### E-05 lesson repeats

Keep a register of all 12 lesson questions. E-05 proposes eight slots per arm
for each of 12 two-arm comparisons, for 192 slots. The direct campaign uses 224
counted slots: 32 for E-04 and 192 for E-05. A separate Pax block first
increases the total to 240: 16, 32, and 192. These estimates exclude smoke and
qualification runs. Eight slots give a descriptive sample. No power
calculation supports that number.

Collect fresh controls for every pair. Do not stack lessons. LPE1 needs its own
ablation control. LPE2 to LPE4 need concurrent controls. Use the corrected
LPE3 system prefix and make sure that the model received it. LPE5 to LPE9 need
the original treatment definitions. Prove the actual tool difference for
LPE6. Record when the control never exhibits the LPE9 behavior. LPE10 needs
evidence of context pressure. Preserve both applied sampling profiles for
LPE11. LPE12 needs proof that completion follow-ups can execute through Pax.
Record an unsupported combination as a gap.

Keep each lesson independent of the previous winner. Do not add the
Localpowers plugin, automatic recovery, or an acceptance gate to plain Easy. A
treatment that requires a changed mechanism gets a new experiment name. Define
outcomes, minimum benefit, allowable cost, and inactive mechanisms before
running. Publish the whole register. Make sure that any selected bundle gets
fresh controls. Keep campaign and block IDs in scorecard grouping even when
effective settings match.

If funds are limited, approve whole pairs in waves. Prioritize lessons that
previously shared controls and interventions relevant to the first Medium
failure. Reuse only the control configuration. Collect fresh matched control
slots for each approved pair. Mark deferred pairs explicitly. Do not stop an
active pair on an interim result. A separate Easy collection transfer to
Medium requires a matched Medium control. Never assume the Easy winner is the
Medium default.

### CUDA before the next Easy baseline (2026-12-29)

Before a new Easy baseline, complete the six-step order in the
[continuation](docs/research/2026-12-29-satyrn-local-integration-fixes-continuation.md#cuda-pre-baseline-qualification-order).
In summary: finish the correction and regrade evidence. Examine a clean CUDA
sandbox on each worker. Repair the environment or document its contract.
Record runtime identity and one clean launch per frontend. Measure a fresh
Plain sample after approval. Examine an environment instruction only if needed.
Preserve old Mac and CUDA baselines. A changed environment, instruction,
model-visible output, or sampling needs new inference for claims about that
change. No paid trial is authorized.

### Easy follow-up studies (2026-12-29)

Keep the original Easy results. Do not repeat all 12 lessons. Do not add a
Remedy to plain Easy. Keep LPE13 to LPE20 unassigned. Schedule separate
comparisons after the corrections and CUDA qualification for the repetition
instruction, specification wording, shell Study A instruction, tool discovery,
and conditional environment instruction. Preserve the LPE3 efficiency study as
a separate question. Use the fresh no-help baseline on the qualified Pax stack
as Plain in the single-feature confirmation. E-06 uses targeted removals and a
fresh confirmation. E-07 is Easy-All. No Easy result automatically enters
M-02. Detailed proposals are in the
[continuation](docs/research/2026-12-29-satyrn-local-integration-fixes-continuation.md).

## Close the LP.5c corrections

Dated update (2026-12-29): The five corrections closed in the
[E-03 corrections](docs/research/2026-12-29-e03-lp5c-corrections.md). A later
review reopened only the Goal exhaustion classification part. Read the dated
correction in that record. Items 2 through 5 stay closed. Regrades stay
separate from original scores. A regrade keeps original validity and costs.

### Post-E-05 gate order (2026-12-29)

1. Repair terminology and reporting rules. Adopt the learner and operator terms
   in the [glossary](docs/glossary.md). Complete locally at `a29582c`.
2. Repair grader isolation and the Medium contract. Make sure that trusted
   tests read data only. Qualify correct, broken, and equivalent fixtures in
   the real sandbox. The isolation repair is integrated at `a515d85`, and the
   Easy static contract repair is integrated at `7e90951`.
3. Repair Goal attribution. Reopen only the Goal classification part of E-03.
   Complete locally in Agent `be15c7b` and Evals `a515d85`.
4. Add public-record reporting. Read `result.json` and runner state directly.
   Make sure that runner identity matches frozen expectations. Complete locally
   in Localpowers at `b59eee8`.
5. Publish E-04 and E-05 corrections and paired regrades. Keep regrades
   separate from original scores. Keep original validity and costs. Corrected
   measures and 224 scorecards are published at `f855434`. The paired regrade
   completed at `7e90951`: 271 of 272 retained submissions, 223 of 224 counted,
   with one valid original pass change (`f03679`).
6. Complete the CUDA pre-baseline qualification order before a new Easy
   baseline. Model-free runtime checks are prepared at `782b8ab`. Integration,
   CUDA execution, and separate spend approval are still required.

The retrospective event search is integrated in the
[event-search record](docs/research/2026-12-29-easy-pathology-event-search.md).
It does not change the gate order or authorize a trial.

After these repairs, do the single-feature Easy confirmation. Then do E-06 and
E-07. Medium preparation can continue in parallel. No Easy result automatically
enters M-02. Medium measurement waits for the gate order and a fresh no-help
model baseline. E-06 and E-07 are proposed references. An Easy study must not
delay independent Medium preparation. No paid trial is authorized. Detailed work is in the
[integration fixes continuation](docs/research/2026-12-29-satyrn-local-integration-fixes-continuation.md).

The LP.5c preregistered decision stands: arm C had 5/8 fixed-sample passes
against 2/8 for arm B, and it had fewer false completions. Keep all 24 slots
and the original finding record. Do not repeat the historical experiment.

Finish these corrections before another gate study:

1. Correct Goal exhaustion classification. An unrelated model fault after one
   rejection must not count as exhausted Goal retries. Exercise genuine
   exhaustion, rejection followed by success, and rejection followed by an
   unrelated fault. Prove that parser, request, wall, cleanup, and grader
   failures keep correct classifications. Keep both flags off by default.
2. Correct the results narrative. In slot 18, the public test passed before the
   only redirect. The record must not claim that the redirect repaired a
   defect.
3. Separate the launch digest, each gate-execution digest, and the final
   workspace digest. Preserve the slot 1 erratum and original result.
   Generate the next preflight identity file from the qualified manifest and
   loaded case data, not by hand. Exercise the comparison code before slot 1.
4. Resolve the public-check contract difference from slot 5. The public test
   imported a `models` package while the hidden grader read `models.py` by
   path. Align the intended file identity. Keep the hidden grader independent.
   Include both files in a regression fixture and qualify a new case revision.
5. Remove the account identifier from the public preregistration. Keep
   approval evidence in the manifest. Find the original review and build
   evidence or record the missing items. Retain fresh verification evidence at
   repair time.

Keep the false accept visible. One gate trial passed the public check and the
Goal accept, then failed the hidden grader. Goal never rejected an output. The
LP.5c experiment is evidence for a gate direction, not proof that every
completion path is safe.

Read the [LP.5c spec](docs/specs/2026-12-28-lp5c-acceptance-verification-design.md),
[plan](docs/plans/archive/2026-12-28-lp5c-acceptance-verification.md),
[preregistration](docs/research/2026-12-28-lp5c-acceptance-verification-preregistration.md),
[results](docs/research/2026-12-28-lp5c-acceptance-verification-results.md), and
[user guide](docs/acceptance-verification.md).

## Measure Medium before choosing a remedy

Post-E-05 update (2026-12-29): M-01 preparation is in
[M-01 Medium qualification preparation](docs/research/2026-12-29-m01-medium-qualification-prep.md).
The local branch `feat/m01-medium-qualification` at `0edb9f0` is the
historical r2 revision. The corrected `agentclinic-medium-r2` is integrated at
`7e90951` after grader isolation and contract checks passed. The non-counted
M-01 smoke ran on 2026-12-29. Stock was mechanically valid and failed 1/18
checks. Pax four-prompt smoke was mechanically invalid because the sequence
child process lacks `/proc/self` permission in the narrowed Linux sandbox.
Results are in
[M-01 Medium smoke results](docs/research/2026-12-29-m01-medium-smoke-results.md).
The Pax four-prompt fix runs the sequence in one sandboxed process and does not
widen `/proc`. The fresh-worker M-01 smoke passed qualification and validation;
both stock and Pax smoke trials were mechanically valid. Results are in
[M-01 Medium smoke fresh-worker results](docs/research/2026-12-29-m01-medium-smoke-fresh-results.md).
No Easy result automatically enters M-02. The M-02 plain Medium exploratory
iteration completed on 2026-12-30. It used 8 fixed slots, 4 stock and 4 Pax, on
four fresh RTX 4090 workers. Results are in
[M-02 plain Medium baseline results](docs/research/2026-12-30-m02-plain-medium-baseline-results.md).
The block had 8/8 valid trials, 0/8 passes, 23/144 checks, and 7/8 false
completions. Feature 4 held most of the cost and failure evidence. A separate
final M-02 baseline remains on the roadmap, but it is not on the critical path
for testing Medium remedies on top of Easy.

The current evidence supports two standalone Medium remedy candidates:
per-feature public acceptance and repeated successful tool-call interruption.
Measure each separately before M-05. LP.5d is the loop follow-up candidate;
replay the existing Harness repetition detector before adding a capability.

The Medium remedy plan is cumulative. Measure the Easy bundle on Medium. Freeze
that bundle as the common base for Medium remedies and both workflow
comparisons. Then carry the result into Hard. Keep plain Pax as a reference for
qualification and transfer measurement.

### Easy-to-Medium transfer

The next counted comparison is the Easy-to-Medium transfer. Compare fresh
plain Pax with Pax plus the measured Easy bundle on the same Medium task and
grader. Keep the four Medium prompts and the hidden checks fixed while adding
the Easy inputs or settings. Record the exact Easy bundle and its revision.
The E-04 Pax treatment is an available candidate. Record any differences if the
comparison uses an adapted bundle. Measure final grades, false completion,
typical resource use, and expensive failures.

Give the transfer comparison its own preregistration. The final record is
[Easy-to-Medium transfer preregistration](docs/research/2026-12-30-easy-to-medium-transfer-preregistration.md).
The owner approved n=4 per arm, the `$8` cap, and the adapted case
`agentclinic-medium-r2-easy`.

The comparison completed on 2026-12-30 with 8/8 valid slots and 0/8 passes.
Control passed 15/72 checks and treatment passed 18/72; false completions were
2/4 control and 4/4 treatment. Treatment used about 44% fewer tokens and 45%
less wall time. The adapted Easy bundle is frozen as the common base with the
mixed-evidence caveat recorded in the
[results](docs/research/2026-12-30-easy-to-medium-transfer-results.md).
M-03 established the qualified Feature edition case `agentclinic-medium-r2-feature-easy`
with the frozen Easy base. Its first four-slot control had two valid and two
mechanically invalid slots (compaction history bind fault), no passes, 10/72
all-record checks, 6/36 valid-only checks, and one false completion. All four
trials entered Features 1 to 3; only F1 and F2 ended Feature 3 successfully.
F1 and F2 entered Feature 4; only F1 ended it successfully. F2 failed with the
compaction fault during Feature 4; F3 failed with it during Feature 3; F4 hit
`request_limit` during Feature 3. Keep the original records and corrected
feature-boundary summary; report prompt entry, successful prompt end, and final
grader checks separately. Earlier feature correctness remains unknown. The
compaction history binding fault was repaired at ds4-py `0f17468` with a
regression test. The fresh repaired-stack control has 3 valid and 1 invalid
timeout slot, 0/4 passes, 19/72 all-record checks, 18/54 valid-only checks, and
2/4 false completions; the compaction fault did not recur; Feature 4 checks
passed 0/20. A later review found that the pre-fix Bonsai 2 9B native patch
seeded the presence window in `note_output`; this was active at the Satyrn
Agent non-thinking `presence_penalty=1.5` on both arms. Agent `3a7a775` patch
`0123` fixes the seed at `begin_sampling` and the canonical CUDA native
library is `645155...`; historical blocks keep their recorded native identity,
and a fresh control on the new native library is required before M-04. See the
[presence-window repair](docs/research/2026-12-30-bonsai-presence-window-repair.md)
and [M-03 results](docs/research/2026-12-30-m03-feature-edition-results.md),
[repaired control results](docs/research/2026-12-30-m03-repaired-control-results.md),
and [fault record](docs/research/2026-12-30-m03-compaction-history-fault.md).
Keep the exploratory M-02 records under their original identity. Use them for
diagnosis. If an Easy component transfers poorly, record the regression and
measure any proposed change to the bundle separately.

Freeze the measured Easy bundle as the common base for subsequent Medium
trials. Repeat the control when inputs or the stack change. Use the same Easy
base for the Superpowers reference and the Localpowers workflow comparison.
M-04 measures per-feature public acceptance (MR-1) separately from the loop
interruption follow-up (MR-2). The MR-3 repair and fresh M-03 control are
complete; MR-1 is the next M-04 quality experiment. Use a matched control with the same public check
files and change only the enforcement policy. Replay repeated successful calls
and legitimate test reruns through the existing Harness repetition detector
before adding a capability. Keep M-03a parallel on the repaired stack; do not make it a blanket M-04 dependency. If the refreshed control gives
too few opportunities for a remedy, record the evidence gap and defer that
experiment.

Later compare Localpowers with Superpowers on application correctness, workflow
compatibility, and cost. Use the original Medium prompts first, subject to
grader qualification. If the grader fails qualification, keep the original for
diagnostic runs only, repair it, and establish a fresh control.

There are three starting options:

1. Preserve the imported Medium prompts for the reference run. This gives the
   closest comparison with Mellum Worker. Use this option unless the owner
   selects another.
2. Start with the Feature edition. This records a new case identity and avoids
   a second wording experiment later. Make claims only about that edition.
3. Start with a workflow and a plain control at the same time. This gives an
   earlier product demonstration. It costs more and selects a remedy before
   diagnosis.

If the grader fails qualification, keep the original case for historical
comparison only. Repair it and establish a fresh control before a deciding
run. Keep the original prompt wording where possible.

### Grader qualification findings

Qualify the Medium grader with correct, broken, and equivalent
implementations. Include a later change that removes an earlier route. Keep
hidden execution isolated.

- Feature 2 tests parse the syntax tree for dataclass fields, seeds, and
  timestamp factories. Separate the syntax that prompt 02 requires from
  incidental restrictions. Make sure that tests override the HTTP redirect
  default where required.
- Feature 4 permits `field(default_factory=allocate_id)` when the function
  supplies stable unique integers without reuse. At Satyrn Evals `599f145`,
  `_factory_allocates_id` in `cases/agentclinic-medium/grader/_contract.py`
  requires `next(` or `count(` in the expression. It rejects the named factory.
  Qualify a corrected grader before M-02.

### Sequence and limit proof

Evals `docs/run-evals.md` gives the stock command 1,200 seconds for all four
prompts. Satyrn Agent `cli.py` reuses one runtime and stops at the first
nonzero return. Evals passes `--request-limit 200`. The installed
`ds4py/runtime.py` constructs `UsageLimits` for each run. Measure the effective
limit on each frontend. Record request counts per prompt and in total. Prove
that files and relevant history survive. Use a scripted duplicate prompt to
detect session identity problems.

If the adapter permits it, capture a read-only workspace snapshot after each
completed prompt. Run only applicable hidden checks on isolated copies after
the trial. Keep results from the agent. Make sure that capture preserves the
time budget and final grading stays unchanged. Without snapshots, M-02 can
close with final grades and observed execution stops. Mark earlier correctness
as unknown. Defer regression diagnosis and any remedy that depends on it until
comparable boundary evidence exists.

### M-02 starting sample

M-02 proposes 16 independent slots: eight stock and eight Pax through Satyrn
Agent. Balance both frontends across GPU workers. Obtain cost approval and fix
the count before the first counted slot. Keep all four prompts in one trial.
Keep all outcomes, including missing records, budget exits, and invalid runs.
Do not make a significance claim.

Report valid passes per scheduled slot and per valid slot. Give all-record and
valid-only check fractions, false completions, and failure causes. State how
the rule handles missing records. Show how many trials entered and completed
each feature. Separate skipped features from attempted failures. Count a
regression only when the same check passed earlier and failed later. Include
per-feature and total tokens, wall time, tool failures, compactions, and cost.

Use the M-02 observations to select one candidate:

| Observation from M-02 | First candidate | Evidence needed |
| --- | --- | --- |
| Missing or duplicated turns, incomplete traces | Repair the integration | A scripted four-turn run accounts for every boundary. |
| Most runs stop before Feature 3 | Separate host timeout from model budget and repeated actions | A budget study holds the task fixed and records the stop point. |
| Repeated identical calls consume the request budget | One LP.5d loop intervention | Count actual interventions, later progress, and false interruptions. |
| An earlier check passes and later fails on comparable snapshots | One cumulative public regression test at the feature boundary | An earlier pass survives later edits more often under the registered rule. |
| The agent declares completion with unmet requirements | A corrected per-feature acceptance contract | A recorded rejection precedes a repair and an independent hidden pass. |
| Requirements disappear during planning | One typed plan or task-list experiment | Trace each criterion to a test or a recorded omission. |
| Few failures recur | Publish the uncertainty | Do not invent a pathology to justify a planned capability. |

## Superpowers compatibility and comparison arms

Compatibility is a release condition. Default to a compatible workflow and
compatible Markdown. A deviation needs a short reason and a test. Do not
require identical prose or internal prompts.

| Contract | Minimum proof |
| --- | --- |
| Workflow | Show requirements, design decision, approval state, plan, task execution, verification, review, and finish in order. Preserve the upstream small-change path when applicable. Mark each omitted stage and reason. |
| Spec | Preserve purpose, design, constraints, decisions, and acceptance criteria. Keep links to the plan and evidence. |
| Plan | Keep the upstream header and its spec link, goal, architecture, and technical stack. Preserve `Global Constraints`, `Review Focus`, and each task's `Interfaces`. Keep task order, file paths, checkbox state, verification commands, expected results, and review instructions. |
| Handoff | Start Localpowers from a real upstream plan and task ledger. Resume an unfinished Localpowers plan with the pinned upstream execution skill. Both executors must identify the same next task and required checks without manual conversion. |
| Review and finish | Preserve unresolved findings, test evidence, and the branch decision. Never invent approval, commits, test passes, or a merge. |

Use upstream `docs/superpowers/specs/YYYY-MM-DD-<topic>-design.md` and
`docs/superpowers/plans/YYYY-MM-DD-<feature-name>.md` as reference paths. Honor
local `docs/specs` and `docs/plans` conventions through explicit path settings.
Keep closed plans in the project archive. Make the Markdown readable without
Localpowers.

For execution, follow the pinned resume rules. Resolve the plan workspace with
`sdd-workspace PLAN_FILE`. Preserve the plan identity on the first line of
`progress.md`. Read and write upstream `Task N: complete` entries with the
actual commit range and test evidence. Use this ledger as the handoff record.
Match each entry to the plan and Git history. Preserve rulings and open
findings. Transfer the ignored ledger separately from tracked files. Plan
checkboxes alone cannot establish completion.

M-05 uses an approved Add Complaint fixture with at least two tasks. Run two
independent trials with opposite handoff directions. Complete Task 1 with real
commits and a passing test. Use the pinned `task-done` script for inline
execution. Make sure that the recipient starts Task 2 without repeating Task 1.
Compare remaining criteria, review state, and verification commands. Refuse
automatic resume on a plan mismatch, missing approval, conflicting history, or
stale test evidence. Record each exception with the affected version,
difference, reason, user impact, and fallback.

Keep the control separate from the reference implementation:

| Arm | Same four-feature workload | Question |
| --- | --- | --- |
| Stock | Native Satyrn Agent without experiment additions | What can the existing agent do? |
| Plain Pax | Satyrn Agent through Pax with the minimum qualified coding profile | What changes when the host and tool composition change? |
| Superpowers on Pax | Plain Pax with pinned upstream skills and the explicit benchmark interaction protocol | How often does the real reference workflow complete the job? |
| Localpowers on Pax | Same coding profile with the Localpowers plugin and declared capabilities | Can deterministic transitions improve completion and preserve handoff? |

The frozen Easy bundle from the transfer comparison is the common base for
M-03, M-03a, M-05, M-06, and the later Hard transfer. Use a fresh plain Pax
control when inputs change.

M-03a records pinned skill files, activation, stage artifacts, and review
path. Use a frozen response policy for clarification and approval. Give both
workflows the same information at equivalent stages. Record unanswered
requests. A simulated reviewer is a distinct condition.

At Evals `599f145`, `runtime/attempt.py` copies the case workspace without Git
history. Qualify a disposable repository with a base commit and working branch
inside the sandbox. Keep the parent repository, credentials, and remotes out
of reach. Prove that the executor can commit tasks and pinned scripts can
record test results. Keep application inputs and hidden checks unchanged.
Record the fixture separately and use it for every arm of the product
comparison. If actual skills cannot run, report an adaptation and keep the
reference comparison open.

M-06 uses fresh plain Pax, actual Superpowers, and Localpowers trials on the
same Feature edition. The primary contrast is Localpowers against Superpowers.
Plain Pax measures the value of either workflow. Hold model, tool access,
approvals, case, hidden grader, and total resource ceilings constant. Account
for all child runs. If tools must differ, identify the comparison as a bundle.
Report application correctness and process compliance separately.

## Localpowers Pax plugin

The package names and commands below are proposals. No distribution name or
release is reserved.

Use independently buildable uv workspace members. A workspace member is a
Python distribution with its own `pyproject.toml`. Add each member when its
first consumer needs it. Keep one lock for local development and give each
wheel explicit dependency bounds.

| Distribution | Responsibility |
| --- | --- |
| `localpowers-harness` | Opt-in Python capability factories and event types. It imports Pydantic AI and Harness. Consumers can install a remedy without Pax, a Satyrn model, or the Localpowers research tools. |
| `localpowers-pax` | Pax plugin, typed settings, session lifecycle, commands, and display. It composes selected Harness capabilities. It supplies the primary Localpowers product. |
| `localpowers-core` | Shared workflow state and Superpowers-compatible artifact handling when two consumers need them. Keep this dependency free of host runtimes. Add it with the first genuine shared contract. |
| Existing Localpowers research tools | Consume exported evidence. Keep reporting, cloud scheduling, and grading out of the installed plugin. |

Create no package for a lesson that only configures an upstream capability.
Use small, separately selectable capabilities within `localpowers-harness`. Add
another distribution when it needs independent dependencies or release
ownership. Keep grading and reporting in their current owners. Keep the Evals
adapter in Evals and the ds4 launcher in Satyrn Agent. Pass workspace, process
runner, event sink, budget, and storage through explicit interfaces. Do not
require Satyrn to read a plan or use a Harness capability.

Register capabilities from Pax `Plugin.get_capabilities()`. Use the Harness
tool implementation or typed `before_tool_execute` and `after_tool_execute`
hooks for tool checks and retries. Prefer Harness repetition detection, tool
output limits, and wrap-up controls when the hypothesis fits. Observe typed
events through `AbstractCapability` or `Hooks`. Use Harness `Goal` for bounded
output verification where the public contract supports it. Bind session
resources with Pax session and conversation events and Pydantic AI run hooks.
Define reset and persistence for feature boundaries, resume, fork, and
cancellation. Evaluate native Harness planning and workflow primitives for a
specific transition. Keep user-visible commands and display in Pax. Use one
controller for the same decision in headless and interactive runs.

Give each tool and each policy one owner. Record the final capability list. A
remedy must compose with the installed Coder and Satyrn Agent setup and use
native cancellation, timeout, and resource cleanup. Keep raw tool arguments and
output in local evidence only. Export small typed records for observation,
decision, recovery, and budget.

Build the wheels in clean environments. Prove a Harness capability with a
scripted model without Pax. Prove plugin load, deliberate activation, recovery,
and cleanup in plain Pax. Repeat through Satyrn Agent via Pax and the Evals
entry point. Cover normal calls, missing opportunities, false triggers,
cancellation, and required session transitions. Record wheel identity,
effective configuration, and capability identity before a CUDA trial. Preserve
Markdown handoff in both directions for the workflow package. Publish only
after separate approval.

Connect to the installed Pax host after reading its plugin guide and
`builtin_plugins/coder.py`. Pin the runtime that loads the plugin. Resolve one
immutable profile and refuse missing required components. Record plugin
version, settings digest, and component IDs. Keep feature state outside a
short-lived run. Allocate new counters for each attempt. Inventory final
capabilities and tools, assign one owner to each, and do not install duplicate
shell, context, skill, or verification providers. Route interactive commands
and explicit headless input to the same typed controller. Use display callbacks
for display only. No UI callback decides whether a feature passed. Test the
plugin loader and event dispatch, then exercise the CLI with a scripted model.

Three candidate capabilities start from M-02 evidence:

| Capability | Connection | Evidence that can disprove value |
| --- | --- | --- |
| Artifact handoff | Read current plan and revision in core. Add a narrow status tool through Harness. Emit a proposed `HandoffResolved` event with task ID and revision. | A second host chooses a different task or loses a required test. |
| Verification state | Observe file writes with `Hooks` and `FileWrittenEvent` where supported. Invalidate stale evidence. Use a revision digest to detect edits outside that event stream. Emit a proposed `VerificationInvalidated` event. | An old passing result permits completion after a change, or a harmless edit causes repeated work. |
| Feature review | Pass approved criteria and revision to an independent read-only reviewer. Return typed findings to a bounded repair transition. Emit a proposed `ReviewResolved` event. | Review misses a regression, spends the budget, or repeats a resolved finding. |

Map typed Harness events to the public Evals schema through the adapter. Do not
infer intervention from a status message. Keep event payloads small and exclude
prompts, source text, private paths, and raw command output.

## Integration gaps

Use the [local integration fixes report](docs/research/2026-12-26-satyrn-local-integration-fixes.md)
as the index. Preserve historical snapshots. Read the
[dated continuation](docs/research/2026-12-29-satyrn-local-integration-fixes-continuation.md)
for the post-E-05 upstream work index, current commit state, and open checks.
Link the [input backlog](docs/research/2026-12-27-case-agent-inputs-backlog.md)
and [effective configuration record](docs/research/2026-12-27-effective-configuration-evidence.md).
Keep only the dependency and exit criterion here.

For each gap, record the owner, affected revision, reproduction, expected
behavior, observed behavior, blocked arm, and upstream reference. Prepare the
approved fix in an isolated local branch of the owning repository. Run focused
execution tests, quality gates, and review. Record the disposition. Integrate
the reviewed commit locally under project approval rules. Prove the real
cross-repository path again. Record implementation commit, integration tip,
installed dependency, smoke evidence, and remaining limits. Update `PATHS.md`
when qualified pins change. Keep local integration and upstream delivery as
separate states.

| Gap or proof | Owner | Required demonstration |
| --- | --- | --- |
| Pax launch and sequence | Satyrn Agent, Evals, and ds4-py where needed | Prove explicit Pax selection for one prompt in Evals. Prove four ordered prompts in one conversation, history continuity, and a fresh next trial. Test duplicate prompt and first-error stop separately. |
| Explicit plugin selection | Satyrn Agent and Evals | A clean profile selects only declared plugins, rules, and skills. A missing component fails preflight. |
| Command and trace parity | Evals and Agent | Both hosts record actual tools, plugin versions, capability IDs, effective arguments, usage, errors, child cost, and cleanup. |
| Completion follow-ups | Satyrn Agent | Exercise a real follow-up and a no-op case before LPE12. Do not silently drop an unsupported flag. |
| GPU placement and isolation | Evals and RunPod operator | Resolve the physical device granted to Nono. Inspect Evals #86 and #87. Prove native CUDA separately from llama.cpp. |
| Preregistered runner and scorecards | Evals and Localpowers | Generate preflight identities. Resume only unstarted slots. Distinguish block IDs and audit all missing and invalid public records. |
| Grader isolation and contract | Satyrn Evals | Trusted tests read data only. Correct, broken, and equivalent fixtures give the expected grades in the real sandbox. Repair the Easy static contract checks for retained valid forms before regrade. |
| Goal exhaustion attribution | Satyrn Agent and Evals | Scripted mixed retries retain their cause through the public record. |
| Public-record reporting and runner identity | Evals and Localpowers | Audit planned trials from public records and runner state. Match weights, host, profiles, native library, sources, case, inputs, tools, sampling, and command to frozen expectations. |
| Case composition | Satyrn Evals | Resolve a pinned source case plus declared changes. Reproduce published cases byte for byte. |
| CUDA worker variation and seed controls | Evals, Satyrn Agent, and ds4-py | Explain or bound worker variation. Record requested and effective seed and sampling evidence for every trial. |
| Shell presentation and command outcomes | Pydantic AI Harness, Pax, Satyrn Agent, Satyrn Evals, and Localpowers | Keep Study A instruction and Study B compact result separate. Preserve output, exit status, truncation, job metadata, and retrieval details. Record command exit, tool result, process state, and final response separately. |
| Final-request and wrap-up telemetry | Satyrn Agent, ds4-py, and Satyrn Evals | Capture the last request, wrap-up event, completion reason, and actual tool availability on both frontends. Keep original validity labels. |
| Minimal-launch loop detector and tool availability | Pax, Satyrn Agent, ds4-py, and Satyrn Evals | Examine the existing loop nudge before a new controller. Compare tool names and schemas. Test the `list_files` and `grep` allowlist change with fixed instructions. |
| CUDA pre-baseline qualification | Evals, Satyrn Agent, ds4-py, and Localpowers | Examine a clean sandbox per worker, interpreter and package origins, runtime identity, and one clean launch per frontend before a new Easy baseline. Model-free runtime checks are prepared at `782b8ab` and await integration and CUDA execution. |

Current local state: Localpowers `main` includes the terms, evidence rules,
reporting CLI, runner identity checks, acceptance checks through `b59eee8`,
regrade review `f855434`, retrospective event-search merge `1bec288`, M-01
qualification, and the exploratory M-02 plain Medium baseline. Branch
`feat/model-free-runtime-checks` at `782b8ab` is prepared locally and not
integrated. Satyrn Evals integration is at `d3d01cc` (code `c9ae111`) after
the PR #113 sync. Satyrn Agent integration is at `caaaadd` with the local Pax
in-process sequence fix and PR #111/#120. ds4-py integration is at `93e3a8b`
after the PR #98 sync. The Satyrn Agent lock pins public ds4-py `8b382dc`;
local runs use the reviewed `93e3a8b` overlay. Read the
[continuation](docs/research/2026-12-29-satyrn-local-integration-fixes-continuation.md)
for verification facts and missing report items.

Agent PR 75 and quickstart PR 97 provide the Pax frontend and single headless
prompt. Agent PR 112 describes the stock sequence. At Evals `599f145`,
`sandbox/agent.py` selects stock for both command forms. At Agent `63427f7`,
`cli.py` dispatches Pax before the stock sequence handler. The installed
`ds4py/pax_launcher.py` passes one prompt or prompt file. Do not assume that
`--ui pax` processes a sequence file or rejects it. The normal launcher selects
`--minimal -x ds4`. A case extension alone does not select a Pax plugin.
Reproduce these limits after each integration update.

## RunPod standard for Easy repeats and Medium

Use RunPod for the proposed Easy repeats and Medium. Keep smoke, qualification,
and counted samples separate. A cloud plan gives no authority to spend money.
Before provisioning, present the GPU, image, region, storage class, expected
hours, price, maximum spend, and shutdown owner. Obtain approval for local code
and data transfer.

### CUDA artifact and runtime

Use the artifact in Satyrn Agent `63427f7` for E-04, E-05, and Medium. The
native CUDA backend accepts only `PTQ1_0` for this model. Keep the Metal
`PQ2_0` profile with the Mac evidence.

- Source: `prism-ml/Ternary-Bonsai-2-9B-gguf` at
  `82265ccc78ddaac4700286a35e9badcc32376dd9`
- File: `Ternary-Bonsai-2-9B-PTQ1_0.gguf`
- Size: 1,997,486,976 bytes
- SHA-256:
  `3561df7ac7d26a71ffa991ac2db740b10841c3a350aa2676ccd3ff5d428b4e8b`

Obtain approval for a separate CUDA profile before preload. Match file digest,
context limit, and native `libds4.so` to the qualified configuration. Prove
CUDA execution inside the Evals sandbox on both frontends. At Agent `63427f7`,
`eval_events.py` can report the first visible GPU name or a generic name. Match
the trial process to the assigned GPU UUID independently. Stop before
collection if any identity differs.

### Efficiency

- Keep one warm pod for the pilot and start a fresh agent process for each
  trial. Never carry model session state across trials.
- Store approved weights on persistent storage by digest. Use local disk for
  permission-sensitive caches and execution.
- Measure Nix substitution, native build, weight transfer, model load,
  generation, grading, evidence fetch, and idle time separately.
- Give each slot an isolated writable directory. Share only immutable inputs.
  Keep the four feature prompts sequential. Balance GPU placement across arms.
- Consider a prebuilt image only when measured startup cost justifies its
  maintenance. Consider parallel pods only after deterministic slot assignment
  and recovery work exist.

### Speed

- Report elapsed time to first valid result, valid trials per hour, and startup
  time separate from inference time. Make no speed claim without comparable
  timings.
- Keep long trials independent of the control connection. A short exec API
  limit must not stop or corrupt a counted slot.
- Use one GPU SKU and one driver target. Disable automatic substitution for
  counted trials.

### Cost and parallel workers

- Estimate cost from separate smoke trials. Fix the counted sample size before
  the first counted slot. Keep all outcomes, including missing records, budget
  exits, and invalid runs.
- Include storage, transfer, failed provisioning, idle time, and teardown in
  cost. Report cost per valid trial. If no trial is valid, report total cost
  and the failure.
- Make sure that the pod terminates and no residual volume charges remain.
  Never delete a shared volume as routine cleanup.
- Qualify one worker first. Pilot two to four identical on-demand pods with one
  GPU each. Pin exact GPU model, compute capability, driver policy, image
  digest, and native build. Record each GPU UUID privately. Requalify on
  resume. Do not substitute another GPU type silently.
- Use a different evidence root and lease for each worker. At `c1f62b5`,
  `find_pod` in `pod.py` selects the first matching pod. Use a unique
  `RP_POD_PREFIX` per worker for commands that use this function. On a shared
  volume, `rps fetch` can copy all workers. Isolate each campaign and use an
  approved local destination outside Git.
- For E-04, assign A and B to stock plain and stock collection. Assign C and D
  to Pax plain and Pax collection. An example four-worker schedule uses ABCD,
  BCDA, CDAB, DABC, DCBA, ADCB, BADC, CBAD. Each string is one round. Each
  worker sees each cell twice. Freeze the allocation before the run. For
  two-arm lessons, balance treatment order within each GPU. Let independent
  lessons overlap. Keep all prompts of one trial in one process and one private
  workspace. Do not assign a lesson permanently to one GPU.
- Estimate GPU cost as the sum of billable hours times the hourly rate for each
  worker. Add storage and transfer. Compare pilot median and slow-case budgets.
  Show the cap, stop rule, and maximum simultaneous pods. If the cap stops a
  block, report it incomplete. Never count an unstarted slot as a replacement.
- Compare two processes on a large GPU only in a separate throughput pilot.
  Measure contention, memory, timeout rate, grade distribution, and cost per
  valid result. Keep one trial per GPU for deciding comparisons until isolation
  and comparable timing are demonstrated. Parallelism can reduce elapsed time
  while increasing total cost.

### Trustworthiness

- Make sure that grading, prompt continuity, session identity, time budget,
  and measurement work before collecting counted results. Use a scripted
  duplicate prompt to detect session identity problems. Measure request limits
  per prompt and in total.
- Capture a read-only workspace snapshot after each completed prompt when the
  adapter permits it. Run applicable hidden checks offline against isolated
  copies after the trial. Do not return hidden results to the agent. Prove that
  snapshots preserve the time budget and keep final grading unchanged. If
  snapshots are unavailable, mark earlier correctness as unknown.
- Keep the reviewed integration revision and pinned trial tree separate. A
  public Evals clone can lack the local Medium case, Satyrn Agent branch,
  native binaries, or ds4 dependency. Make sure setup warnings, checkouts, and
  locked dependencies match the approved identity. Do not let a restart update
  the trial tree.
- Record wheel, native library, model, case, host profile, and source digests.
  Prove which code runs before selecting a hook. The LP.5c reference used a
  Harness wheel that differs from the newer Pydantic AI checkout, and a ds4-py
  wheel that lacks later integration work.
- Read the Satyrn Evals cache guide. PR #106 merged as `6ec5e851` and populates
  the public `satyrn-evals` Cachix cache from trusted Linux CI. The cache covers
  the pinned llama.cpp build. Satyrn Agent native CUDA needs separate proof.
  Record substitutions and local builds. Keep private source, tokens, and raw
  evidence out of public outputs.
- Treat the Hixi companion at `c1f62b5` as an operations reference. Establish
  permission before copying or distributing its code because the repository
  states no license. Satyrn Evals still owns trial execution. Find where
  `fetch.py` places the run root, compare remote and local hashes, and prove
  local report generation.
- Stage the complete Evals run root under `<volume>/runs/<campaign>/<worker>/`.
  Include `runs/`, `workspaces/`, slot logs, preflight records, and manifests.
  Compare hashes after retrieval. Run the local report against the retrieved
  worker root.
- Use `rps doctor` only after spend approval because it creates billable
  resources. Make sure device nodes, driver libraries, writable delegated cgroup
  v2, disk, and toolchain exist. Prove Nono and native offload on the exact
  GPU.
- Keep a durable slot record. Keep a crashed counted slot under the registered
  rule. Separate a diagnostic replay from a new counted trial.
- Measure a cold provision, a restart with the same weights, and a second fresh
  trial on a warm pod. Record queue, provisioning, substitution, native build,
  weight transfer, model load, generation, grading, fetch, and idle time.

M-01 is complete only when the Medium case, grader, prompt sequence, host
profile, native runtime, evidence retrieval, and shutdown path are qualified
and the operations report has measured startup time and cost.

## Shared records and streams

- LP.4 Deterministic Pi extensions stays held until Satyrn Agent and Pax host
  work is ready.
- LP.6 Low-level ds4 experiments stays deferred.
- LP.7 Superpowers compatibility continues across cycles. Keep artifact formats
  compatible and test against the local Superpowers checkout.
- Learning Center work publishes each measured lesson with its case,
  configuration, evidence, limits, and reproduction steps.
- Easy lesson records remain in the [Lessons index](docs/lessons/README.md).
  The [Easy deep analysis](docs/research/2026-12-28-lpe-easy-deep-analysis.md),
  collection [n=4 preregistration](docs/research/2026-12-28-lpe-easy-collection-preregistration.md),
  [n=4 results](docs/research/2026-12-28-lpe-easy-collection-results.md),
  [n=8 preregistration](docs/research/2026-12-28-lpe-easy-collection-n8-preregistration.md),
  and [n=8 results](docs/research/2026-12-28-lpe-easy-collection-n8-results.md)
  are the supporting records.

## Satyrn Evals gap workstream

Localpowers work must drive these Satyrn Evals changes. Each item belongs in
its own Satyrn Evals issue and review cycle.

| Gap | Satyrn Evals issue or source |
| --- | --- |
| Verifier isolation and hidden-grader protection | `#29` |
| Same-user process environment isolation | `#33` |
| Darwin quality gate | `#64` |
| Container host guide | `#69` |
| Satyrn Agent support and headless metadata | `#59`, `satyrn-agent#101` |
| Pax agent support, host profile, trace adapter, and ACP path | `#75` (open, held), related `satyrn-agent#54` |
| Prompt sequences and extension, skill, and approval policy | `#60`, case inputs ADR 0012 |
| Pi JSONL session converter and sanitizer | `#61` |
| Manifest license and permission state | `#63` |
| Suite grouping and dependency metadata | `#65` |
| Lazy import rule for phase graders | `#62` |
| Multiple models and repeated arms | `#47` (closed by PR #57), arm comparison `#72` |
| Trace throughput and budget metrics | `#68` |
| Arm matrix, repeat comparison, and decision report | `#72` |
| Step success, scripted-model workflow test, and snapshot replay | `#74` |
| Raw evidence index and retention policy | Localpowers [evidence index](docs/research/2026-12-25-ai-dev-workshop-evidence-index.md), Satyrn Evals `#73` |
| Inference model-load qualification and early server exit | `#77` (closed, the fail-fast is in PR #91, the `check-inference` command stays open) |
| Prompt sequence execution in Satyrn Agent and repeated-prompt session keys in ds4-py | `satyrn-agent#112` and the ds4-py branch `fix/restore-repeated-message` (no issue) |
| Case-declared Pi and Satyrn Agent extensions, skills, and context | [Case agent inputs backlog](docs/research/2026-12-27-case-agent-inputs-backlog.md), implementation on feature branches |
| Phase 2 grader correctness and starting-line evidence | [Consolidated review](docs/research/2026-12-27-learning-center-consolidated-review.md), LP.3b |

## Cycle rules

- Each cycle needs a human decision before implementation.
- Write or draft user documentation between the spec and the plan, then update
  it after implementation.
- Do not create GitHub issues until the user asks. Record proposed cycles and
  follow-ups in the report or research record, then file them later.
- Do not make a comparative claim without preregistration.
- Do not put raw telemetry, full prompts, or large trial output into Git.
- Keep Superpowers artifact formats and workflow as a compatibility target and
  release condition. Record each exception with a reason and a test.
- Use the Testing Value Gate before adding a test.
- Record model roles and pin changes in `PATHS.md`.
- Do not reuse a historical baseline under a changed agent policy or case hash.
  Give each configuration an explicit identity.
- Do not use a RunPod result as a baseline until the case, host, runtime,
  grader, and evidence identities match the comparison.
- Use two reviews before cycle closure with a fresh reviewer under the project
  model policy:
  1. Use `pr-review-loop` on the open pull request before human review. Record
     the reviewed revision, findings, corrections, and dispositions. Repeat
     after changes to a reviewed pull request. For local work without a pull
     request, record the limitation and use the review criteria locally. For
     uncommitted work, give both reviewers the base commit, each file path, and
     the SHA-256 digest of its contents. Record these identifiers with each
     verdict. Leave formal pull request review pending.
  2. Use `superpowers:requesting-code-review` for an independent closing review
     of the revised work. Give the reviewer the requirements, exact revision,
     spec, plan, guide, and evidence locations. Do not supply the first verdict
     as a premise. For research cycles, supply the preregistration and
     recompute the decision from raw records. Compare fixed and valid
     denominators, intervention order, configuration identities, and cost.
     Examine public claims and closure evidence.
- Record each finding and disposition. Resolve blocking findings before closure.
  If a correction changes a reviewed result, repeat the affected reviews.

## Decisions for the owner

The owner approved the E-04 and E-05 counted campaigns. Those decisions stay
in the [E-04](docs/research/2026-12-29-e04-cuda-controls-results.md) and
[E-05](docs/research/2026-12-29-e05-easy-lesson-repeats-results.md) records.
The open decisions are:

1. Terminology and reporting rules are implemented locally and integrated
   locally in Localpowers at `a29582c`. The proposal remains open for Satyrn
   Evals.
2. Grader isolation, the corrected `agentclinic-medium-r2` contract, and the
   Easy static contract repair are implemented locally and integrated locally
   in Satyrn Evals at `7e90951`.
3. The E-03 Goal attribution repair is implemented locally and integrated
   locally in the Satyrn Agent and Satyrn Evals integration worktrees at
   `be15c7b` and `a515d85`.
4. The public-record reporting CLI slice and runner identity checks are
   implemented locally and integrated locally in Localpowers at `a29582c`
   (through `b59eee8`).
5. The corrected E-04 and E-05 measures and scorecards are published at
   `f855434`. The paired regrade completed at `7e90951`: 271 of 272 retained
   submissions and 223 of 224 counted, with one valid original pass change
   (`f03679`) and slot 111 missing. Keep original validity and costs visible.
6. Approve separate cost for the single-feature Easy confirmation after the
   corrections. Fix its sample size and cap before the first counted trial.
7. Approve separate cost and sample sizes for E-06 and E-07 after
   single-feature readiness. Select the counted pairs or defer them
   explicitly.
8. Use the imported Medium prompts first, or start with the Feature edition
   first? The recommendation is the imported prompts, subject to grader
   qualification.
9. M-01 qualification and the exploratory M-02 iteration are complete. Approve
   the final M-02 baseline and the Easy-to-Medium transfer preregistration,
   sample, GPU, maximum spend, and shutdown owner. No Easy result automatically
   enters M-02.
10. LP.5d is promoted to the separate M-04 loop follow-up after the repaired
    M-03 control and sufficient observed opportunities; it is not combined with
    the per-feature acceptance remedy and does not run ahead of the refreshed
    Medium control.
11. Approve the separate shell Study A instruction and Study B Harness/Pax
    result presentation work. Do not combine them in the first comparison.
    Approve the command-outcome evidence contract before event-derived reporting
    CLI measures.
12. Approve the existing loop-detector and tool-availability investigation,
    final-request and wrap-up capture, and the Easy follow-up studies. Preserve
    the LPE3 efficiency study. Leave LPE13 to LPE20 unassigned.
13. Approve the CUDA pre-baseline qualification order and the single-feature
    comparison after the corrections and paired regrades. Fix any separate
    cost and cap before the first counted trial. No paid trial is authorized.
