# Roadmap revision: Easy, Medium, and Hard with Pax and RunPod

This record captures the durable decisions and technical findings from the
revised roadmap direction. It is a research record, not a spec or an approval.
No cycle starts from this record alone.

## Product direction

The owner approved this statement:

> Localpowers is a Superpowers-compatible Pax plugin that moves workflow
> responsibilities into deterministic Python capabilities, developed through
> measured experiments with small models.

The product has four commitments:

- Superpowers compatibility uses `localpowers-core` and the M-05 and M-06
  cycles. Both executors must resume the same task with the same remaining
  checks.
- The Pax plugin uses `localpowers-pax` and the M-05 cycle. A clean Pax session
  must load the plugin. Interactive and headless runs must use the same
  controller.
- Deterministic Python capabilities use `localpowers-core` and
  `localpowers-harness` in M-04 and M-05. Each experiment must name the
  workflow decision that moves from the model to Python. A scripted run must
  prove the transition, refusal, and recovery paths without Pax.
- Measured small-model experiments cover E-04, E-05, M-01 through M-06, and
  H-01. Satyrn Evals owns the experiment. Localpowers links each capability to
  a baseline failure and a matched comparison. Publish the effect, cost,
  limitations, and null results.

## Research order

The product is a Pax plugin with reusable Python implementation. Satyrn Agent
supplies the first inference integration. Satyrn Evals owns the experiment.
Stock Satyrn Agent remains the reference. Pi remains a later portability
comparison.

Two questions start in parallel:

1. Does the Easy collection transfer to CUDA?
2. Where does a small model first fail during a four-feature Medium job?

Run E-03 repairs, host preparation, and Pax integration work in parallel where
they are independent. Start Medium qualification as soon as the host is ready.
The Medium baseline selects the first failure before a remedy. A later
comparison measures Localpowers against Superpowers on application
correctness, workflow compatibility, and cost.

Freeze the measured stack for each block. A change to a shared dependency
needs a new identity and a new block. Use the original Medium prompts first,
subject to grader qualification. Introduce Feature wording under a new case
hash. If the grader fails qualification, keep the original for diagnostic runs
only, repair it, and establish a fresh control.

## Easy transfer to RunPod

Preserve the Mac Easy results. A CUDA campaign measures transfer. It cannot
retroactively increase the Mac sample. The Mac used Metal and `PQ2_0`. RunPod
changes the hardware, backend, and model format. Compare the two frontends
inside CUDA.

Use the Localpowers Complaints Board case for Easy. Mellum Easy used a
different home page case. Keep the historical wording for direct repeats.

### E-04 four-cell comparison

E-04 proposes eight slots per cell, for 32 counted trials:

| Frontend on one pinned CUDA stack | Plain workshop | Exact Easy collection |
| --- | --- | --- |
| Stock Satyrn Agent | 8 | 8 |
| Satyrn Agent through Pax | 8 | 8 |

A slot is one independent trial, including any invalid outcome. Qualification
runs stay separate. The owner must approve cost before launch. Compare the
collection with plain inside each row. Compare the frontends within each
column.

Preserve the five case file differences and all 13 checks. Keep automatic
context and skill discovery off in both arms. Distinguish the supplied prompt,
files available to the agent, files it reads, and the pytest configuration it
uses. Do not inject `AGENTS.md` to force a read. The Mac runs used Bonsai
sampling defaults and process seeds. They did not apply the recorded profile.
Compare the actual runtime values before counting a slot.

If the budget permits only 16 slots, label the Pax row a partial transfer
study and keep E-04 open. For a full frontend comparison, preregister a fresh
matched block with all four cells. Do not combine separate campaigns to close
E-04.

### E-05 lesson repeats

Keep a register of all 12 lesson questions. E-05 proposes eight slots per arm
for each of 12 two-arm pairs, for 192 slots. The direct campaign uses 224
counted slots: 32 for E-04 and 192 for E-05. A separate Pax block first
increases the total to 240: 16, 32, and 192. These estimates exclude smoke and
qualification runs. Eight slots provide a descriptive sample. No power
calculation supports that number.

Collect fresh controls for every pair. Do not stack lessons. LPE1 needs an
ablation control. LPE2 to LPE4 need concurrent controls. Use the corrected
LPE3 system prefix and make sure that the model received it. LPE5 to LPE9 need
the original treatment definitions. Prove the actual tool difference for
LPE6. Record when the control does not exhibit the LPE9 behavior. LPE10 needs
context pressure. Preserve both applied sampling profiles for LPE11. LPE12
needs proof that completion follow-ups can execute through Pax. Record an
unsupported combination as a gap.

Keep each lesson independent of the previous winner. Do not add the
Localpowers plugin, automatic recovery, or an acceptance gate to plain Easy. A
treatment that needs a changed mechanism gets a new experiment name. Define
outcomes, minimum benefit, allowable cost, and inactive mechanisms before the
run. Publish the whole register. Make sure that a selected bundle gets fresh
controls.
Keep campaign and block IDs in scorecard grouping even when effective settings
match. Approve whole pairs in waves when funds are limited. Do not stop an
active pair on an interim result.

## Medium qualification and baseline

The standard Medium task has four prompts: Home Page, Complaints Board, Add
Complaint, Resolve and Reopen. The prompts match the Mellum Worker source.
The 18 final checks measure cumulative behavior. They do not prove that a
spec, plan, review, or red-green cycle occurred.

Mellum Worker also has a separate flow runner. It joins the prompts and gives
custom plan, review, examine, code, and test tools. It is not standard Medium,
and it does not run the upstream Superpowers skills. Keep those experiments in
separate arms.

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

## Integration gaps

Use the [local integration fixes report](2026-12-26-satyrn-local-integration-fixes.md)
as the index. Keep its historical snapshots. Link a dated continuation there
when needed. The [input backlog](2026-12-27-case-agent-inputs-backlog.md) and
[effective configuration record](2026-12-27-effective-configuration-evidence.md)
hold related detail.

Each gap record needs the owner, affected revision, reproduction, expected
behavior, observed behavior, blocked arm, and existing upstream reference.
Prepare the approved fix in an isolated local branch of the owning repository.
Run focused execution tests, quality gates, and review. Integrate the reviewed
commit locally and prove the cross-repository path again. Record the
implementation commit, integration tip, installed dependency, smoke evidence,
and remaining limits.

| Gap | Owner | Required demonstration |
| --- | --- | --- |
| Pax launch and sequence | Satyrn Agent, Evals, ds4-py | Prove one prompt through Pax in Evals. Then prove four ordered prompts in one conversation, history continuity, a fresh next trial, duplicate prompt behavior, and first-error stop. |
| Explicit plugin selection | Satyrn Agent and Evals | A clean profile selects only declared plugins, rules, and skills. A missing component fails preflight. |
| Command and trace parity | Evals and Agent | Both hosts record tools, plugin versions, capability IDs, effective arguments, usage, errors, child cost, and cleanup. |
| Completion follow-ups | Satyrn Agent | Exercise a real follow-up and a no-op case before LPE12. Do not silently drop an unsupported flag. |
| GPU placement and isolation | Evals and RunPod operator | Resolve the physical device granted to Nono. Inspect Evals #86 and #87. Prove native CUDA separately from llama.cpp. |
| Preregistered runner and scorecards | Evals and Localpowers | Generate preflight identities. Resume only unstarted slots. Distinguish block IDs and audit missing and invalid records. |

Agent PR 75 and quickstart PR 97 provide the Pax frontend and single headless
prompt. Agent PR 112 describes the stock sequence. At Evals `599f145`,
`sandbox/agent.py` selects stock for both command forms. At Agent `63427f7`,
`cli.py` dispatches Pax before the stock sequence handler. The installed
`ds4py/pax_launcher.py` passes one prompt or prompt file. Do not assume that
`--ui pax` processes a sequence file or rejects it. The normal launcher selects
`--minimal -x ds4`. A case extension alone does not select a Pax plugin.
Reproduce these limits after each integration update.

## Superpowers compatibility and comparison arms

Compatibility is a release condition. Default to a compatible workflow and
compatible Markdown. A deviation needs a short reason and a test. Do not
require identical prose or internal prompts.

The contract covers workflow stages, spec content, plan content, two-way
handoff, and review and finish records. Preserve the upstream plan header,
spec link, goal, architecture, technical stack, `Global Constraints`,
`Review Focus`, task interfaces, task order, file paths, checkbox state,
verification commands, expected results, and review instructions. Use
upstream paths as a reference and honor the local convention through explicit
path settings.

For execution, follow the pinned resume rules. Resolve the plan workspace with
`sdd-workspace PLAN_FILE`. Preserve the plan identity on the first line of
`progress.md`. Read and write the upstream `Task N: complete` entries with the
actual commit range and test evidence. Match each entry to the plan and Git
history. Transfer the ignored ledger separately from tracked files. Plan
checkboxes alone cannot establish completion.

M-05 uses an approved Add Complaint fixture with at least two tasks. Run two
independent trials with opposite handoff directions. Complete Task 1 with
real commits and a passing test. Use the pinned `task-done` script for inline
execution. Make sure that the recipient starts Task 2 without repeating Task 1.
Compare remaining criteria, review state, and verification commands. Refuse
automatic resume on a plan mismatch, missing approval, conflicting history, or
stale test evidence. Record each exception with the affected version,
difference, reason, user impact, and fallback.

Keep the control separate from the reference implementation:

| Arm | Workload | Question |
| --- | --- | --- |
| Stock | Native Satyrn Agent without experiment additions | What can the existing agent do? |
| Plain Pax | Satyrn Agent through Pax with the minimum qualified coding profile | What changes when the host and tool composition change? |
| Superpowers on Pax | Plain Pax with pinned upstream skills and an explicit benchmark interaction protocol | How often does the real reference workflow complete the job? |
| Localpowers on Pax | Same coding profile with the Localpowers plugin and declared capabilities | Can deterministic transitions improve completion and preserve handoff? |

M-03a records pinned skill files, activation, stage artifacts, and review
path. Use a frozen response policy for clarification and approval. Give both
workflows the same information at equivalent stages. Record unanswered
requests. A simulated reviewer is a distinct condition.

At Evals `599f145`, `runtime/attempt.py` copies the case workspace without Git
history. Qualify a disposable repository with a base commit and a working
branch inside the sandbox. Keep the parent repository, credentials, and
remotes out of reach. Prove that the executor can commit tasks and the pinned
scripts can record test results. Keep application inputs and hidden checks
unchanged. Record the fixture separately and use it for every arm of the
product comparison. If the actual skills cannot run, report an adaptation and
keep the reference comparison open.

M-06 uses fresh plain Pax, actual Superpowers, and Localpowers trials on the
same Feature edition. The primary contrast is Localpowers against Superpowers.
Plain Pax measures the value of either workflow. Hold model, tool access,
approvals, case, hidden grader, and total resource ceilings constant. Account
for all child runs. If tools must differ, identify the comparison as a bundle.
Report application correctness and process compliance separately.

## Pax plugin and package architecture

The package names and commands below are proposals. No distribution name or
release is reserved.

| Proposed distribution | Start under src/localpowers | Responsibility and allowed dependencies |
| --- | --- | --- |
| localpowers-core | core | Typed feature state, transition rules, artifact reader and writer, compatibility data. Python and Pydantic only. No agent runtime imports. |
| localpowers-harness | harness | Reusable capability factories, hooks, verifier protocols, and typed events. Uses core, Pydantic AI, and Harness. No Pax, Satyrn, Evals, or cloud imports. |
| localpowers-pax | pax | Primary plugin, settings, commands, session binding, progress display, and capability selection. Depends on core, harness, and Pax. Keep only Pax adapters here. |
| Existing Localpowers research tools | Current scorecard module | Consume exported evidence. Keep reporting, cloud scheduling, and grading out of the installed plugin. |

Begin with modules in the existing project and one locked environment. Use
optional dependencies so a reporting import does not start Pax. Keep the Evals
adapter in Evals and the ds4 launcher in Satyrn Agent. Pass workspace, process
runner, event sink, budget, and storage through explicit interfaces. Do not
require Satyrn to read a plan or use a Harness capability.

Split modules into workspace members when a second consumer needs an
independent install or release. Build wheels under one uv workspace with the
locked interpreter. Prove a standalone Harness consumer can run a scripted
feature transition without Pax. Prove a Pax session can load the plugin
without Satyrn or RunPod. Prove the same wheels work with Satyrn Agent. Publish
only after separate approval.

### Pax host connection

Inspect the installed Pax plugin guide and `builtin_plugins/coder.py`. Pin the
runtime that loads the plugin. The upstream names below are interfaces, not
frozen Localpowers APIs.

1. Subclass `Plugin` from `pydantic_ai_pax.plugins`. Use `prepare()` for
   load-time input when needed. Resolve one immutable profile and refuse
   missing required components. Record plugin version, settings digest, and
   component IDs.
2. Use `get_capabilities()` to contribute a capability or a factory per run.
   Keep feature state outside a short-lived run. Allocate new counters for
   each attempt. Keep the separate total budget in the controller. Keep an
   independent capability usable in a Pydantic AI Agent.
3. Inspect `CoderPlugin.get_capabilities()`. It constructs `Coder` with skills
   and loop detection disabled internally. It adds Pax skill support
   separately and can add `RequireVerification` and `ReportStaleFiles`.
   Inventory final capabilities and tools. Assign one owner to each. Do not
   assume that the ds4 minimal launcher loads coder. Do not install duplicate
   shell, context, skill, or verification providers.
4. Use `get_commands()` for proposed actions such as `/feature`,
   `/plan-status`, and `/resume-feature`. Route interactive commands and
   explicit headless input to the same typed controller methods. Do not
   require an unattended runner to type slash commands. Freeze evaluation
   settings before launch.
5. Bind the session and workspace in `on_session_start`. Use `on_turn_end` to
   record a turn outcome. Reconcile revision and approval state after
   `on_history_replaced`, a fork, or a resumed conversation. Use `render()` or
   `get_status_segments()` for display only. No UI callback decides whether a
   feature passed.
6. Test with `PluginHost`, `load_plugin`, `prepare_plugin`, and captured
   output. Inspect contributions and dispatch a `TurnEnd` event. Then exercise
   the CLI with a scripted model. A loader test alone cannot prove a refusal,
   retry, or session continuity.

Three candidate capabilities start from M-02 evidence:

| Capability | Connection | Evidence that can disprove value |
| --- | --- | --- |
| Artifact handoff | Read current plan and revision in core. Add a narrow status tool through Harness. Emit a proposed `HandoffResolved` event with task ID and revision. | A second host chooses a different task or loses a required test. |
| Verification state | Observe file writes with `Hooks` and `FileWrittenEvent` where supported. Invalidate stale evidence. Use a revision digest to detect edits outside that event stream. Emit a proposed `VerificationInvalidated` event. | An old passing result permits completion after a change, or a harmless edit causes repeated work. |
| Feature review | Pass approved criteria and revision to an independent read-only reviewer. Return typed findings to a bounded repair transition. Emit a proposed `ReviewResolved` event. | Review misses a regression, spends the budget, or repeats a resolved finding. |

Map typed Harness events to the public Evals schema through the adapter. Do not
infer intervention from a status message. Keep event payloads small and exclude
prompts, source text, private paths, and raw command output.

## RunPod engineering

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
CUDA execution inside the Evals sandbox on both frontends. Match the trial
process to the assigned GPU UUID independently. Stop before collection if any
identity differs.

### Cache and companion limits

Satyrn Evals PR 106 merged as `6ec5e851` and populates the public
`satyrn-evals` Cachix cache from trusted Linux CI. Read the cache guide in the
upstream repository. Match Nix inputs, platform, architecture, and derivation.
The cache covers the pinned llama.cpp build. Satyrn Agent native CUDA needs
separate proof. Record substitutions and local builds. Use read access on the
pod. Keep private source, tokens, and raw evidence out of public outputs.

The Hixi RunPod companion at `c1f62b5` provides pod lifecycle and transfer
patterns. The repository states no license. Establish permission before
copying or distributing its code. Satyrn Evals still owns trial execution.
Find where `fetch.py` places the run root, compare remote and local hashes,
and prove local report generation.

`rps doctor` creates billable resources. Use it or `rps up` with a finite lease
only after approval. Make sure that device nodes, driver libraries, writable
delegated cgroup v2, disk, and toolchain exist. Prove Nono and native offload
on the exact GPU. Keep a durable slot record. Keep a crashed counted slot
under the registered rule. Separate a diagnostic replay from a new counted
trial.

### Parallel workers and cost control

Qualify one worker first. Pilot two to four identical on-demand pods with one
GPU each. Pin exact GPU model, compute capability, driver policy, image digest,
and native build. Record the GPU UUID privately for every trial. The same GPU
type does not guarantee the same device. A running pod retains its allocation
on a container restart. A stop releases it. Requalify on resume. Do not
substitute another GPU type silently.

Use a different evidence root and lease for each worker. At `c1f62b5`,
`find_pod` in `pod.py` selects the first matching pod. Use a unique
`RP_POD_PREFIX` per worker for commands that use this function. Make sure that
each prefix selects only the intended pod ID. On a shared volume, `rps fetch`
can copy all workers. Stage the complete Evals run root under
`<volume>/runs/<campaign>/<worker>/`. Include `runs/`, `workspaces/`, slot logs,
preflight records, and manifests. Compare hashes after retrieval. Run the
local report against the retrieved worker root. Use an approved local
destination outside Git.

For E-04, assign A and B to stock plain and stock collection. Assign C and D to
Pax plain and Pax collection. An example four-worker schedule uses ABCD, BCDA,
CDAB, DABC, DCBA, ADCB, BADC, CBAD. Each string is one round. Each worker sees
each cell twice. Freeze the allocation before the run. For two-arm lessons,
balance treatment order within each GPU. Let independent lessons overlap. Keep
all prompts of one trial in one process and one private workspace. Do not
assign a lesson permanently to one GPU. Transfer only approved inputs.

Estimate GPU cost as the sum of billable hours times the hourly rate for each
worker. Add storage and transfer. Include failed provisioning, idle time, and
teardown. Compare pilot median and slow-case budgets. Show the cap, stop rule,
and maximum simultaneous pods. If the cap stops a block, report it as
incomplete. Never count an unstarted slot as a replacement.

Compare two processes on a large GPU only in a separate throughput pilot.
Measure contention, memory, timeout rate, grade distribution, and cost per
valid result. Keep one trial per GPU for deciding comparisons until isolation
and comparable timing are demonstrated. Parallelism can reduce elapsed time
while increasing total cost. Consider a prebuilt image only when measured
startup cost justifies maintenance.

Measure a cold provision, a restart with the same weights, and a second fresh
trial on a warm pod. Record queue, provisioning, substitution, native build,
weight transfer, model load, generation, grading, fetch, and idle time. Include
storage and failed attempts in cost. Report elapsed time to first valid result,
valid trials per hour, and total cost per valid trial. If no trial is valid,
report total cost and the failure. Make no speed claim without comparable
timings.

## Review and closure

Each cycle uses two reviews before closure. Use a fresh reviewer under the
project model policy.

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
   as a premise. For research cycles, supply the preregistration and recompute
   the decision from raw records. Compare fixed and valid denominators,
   intervention order, configuration identities, and cost. Examine public
   claims and closure evidence.

Record each finding and disposition. Resolve blocking findings before closure.
If a correction changes a reviewed result, repeat the affected reviews.

The five LP.5c review corrections remain open in the roadmap. Preserve all 24
slots and the positive preregistered verdict. Do not repeat the historical
experiment.

## Local readiness and initial RunPod quote

On 2026-12-28, local readiness work added an explicit Pax frontend to Satyrn
Evals. `satyrn-evals run --agent satyrn-agent-pax` passes `--ui pax` to
Satyrn Agent for one-prompt trials. The frontend rejects prompt sequences and
completion follow-ups until those paths exist. Each trial gets an isolated
`DS4_PAX_HOME`. The command digest and agent name separate it from stock
`satyrn-agent`. The change is Satyrn Evals `ef5e830`.

Satyrn Evals also took upstream cache commit `6ec5e85` as local integration
commit `1b4a079`. This adds the public `satyrn-evals` Cachix pull configuration
and the `build-cache.md` guide. It covers the pinned llama.cpp package. It
does not prove a cache hit for the native Satyrn Agent CUDA build.

Checks at this point: Satyrn Evals quality gate, 778 tests, 21 skipped tests,
34 subtests, and strict site build pass.

The RunPod catalog read on 2026-12-28 returned this quote for the proposed
pilot GPU:

| Item | Value from the catalog read |
| --- | --- |
| GPU | NVIDIA GeForce RTX 4090, 24 GB |
| Secure Cloud price | $0.89 per GPU hour |
| Community Cloud price | $0.34 per GPU hour |
| Availability | LOW |
| Data centers with capacity | EU-RO-1, EUR-IS-1, EUR-IS-2, US-IL-1, US-NC-1 |
| CUDA capacity | 13.2 only |
| Maximum count | 8 Secure and 8 Community |

The RTX 4090 catalog entry lists only CUDA 13.2 capacity. The recorded Satyrn
Agent RTX 4090 live fixture used CUDA 12.8.1. The pilot must prove the pinned
native CUDA build on a CUDA 13.2 host before a counted run. If that proof
fails, the catalog also reports NVIDIA RTX 4000 Ada Generation at $0.28 per
Secure GPU hour, 20 GB, availability LOW, with CUDA 12.8 capacity. That card
still needs its own native-build qualification.

A two-hour Secure RTX 4090 pilot costs $1.78 in GPU time at the catalog rate.
One hour with four Secure workers costs $3.56. Storage, transfer, failed
provisioning, and counted-slot duration are not quoted here. The pilot smoke
trials must supply the duration and cost estimate before a counted cap is set.

Satyrn Evals `f23e590` adds Linux GPU device selection and CUDA target 89.
`run` selects one `/dev/nvidia[0-9]+` node, accepts `--gpu-device <index>`,
prompts once on a terminal when several nodes exist, and fails before
inference when there is no node or no selection. Both inference and
hardware-enabled agent sandboxes grant the selected device node. The trial
record names the selected path in `sandbox.gpu_device`. This addresses the
local part of Evals #86. The real RunPod device proof remains for the pilot.

The same commit adds CUDA architecture 89 beside 86 in the pinned llama.cpp
build. The docs and specs name both targets. This addresses the local part of
Evals #87. A real Ada device trial remains for the paid pilot and must record
the architecture target. Satyrn Evals checks pass with 789 tests, 21 skipped
tests, 34 subtests, the quality gate, and the strict site build.

Satyrn Evals `85c85a3` adds `preflight-identity`. It generates the expected
case, instruction, input, model, agent, and command digests from the qualified
manifest, loaded case data, model profile, and explicit policy flags. It
starts no model and writes no trial. The command matched a real workshop case
identity and matched `prepare_attempt` in tests. Satyrn Evals checks pass with
791 tests, 21 skipped tests, 34 subtests, the quality gate, and the strict
site build.

A local one-prompt Pax smoke on the Mac model exposed runtime gaps. The smoke
is not a counted trial and made no spend. `pydantic_ai_pax` adds a
request-scoped `WrapUpPart`, which is an `InstructionCapabilityPart`. The
pinned ds4-py rejected that part at the model boundary. ds4-py integration
commit `c68ae0c` validates, hashes, and renders instruction capability parts;
its focused tests pass. The Satyrn Agent lock still pins public ds4-py
`fb813a8`, so the local smoke used copied patched files in the Agent
environment. The integration recipe must install the reviewed ds4-py commit
before counted runs.

The next smoke reached about 71 model steps and then failed at context
compaction with `compaction history does not cover the bound transcript`.
Pax also wrote configuration and capability events in an initial session and
run events in a second session below `DS4_PAX_HOME/ds4-native`. The Evals
trace reader looks below the `satyrn-agent` state root and reads only the
newest session, so it currently misses both the path and the split events.
The isolated workspace stayed untrusted, so Pax denied file writes with
`Operation not permitted`. The explicit allowlist named `run_command`, but
the observed Pax tool set exposed only `edit_file`, `load_capability`,
`read_file`, and `write_file`. The model called `bash` and looped after the
write refusal. These four gaps block a clean Pax runtime proof: compaction
history, event trace path and session merge, headless workspace trust, and the
qualified tool-name profile.

## Ongoing Pax runtime fixes

These items are open local fixes. No item is a counted E-04 trial, and no
RunPod resource or spend is authorized.

1. Compaction history with instruction capability parts. ds4-py `c68ae0c`
   adds validation, hashing, and rendering for `InstructionCapabilityPart`,
   including the Pax `WrapUpPart`. The local smoke still fails at context
   compaction with `compaction history does not cover the bound transcript`.
   Next, add a regression that binds and compacts a history with an
   `InstructionCapabilityPart`, fix the key mismatch, and verify with a
   small-context scripted run before a live smoke.
2. Pax event path and session merge. Evals reads the `satyrn-agent` state
   root and the newest session. Pax writes below
   `DS4_PAX_HOME/ds4-native/sessions`, records configuration and capability
   events in an initial session, and records the run in a second session.
   Next, align the Evals path and merge the session logs, or make Pax use one
   session, then test that configuration, capability, usage, tool, and
   offload events reach `agent.trace.jsonl`.
3. Isolated workspace trust and path confinement. The smoke reported an
   untrusted workspace, but normal workspace writes succeeded. The
   `Operation not permitted` failures came from writes to paths outside the
   workspace, such as `/app.py` and a missing `workspace` directory. The
   workspace trust setting controls instruction authority, not write access.
   Pax Coder also sets `unrestricted_filesystem=True`, so file tools can
   request host-root paths until Nono denies them. Next, pre-trust only the
   isolated trial workspace for headless runs and decide whether eval arms
   disable unrestricted filesystem access. Keep discovery off.
4. Qualified Pax tool profile. Stock Satyrn Agent exposes `read_file`,
   `write_file`, `edit_file`, and `run_command`. The observed Pax minimal
   tool set exposes `read_file`, `write_file`, `edit_file`, `shell`, and
   `load_capability`. An allowlist naming `run_command` did not expose a
   shell in Pax. Next, record the frontend-specific tool mapping, qualify
   the minimum profile, and add a test that the declared profile matches the
   exposed tool set.

The Satyrn Agent lock pins public ds4-py `fb813a8`. The local smoke used
copied patched ds4-py files in the Agent environment. The integration recipe
must install the reviewed ds4-py commit before counted runs.

Local readiness is not complete. The four-prompt Pax sequence belongs to
M-01. Runtime proof of plugin selection, command and trace parity, and the
preregistered runner that resumes only unstarted slots still need work. No
RunPod resource was provisioned and no spend occurred. A macOS prompt for
Command Line Tools appeared during local git tooling. No installation was
approved; use the `devenv shell` tooling and cancel the prompt unless the
owner chooses to install Apple tools.

## Open decisions

- Approve the E-04 pilot and set the maximum cost of the first wave.
- Price the direct 224-slot campaign and the staged 240-slot campaign
  separately. Add smoke and qualification costs to each estimate.
- Select the counted Easy pairs and their funding waves. Record deferred pairs
  explicitly.
- Keep M-01 preparation independent of E-05 completion.
- Approve the M-02 sample size, GPU, maximum spend, and shutdown owner after the
  smoke trials provide a cost estimate.
- Keep LP.5d as a loop candidate or a separate Easy follow-up until the Medium
  baseline identifies the dominant failure.
- Decide whether E-03 corrections, host preparation, and M-01 preparation run
  in parallel under separate approvals.
