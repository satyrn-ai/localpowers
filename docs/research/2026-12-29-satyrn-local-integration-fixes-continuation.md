# Satyrn local integration fixes continuation

- Date: 2026-12-29
- Continuation of [Satyrn local integration fixes](2026-12-26-satyrn-local-integration-fixes.md).
- Scope: upstream work index after E-05. This record keeps four states separate:
  proposed, implemented locally, integrated locally, and delivered upstream.
- Authority: this record gives no approval to spend, provision, upload, file
  issues, push, or merge.

## Local state

| Repository | Branch or worktree | Commit | State |
| --- | --- | --- | --- |
| Localpowers | `main` | `857bacd` | `73659f8` adds the summary-based audit and reporting CLI. `857bacd` updates `PATHS.md` for the Pax sequence launcher fix. Local only. |
| Satyrn Evals integration | `integration-agentclinic` worktree | `400066d` | Integration tip. The post-E-05 reporting work changes no Satyrn Evals source. |
| Satyrn Evals Medium branch | local branch `feat/m01-medium-qualification` | `0edb9f0` | Holds the `agentclinic-medium-r2` grader revision. Held. Not integrated. |
| Satyrn Agent integration | `integration-agentclinic` worktree | `cf16f29` | Local Pax sequence launcher fix. The parent process stays for a sequence. Unsupported builds fail explicitly. Not upstream. |
| ds4-py integration | `integration-agentclinic` worktree | `caa0efa` | Adds `CapabilityAgentExtension`, `compose_capabilities()`, and Pax prompt sequence support. |
| Satyrn Agent lock | `satyrn-agent` integration worktree | `fb813a8` | The lock still names `fb813a8eef1d5f2c444bedc84b5bc289e81eb7be`. This locked launcher lacks sequence support. |

## Status terms

- Proposed: recorded in this index. No implementation exists. The owning
  project must approve the cycle.
- Implemented locally: code or documents exist on a local branch or worktree.
- Integrated locally: a reviewed change is on a local integration branch or
  Localpowers `main`.
- Delivered upstream: a change is on a public upstream branch or merged
  upstream.

None of the post-E-05 items in this record is delivered upstream.

| Work item | Proposed owner | Local implementation | Local integration | Upstream delivery |
| --- | --- | --- | --- | --- |
| Terms and reporting rules | Satyrn Evals | Localpowers glossary and SDD in this change | Localpowers `main` after this commit | None |
| Grader isolation and Medium contract | Satyrn Evals | Medium r2 on held branch `0edb9f0`. Isolation repair has no implementation. | None | None |
| Goal exhaustion attribution | Satyrn Agent and Satyrn Evals | None | None | None |
| Public-record reporting CLI and runner identity | Satyrn Evals and Localpowers | Localpowers summary CLI at `73659f8`. Public-record slice has no implementation. | Localpowers `main` at `73659f8` | None |
| Permanent evaluation and budget-index rules | Satyrn Evals and Localpowers | Localpowers SDD, glossary, and partial summary CLI support | Localpowers `main` after this commit | None |
| Automated acceptance checks | Localpowers and Satyrn Evals | None | None | None |
| Case composition study | Satyrn Evals | None | None | None |
| Pax sequence launcher and ds4-py pin | Satyrn Agent, ds4-py, and Satyrn Evals | Agent `cf16f29` and ds4-py `caa0efa` | Local integration worktrees | None. The Agent lock still names `fb813a8`. |
| CUDA worker variation and seed controls | Satyrn Evals, Satyrn Agent, and ds4-py | None | None | None |

## Terms proposal

Status: proposed for Satyrn Evals. Implemented locally and integrated locally
in Localpowers in this change. Delivered upstream: no. Localpowers adopted the
learner and operator terms in the [glossary](../glossary.md) and the evidence
rules in [SDD](../sdd.md).

The proposal defines these shared terms and fields:

| Term or field | Proposed Satyrn Evals meaning |
| --- | --- |
| Trial and repeat | A trial is one execution of one case with one configuration. A repeat is another planned execution under that configuration. A public record is the authoritative JSON result. |
| Planned trial | One entry in the schedule. Give it a stable ID before execution. Link the entry to the run ID when available. Distinguish unstarted, started without a record, and recorded. |
| Arm and CLI arm label | An arm is a configuration under comparison on the same case and grader. The `--arm` label is metadata. It cannot establish comparability. |
| Control and treatment | The control is the reference condition. The treatment is the change under study. A control can contain assistance. |
| Worker | The execution resource assigned to a planned trial. Keep the worker identifier separate from the physical device identity. |
| Experiment and comparison | Reuse the Pydantic term for a dataset evaluation. A comparison can link several evaluations through an explicit design. |
| Case manifest and evidence manifest | Reserve the case manifest for approved cases and hashes. An evidence manifest lists retained files, sizes, and hashes. |
| Fixture proof, host qualification, and smoke trial | Use `qualify` for the known-good and known-broken fixture proof. Test the host separately. A smoke trial exercises the live path outside the counted sample. |

Use `known-good baseline` and `known-broken baseline` for fixtures. Use
`no-help model baseline` for the Localpowers starting measurement. Call the
reference in E-05 the control. Replace `result record` and `trial record` with
`public record` when the text means `result.json`. Preserve `block_id` and
`slot` for runner compatibility.

Keep lesson, Feature, and Stage in Localpowers. Use Plain and Remedy for new
historical Easy displays. Keep `LPE Easy collection` as a searchable alias.
Satyrn Agent `--remediations minimum` selects a different deterministic policy.
Leave it off for Easy.

## Grader isolation and Medium contract fixes

Status: proposed for Satyrn Evals. The Medium branch `0edb9f0` implements the
r2 contract revision locally. It is held and not integrated. The isolation
repair has no local implementation.

At Satyrn Evals `400066d`, examine
`cases/agentclinic-workshop-01-complaints-board/grader/_contract.py:93-106`
and all derived cases. At `0edb9f0`, examine
`cases/agentclinic-medium-r2/grader/_contract.py:287-301`. Both execute
evaluated Python in trusted pytest. A distinct module name changes import
resolution only. Follow `docs/run-evals.md:234-242` and
`docs/specs/2026-12-25-verifier-isolation-design.md:37-48`.

Keep application code in the application sandbox. Use the HTTP interface and
read workspace files as data. If a runtime model check needs another probe,
qualify a separate restricted execution path. Keep the grader and its decisions
outside that path. Prove isolation through the same fixture and trial
machinery. Hold integration of the Medium branch and paid grading until this
proof passes.

Correct these contract items before counting Medium:

- Prompt 02 specifies a dataclass and fresh UTC timestamps. The isolated
  contract check accepted an ordinary class with separate, fixed, non-UTC
  timestamp objects. Decide which syntax the contract requires. Document the
  decision about `__post_init__`. Preserve the original prompts for the first
  comparison.
- A displayed ISO timestamp with a time suffix failed the date matcher. Include
  correct and incorrect dates. Disable redirect following when the test
  examines the original response status.
- Keep named ID factories, keyword seeds, appended seeds, unique stable IDs,
  and loss of an earlier route in the fixture matrix. Include a later
  regression and negative fixtures. Keep the known-good and known-broken
  fixture proof separate from this broader evidence.

The local Medium branch revision `agentclinic-medium-r2` has case hash
`8613af08c40a267343eebd85bd40322131f4dcc337668c0b4b17550660deaa31`.
The branch replaces source-syntax checks in Feature 2 and Feature 4 with runtime
behavior checks. It accepts a named ID factory, a timestamp set in
`__post_init__`, keyword seeds, and a list append. It rejects a naive timestamp,
duplicate or missing IDs, and a later edit that removes an earlier route. The
branch qualification and its 6 grader tests passed. The full Satyrn Evals
suite passed 811 tests with 22 skipped and 34 subtests. Keep the branch held
until the isolation proof passes.

Regrade inventory facts:

- E-04: 32 planned trials, 32 public records, 32 verifier workspaces, 0 launch
  digest files, 0 final digest files, and 32 of 32 run IDs match the worker
  summaries.
- E-05: 192 planned trials, 192 public records, 192 verifier workspaces, 192
  launch digest files, 192 final digest files, and 192 of 192 run IDs match the
  worker summaries.
- Mac `lpe-easy-collection-n4`: 8 public records and 8 workspaces, with no
  launch or final digest files.
- Mac `lpe-easy-collection-n8`: 16 public records and 16 workspaces, with no
  launch or final digest files.
- `lp5c-acceptance-n8`: 24 public records and 24 workspaces, with no launch or
  final digest files.
- Four exploratory roots have a run directory but no top-level `result.json`:
  `e04-pax-local-smoke-2026-12-28`, `lpe2-name-layout-n2-2026-12-28`,
  `lpe2-name-layout-n4-2026-12-28`, and `lpe5-quiet-pytest-2026-12-27`.
  `satyrn-agent-workshop-n6-2026-12-27` has 14 run directories and 13 top-level
  public records. Give these roots a separate disposition before a claim covers
  every historical submission.

Regrade isolated copies without inference. Keep the original public record,
original validity, and original costs. Write a linked, separate assessment with
the original run ID, workspace identity, revised case and grader hashes, and
each changed check. Do not count a regrade as a new trial. Report missing
submissions explicitly. Repeat inference only for affected claims that need
fresh evidence. A changed task input needs a fresh comparison.

## Goal exhaustion attribution

Status: proposed for Satyrn Agent and Satyrn Evals. The Goal classification
part of E-03 is reopened. No fix for the mixed-cause defect exists locally.
Read the dated correction in
[E-03 LP5c corrections](2026-12-29-e03-lp5c-corrections.md#dated-correction-2026-12-29).

At Satyrn Agent `30171e0`,
`src/satyrn_agent/capabilities/acceptance.py:391-403` examines the shared
output limit, last cause, and any prior rejection. Pydantic AI shares the limit
across output failures. Satyrn Evals `runtime/attempt.py:454-457,485-488` can
treat exit 1 with this event as a mechanically valid failure.

A scripted review used the installed Agent capabilities, a streaming Pydantic
AI FunctionModel, a failing public command, and two permitted output retries.
No live model ran. Three rejected answers emitted `goal_exhausted` after three
rejections. Two empty responses then one rejected answer emitted
`goal_exhausted` after one rejection. One rejected answer, one empty response,
then one rejected answer emitted `goal_exhausted` after two rejections. One
rejected answer then two empty responses emitted no `goal_exhausted` event.

The fix must attribute each consumed output retry and terminal refusal to its
source within the current run. Emit `goal_exhausted` only when Goal accounts for
the complete exhaustion. Preserve unknown and mixed causes as agent failures.
Test another output validator, rejection followed by success, parser and request
failures, and state reset between prompts. Assert the event sequence, exit
status, and resulting Satyrn Evals public record. Keep both flags off by
default. LP.5c had zero Goal rejections. This defect did not determine the
historical LP.5c verdict.

## Public-record reporting CLI and runner identity checks

Status: implemented locally and integrated locally in Localpowers at `73659f8`.
The interface is an intermediate summary-based CLI. Direct public-record
reads, the runner identity checks, and the Satyrn Evals commands are proposed.
No Satyrn Evals source change exists.

The local CLI is in `src/localpowers/audit.py` with the entry point
`python -m localpowers`. The design is
[evaluation reporting CLI design](../specs/2026-12-29-reporting-cli-design.md),
the active plan is [reporting CLI plan](../plans/2026-12-29-reporting-cli.md),
and the user guide is [evaluation reporting CLI](../reporting-cli.md).

The current CLI reads one design plan directory and one evidence root. It
reconciles scheduled positions with worker summaries. It reports quality,
resource use, and expensive failures together. It writes no file. The 35 local
tests passed. Static checks and the strict site build passed. Independent
checks on the 224 E-04 and E-05 summaries matched all 28 groups, the pass and
check counts, the resource totals and medians, and all 12 equal-weight budget
indices. The full CLI review did not return a usable verdict within provider
limits. Keep the formal review open.

The current CLI reads summaries. The public records remain authoritative. An
audit of summaries cannot prove that the corresponding public records exist.
E-04 lacks the follow-up measure in all 32 summaries. E-05 includes a verifier
failure with no check observations. Preserve these gaps.

The next slice must read public records and runner state directly. Use the
current runner schedule and Satyrn Evals public records. Keep lesson
interpretation separate. Propose the generic calculation, schedule
reconciliation, and audit contract to Satyrn Evals. Reuse Evals record
validation. Avoid two permanent implementations of the arithmetic.

Satyrn Evals `runtime/report.py:104-149,181-222` discovers existing records,
uses valid-only rates, and ranks arms per case. Directory enumeration cannot
establish an absent scheduled trial. Preserve the existing command for
compatible consumers. Prototype these proposed commands:

```text
satyrn-evals compare --design DESIGN --run-root ROOT
satyrn-evals audit --design DESIGN --run-root ROOT
```

Support several worker roots and a read-only evidence index. Bind every
planned trial to its comparison, block, position, case ID and hash, grading
contract, configuration, worker, and seed. Match by stable IDs. Reject
duplicate or unexpected links. Keep absent, incomplete, and invalid states
distinct. Allow comparison across case IDs only through a declared comparison
with the same qualified task and grading contract. Preserve each case identity.
Never silently join blocks by arm label.

The runner at `src/localpowers/runner.py:99-141` examines the model name but
omits the supplied weights digest. Compare the actual weights, host and model
profiles, native library, installed sources, case, instruction, inputs,
effective tools, sampling, and command against frozen expectations. Make
missing required evidence a preflight failure. Freeze the approved schedule and
design digest before the first counted trial. Record a dated exception if proof
is unavailable. Never silently substitute declared values for observed
settings.

Emit versioned JSON first. Generate all tables and directional statements from
that JSON. Use the same data for the scorecard. Include numerator, denominator,
population, unit, missing count, aggregation, and metric direction. Return a
failing audit for contradictory claims. Keep an incomplete comparison out of
automatic rankings. Never publish host paths, GPU UUIDs, prompts, or raw logs.

## Permanent evaluation and budget-index rules

Status: implemented locally and integrated locally in the
[glossary](../glossary.md) and [SDD](../sdd.md) in this change. The Localpowers
summary CLI implements part of these rules. Automation and enforcement in
Satyrn Evals remain proposed. Delivered upstream: no.

Always report typical behavior and expensive failures together. A table with
only medians is incomplete. A faster failed attempt cannot earn an efficiency
verdict.

- Quality includes valid passes per planned trial, valid passes per valid
  trial, fixed and valid check fractions, per-check outcomes, and earlier
  regressions. Show invalid counts by cause. Keep an unobserved check separate
  from a failed check. Show missing records and unstarted trials.
- For all recorded trials and valid trials separately, give median, total,
  maximum, and coverage for input, output, and total tokens, turns, requests,
  tool calls, errors, compactions, and elapsed seconds. Show the cost of invalid
  trials and the largest contributors. At eight trials, show ordered values or
  the range. Avoid precise tail percentile claims with a small sample.
- Include total resources across all attempts per valid pass. With zero passes,
  report this ratio as undefined. Report the actual total expenditure. Keep
  initialization, idle time, billing, and parallel campaign elapsed time
  separate from summed trial seconds.
- Measure peak context occupancy separately. Cumulative tokens do not measure
  peak occupancy. Keep truncation, overflow, timeouts, and context loss visible
  as reliability outcomes.
- Use total tokens and model turns as the primary resource measures for the
  same model and tokenizer. Define the turn counter for both frontends.
  Distinguish model turns, requests, and prompt boundaries. Report both values
  even when they correlate. Use elapsed time as a secondary measure across
  hosts. Treat an explicit latency goal, wall timeout, or dollar cap as binding.
- Keep a missing measurement separate from a measured zero. Omit or mark
  unavailable measures that the evidence cannot supply.

The optional budget index applies to a complete matched sample. Let T be total
tokens per planned trial and R be total model turns per planned trial. Use all
trials, including invalid trials. Require complete measurements and positive
control values.

```text
control = 100
treatment = 100 × (w × T_treatment / T_control + (1 − w) × R_treatment / R_control)
```

Lower values mean less resource use. Start with equal weights for exploration
only. Report the two components, their correlation, and sensitivity to weights
of 0.25, 0.50, and 0.75. If the conclusion changes, report a tradeoff. Suppress
the index for missing data, zero denominators, or incompatible metrics. Do not
reward missing work. Keep quality, invalid rate, context safety, and cost
limits outside the index. Preregister the weights, quality tolerance, minimum
resource benefit, and failure limits before a deciding comparison. Retain the
original E-05 decision rule.

The local report reproduced these exploratory equal-weight indices. Each lesson
has its own control at 100. These scores measure resource use only.

| Lesson | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Index | 97.1 | 112.1 | 62.3 | 70.8 | 125.9 | 83.5 | 51.5 | 154.5 | 124.0 | 117.0 | 65.9 | 75.0 |

LPE1 changes from 88.2 to 105.9 when token weight increases from 0.25 to 0.75.
Report the tradeoff. LPE7 has the lowest index and lost valid check quality.
LPE12 had no follow-up events. Neither result justifies automatic adoption.

Do not use optional stopping. Fix the sample size before the first counted
trial. Do not stop on an interim result, add slots, replace a slot, or change
the order. If a cost cap or host stop prevents remaining slots, report the
block as incomplete and keep the started records.

## E-04 and E-05 correction facts

E-04 scheduled 32 trials across four cells. The 32 public records show 30 valid
trials and 2 invalid trials. Both invalid trials stay in the fixed sample.
Stock plain had 20 failed tool calls. Pax plain had 17 failed tool calls. The
original E-04 interpretation reverses this comparison. The E-04
preregistration required actual sampling and seed evidence. The public records
lack these values. Commit `3b8e15c` still described the counted approval as
pending. Commit `6eec360` recorded the completed fields with the results after
the block ended. See the dated corrections in the
[E-04 results](2026-12-29-e04-cuda-controls-results.md) and
[E-04 preregistration](2026-12-28-e04-cuda-controls-preregistration.md).

E-05 scheduled 192 trials across 12 pairs. The 192 public records show 160
valid trials and 32 invalid trials. Include LPE3 among the eight comparisons
with equal fixed pass counts. Of the 32 invalid E-05 trials, 28 reached the
request limit. The remaining four need separate dispositions:

| Slot | Finding | Follow-up |
| --- | --- | --- |
| 111 | Verifier transfer refused a symbolic link under `.venv`. | Reproduce the transfer with a fixture. Preserve the link restriction and identify generated environment files separately. |
| 122 | LPE7 control ended with `parser_error`. | Preserve the terminal parser cause in the public record and add a scripted regression. |
| 132 | LPE9 treatment exhausted tool retries. | Distinguish refused, unknown, and failed tools. Preserve the actual retry cause. |
| 190 | LPE12 treatment attempted 20,482 tokens in a 20,480-token context after three compactions. | Measure final serialized request size and reserve before dispatch. Test the boundary and recovery. |

LPE9 treatment slot 179 accounts for 84 of 99 tool errors. Keep all 99 in the
primary analysis. The most expensive treatment failure by tokens was a
different trial, position 36 with 45,872 tokens. Trace both. A tool-error count
alone cannot identify the largest resource loss. Compare its trace with a
productive trial and the control. Group adjacent calls by tool, normalized
arguments, error type, and intervening workspace change. Identify the first
repeated error, the first useful recovery, and the cost after the last useful
change. A sensitivity view can show the other 15 errors. Never remove the trial
from the verdict. Review the test edits at slots 82 and 178 before interpreting
intent. A file change alone cannot prove test weakening.

Regrades stay separate from original scores. Keep original public records,
validity, and costs. Publish paired regrades, limits, corrected measures,
block-aware scorecards, and both reviews. Record evidence that cannot be
recovered. Formal PR review stays pending until a pull request exists. No Easy
result automatically enters M-02.

## Automated acceptance checks

Status: proposed for the reporting CLI slice. No implementation exists. Use
small public-record fixtures
and a real end-to-end CLI invocation. Prove that these errors cannot reach a
published verdict:

1. More passed checks with a lower valid check rate. Use LPE7 as a regression.
2. Lower median resource use with higher total cost. Use LPE5.
3. An invalid trial passes all hidden checks. Keep its partial evidence without
   awarding a valid pass.
4. A request-limit exit has a partial grade. Keep its original validity and
   costs.
5. A planned trial is unstarted or lacks a public record. Distinguish the two
   states.
6. Two records claim the same scheduled position, or one run ID appears twice.
7. A configured mechanism never acts. Use LPE12. Flag missing telemetry
   separately from a measured zero.
8. A declared comparison uses two case IDs. Accept an approved common contract
   and reject an unexplained grader change.
9. One worker accounts for most failures. Show the worker breakdown and all
   observations.
10. Generated text reverses a direction or switches denominators. Use E-04
    failed tool calls.
11. The score has no usable denominator, loses a metric, or changes direction
    with the weights. Suppress or qualify it.
12. A seed, weight hash, or registered design differs, or two blocks share a
    label. Stop or separate as applicable.

## Case composition study

Status: proposed for Satyrn Evals. No local implementation exists.

E-05 used ten case IDs. LPE1 used two. LPE2, LPE3, LPE4, LPE5, LPE7, LPE8, and
LPE9 each added a case to the base. LPE6, LPE10, LPE11, and LPE12 changed
runtime configuration. Preserve every published case ID. A repeat needs no new
case.

Compare the current copied directories with a proposed Evals command that
resolves a pinned source case plus declared input and workspace changes. Keep
runtime flags and model profiles separate. Reproduce an existing LPE1 case and
the historical remedy byte for byte before adding new combinations. Record the
source digest, ordered changes, resulting files and hashes, license, and
provenance. Keep the resolved case immutable. Require the normal case manifest
approval and fixture proof. Reject changes outside approved paths, collisions,
undeclared grader edits, and missing inputs. Prove that two clean resolutions
produce the same case. Decide whether to retain complete directories or recipes
plus immutable resolved artifacts. Do not replace the registry silently.

## Pax sequence launcher and ds4-py pin requirement

Status: implemented locally and integrated locally in the working trees. The
Satyrn Agent fix is at `cf16f29`. The ds4-py sequence implementation is at
`caa0efa`. The Satyrn Agent lock still names `fb813a8`. Upstream delivery
requires publication of the ds4-py commit and an Agent lock update. Neither
item is upstream.

Evals `400066d` in `sandbox/agent.py:549-668,712-724` supports Pax with one
prompt or a sequence. Agent `30171e0` in `cli.py:440-443` dispatches Pax before
the stock sequence handler. In ds4-py `caa0efa`,
`src/ds4py/pax_launcher.py:230-267` starts a child for each prompt. The first
child creates a session. Later children resume its ID. A nonzero exit stops
the sequence. Session continuity does not establish process continuity.

The Agent wrapper at `src/satyrn_agent/pax_launcher.py` replaced the parent
process at prompt one. A four-prompt model-free reproduction reached `execvpe`
on the first prompt. The loop did not continue. The locked ds4-py `fb813a8`
also lacks the sequence implementation.

The uncommitted Agent change kept the parent for sequences. It kept
single-prompt replacement and refused unsupported builds explicitly. With the
reviewed ds4-py source, four simulated child launches used the same session ID.
Two prompts had identical text. A separate run stopped after child two returned
5. These probes operated the real launcher with child creation replaced. They
do not prove live history retention or sandbox compatibility. Kimi K3.1
confirmed that the launcher change keeps the sequence parent alive.

Make sure that the installed ds4-py matches after dependency synchronization.
Replace the private helper check with a public feature declaration upstream when
available. Carry both the Agent fix and the ds4-py pin requirement into the
integration report. Examine these items:

- Do a scripted two-prompt run, duplicate prompt text, early failure, and a
  clean next trial. Trace history, capability state, approvals, workspace,
  child costs, and event order. Examine whether the 200-request limit resets.
  Prove the scope of the 1,200-second timeout. Set explicit sequence and prompt
  limits before comparison.
- Compare the stock `run_command` and Pax `shell` contracts. Examine working
  directory, output bounds, timeouts, and error behavior. Examine tool
  registration, duplicate providers, and profile isolation. Report tools
  offered, attempted, refused, and completed. Keep unsupported completion
  follow-ups disabled and explicit.
- Put corrections in the owning repository. Record a failing example, fix,
  regression, and installed integration result for each gap. Carry the
  proposal to the integration report. Do not treat every frontend difference as
  a defect.

The E-04 remedy gave stock 6/8 and Pax 7/8. Median trial seconds were 78.6 and
143.1. Summed trial seconds per valid pass were 178.5 and 157.3. Stock used
138,045 tokens and Pax used 143,854 tokens. Their largest failures used 56,521
and 23,029 tokens. One more pass changes the per-pass ratio substantially.
Examine suitability against quality, reliability, and resource limits agreed
before a trial. After regrading, propose one fresh descriptive comparison if
needed. Use eight trials per frontend and condition for Plain and Remedy, 32
total. Reuse the evidence for single-feature readiness. Avoid a second study
solely to rank frontends.

## CUDA worker variation and seed controls

Status: proposed investigation for Satyrn Evals, Satyrn Agent, and ds4-py. No
local implementation exists.

Each E-05 worker operated two trials of each of the 24 conditions. Each worker
operated 48 trials in total.

| Worker | Invalid by round | Invalid | Request limit | Valid passes | Sum of trial seconds, rounded |
| --- | --- | ---: | ---: | ---: | ---: |
| 1 | 0, 0, 0, 2 | 2 | 2 | 9 | 6,679 |
| 2 | 1, 1, 2, 2 | 6 | 4 | 11 | 7,564 |
| 3 | 3, 3, 1, 3 | 10 | 9 | 6 | 9,482 |
| 4 | 1, 3, 5, 5 | 14 | 13 | 7 | 9,631 |

The invalid count differs by 12 across workers. Within each condition, randomly
reassign its eight outcomes to four workers with two trials each. The
exploratory probabilities of a spread at least this large were about 0.85% for
invalids, 1.21% for request limits, and 59% for passes. This calculation
assumes exchangeable trials. Time order, repeated requests, and several
comparisons limit its interpretation. Use it to prioritize diagnosis. It cannot
identify a faulty GPU.

The ten common control conditions had 14 passes in 80 trials. Invalid counts by
worker were 2, 2, 3, and 5. Their recorded configuration hashes differ. Do not
pool them for lesson decisions. Worker 4 had higher median output tokens per
trial second than worker 1. That ratio includes tool time. Use a separate
inference benchmark before blaming throughput.

1. Reconstruct first divergence by worker and time. Compare request bodies,
   tool errors, repeated actions, workspace state, compaction, and the last
   productive step. Preserve every worker.
2. Freeze the image, GPU model and architecture, driver, native build, weight
   digest, software, tools, and input bytes. Keep device UUIDs private. Make
   sure that allocation matches at startup and after each restart. A matching
   GPU model does not establish physical identity.
3. Register a crossover study. Replay the same scripted inputs and seeds on
   every worker. Balance order and cold and warm starts. Repeat after
   independent allocation. Compare first differing request or token,
   request-limit exits, checks, and resource use. Separate inference-only
   replay from live tool use.
4. Require a documented explanation or a bound on remaining variation. Balance
   each comparison across workers and order. Report each worker and the result
   after omitting each worker in turn. Keep the full sample primary.

Seed and sampling controls:

An unspecified seed policy or missing effective settings is a reproducibility
defect. Use a single fixed seed for diagnostic replay. For estimates, freeze a
list of distinct seeds before execution. Pair each repeat across conditions and
rotate the order. Record the requested and effective settings for every trial
and resumed process. Include temperature, top p, top k, sampler, seed, prompt
digest, and runtime versions. Document ignored parameters for greedy decoding.
Stop the counted run if required evidence is missing or inconsistent.

LPE11 recorded seed 1 in the model profile. Greedy outcomes differed even on the
same worker. Fixed seeds alone cannot hold kernels, tool output, or evolving
context constant. Compare actual serialized input before attributing
differences to inference.

## Medium sequence state

M-01 preparation is in
[M-01 Medium qualification preparation](2026-12-29-m01-medium-qualification-prep.md).
The original four prompts start with Home. Hold the `agentclinic-medium-r2`
case at `0edb9f0` until the isolation and contract checks pass. M-01 proves the
live path on both frontends. The proposed two-worker $6 smoke still needs
spending approval. M-02 starts fresh with eight plain trials per frontend, 16
total, subject to separate approval. Keep smoke trials outside the sample. No
Easy result automatically enters M-02.

Preserve M-03 through M-06 and H-01 in `ROADMAP.md`. M-03
gives the Feature wording a new identity and a fresh plain Pax measurement.
M-03a operates actual pinned Superpowers skills. M-04 targets one recurring
failure. M-05 moves one workflow decision into the Pax plugin with independent
Harness tests and a two-way artifact handoff. M-06 compares the plugin and
Superpowers under the same Pax conditions.

## Current verification facts and open checks

Localpowers:

- `73659f8` adds the summary-based schedule audit and reporting CLI.
- `857bacd` updates `PATHS.md` for the Pax sequence integration fix.
- The CLI passed 35 tests, static checks, and the strict site build.
- Independent checks on the 224 summaries matched all 28 groups and 12 budget
  indices.
- Kimi K3.1 confirmed that the launcher change keeps the sequence parent alive.
- The full CLI review did not return a usable verdict within provider limits.
  Keep the formal review open.
- No paid inference trial or regrade completed in this delivery.

Satyrn Evals:

- Integration is at `400066d`.
- No Satyrn Evals source change is part of the post-E-05 reporting delivery.
- The Medium branch `0edb9f0` is held.
- The review reconciled the outcomes, validity, check counts, and selected
  measurements in 224 archived public records with the worker summaries. The
  assigned order matched both designs. The listed files matched the three
  evidence manifests.
- The review did not repeat inference, prove the final bills, or independently
  establish pod termination. The reported GPU costs of about $3.80 and $12 are
  estimates.

Satyrn Agent and ds4-py:

- Satyrn Agent integration is at `cf16f29`.
- ds4-py integration is at `caa0efa`.
- The Satyrn Agent lock still names ds4-py `fb813a8`.
- The full Agent coverage gate is at 97.39%. It does not meet the required
  100%. Gaps include code outside `pax_launcher`. Do not lower the threshold.
- The shell suite timed out at
  `test_export_ref_update_interruption_rolls_back_ref_and_directory` after 34
  passes. An earlier handoff reported 53 portable shell tests passed. Keep the
  shell suite result open.
- Earlier checks reported static checks passed. Five banner tests failed with
  default terminal settings. With `NO_COLOR` unset and `TERM=xterm-256color`,
  all 767 model-free tests passed. Keep these conditions with the result.

Evidence and regrade checks:

- E-04 has 32 public records and 32 verifier workspaces. All four worker
  archives hold workspaces for their 8 runs. E-04 has no launch or final digest
  files. Workspace identity relies on the archived run path and the public
  record link in the worker summary.
- E-05 has 192 public records, 192 verifier workspaces, and 192 launch and
  final digest pairs.
- The Mac n=4 and n=8 collection blocks and LP.5c have public records and
  workspaces, with no launch or final digest files.
- Regrades have not completed. The grader isolation fix has no implementation.
  The Goal attribution fix has no implementation. The Medium branch stays
  held.

## What is still missing from this report

- Dated approval and frozen plan evidence for E-04 before slot 1. The tracked
  record has the timing gap between `3b8e15c` and `6eec360`. The worker archives
  hold `plan.json` per worker. The record does not prove the approval time.
- Actual sampling values and seed evidence in the E-04 public records. The model
  profile was not applied.
- Launch and final workspace digest files for E-04, Mac n=4, Mac n=8, and
  LP.5c.
- A separate disposition for four exploratory roots without a top-level
  `result.json` and for `satyrn-agent-workshop-n6-2026-12-27`.
- Full completion, retry, resource, and cost measures for E-04 and E-05. E-04
  has no follow-up measure in its summaries. E-05 slot 111 has no check
  observations.
- Paired regrades for E-04, E-05, LP.5c, and the Mac collection blocks. The
  grader isolation repair must pass first.
- The implemented Goal attribution repair for mixed output-retry causes.
- The public-record reporting CLI slice, runner identity checks, Evals
  `compare` and `audit` commands, and all 12 automated acceptance checks.
- The case composition decision and command.
- The CUDA worker crossover, first-divergence analysis, and seed controls.
- Live proof of Pax sequence history retention, sandbox compatibility, request
  limit scope, timeout scope, and stock/Pax shell contract parity. The probes
  used the real launcher with child creation replaced.
- Final billing proof and independent pod termination proof. The GPU costs stay
  estimates.
- Formal PR review for the reporting CLI and the local integration changes.
  No pull request exists.
- Resolution of the Agent coverage gap at 97.39% and the shell suite timeout.
- Evidence that Medium r2 passes isolation and contract checks before its
  integration and before M-02.

Related records: [Satyrn local integration fixes](2026-12-26-satyrn-local-integration-fixes.md),
[E-03 LP5c corrections](2026-12-29-e03-lp5c-corrections.md),
[E-04 CUDA controls results](2026-12-29-e04-cuda-controls-results.md),
[E-05 Easy lesson repeats results](2026-12-29-e05-easy-lesson-repeats-results.md),
[reporting CLI](../reporting-cli.md), [glossary](../glossary.md),
[SDD](../sdd.md), and `PATHS.md`.
