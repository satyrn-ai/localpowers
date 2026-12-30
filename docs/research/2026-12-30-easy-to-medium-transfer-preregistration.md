# Easy-to-Medium transfer comparison preregistration

- Date: 2026-12-30
- Status: approved and frozen before slot 1. The owner approved n=4 per arm,
  the `$8` cap, and the adapted Easy-bundle case revision. No transfer slot
  ran before this record was frozen.
- Purpose: measure whether the measured Easy bundle transfers to the plain
  Medium sequence. This is the transfer comparison that precedes Medium remedy
  selection. It is separate from the completed exploratory M-02 iteration.
- Related records:
  [M-02 plain Medium baseline results](2026-12-30-m02-plain-medium-baseline-results.md),
  [M-02 plain Medium baseline preregistration](2026-12-29-m02-plain-medium-baseline-preregistration.md),
  [E-04 CUDA repeat results](2026-12-29-e04-cuda-repeat-results.md),
  [LPE Easy collection results](2026-12-28-lpe-easy-collection-results.md),
  and [M-01 Medium smoke fresh-worker results](2026-12-29-m01-medium-smoke-fresh-results.md).
- Re-planning source: current `MEDIUM-REMEDIES-HANDOFF.tmp.md` local handoff.

## Question and progression

The progression is cumulative. Measure the Easy bundle on Medium. Freeze the
measured Easy bundle as the common base for Medium remedies and both workflow
comparisons. Carry the resulting Medium configuration, including the Easy
bundle, into Hard.

The question is whether fresh plain Pax and fresh Pax with the Easy bundle
differ on the same four-prompt `agentclinic-medium-r2` task and grader. The
comparison is exploratory. It makes no significance claim and selects no
Medium remedy.

## Fixed arms and case revision

Both arms use the same four Medium prompts, the same 18 checks, the same
grader, the same model, the same host profile, the same native library, and the
same Pax tool allowlist. They differ only in the Easy bundle inputs and
project settings.

| Arm | Case | Hash |
| --- | --- | --- |
| Plain Pax control | `agentclinic-medium-r2` | `78db1fa4efcde1e72665c0a8ca11d036d0426b24176c5abfc6de49fb6f842a0a` |
| Pax plus Easy bundle | `agentclinic-medium-r2-easy` | `a6846d538e378e400787c6fc15d6df1d276185208fe865ff031c2ab6caba9f43` |

Both arms use `--agent satyrn-agent-pax --tool-allowlist
read_file,write_file,edit_file,shell`. Keep automatic context discovery and
skill discovery off. Do not load a plugin, extension, acceptance gate, loop
recovery, completion follow-up, or remediation. Do not pass
`--apply-model-profile`. Record runtime sampling values and seed policy. Keep
missing values missing.

The Easy bundle source is
`agentclinic-workshop-01-complaints-board-lpe-collection`, hash
`2004b1433558ed4022a3f52961e214184e8cbf8f2f01c9b0bb102b66f9916e9b`. That case
changes five files from the plain workshop case: `case.yaml`, `instruction.md`,
workspace `AGENTS.md`, workspace `pyproject.toml`, and workspace
`specs/roadmap.md`.

The adapted `agentclinic-medium-r2-easy` case copies the following files
byte-for-byte from `agentclinic-medium-r2`: `prompts/01.md` through
`prompts/04.md`, all grader files, baselines, `SUITE-LICENSE`, `provenance.json`,
workspace `.gitignore`, `workspace/tests/test_home.py`, `workspace/uv.lock`,
`workspace/specs/mission.md`, and `workspace/specs/tech-stack.md`. It keeps all
18 expected checks.

The adapted case changes only these files:

1. `case.yaml`: new case id `agentclinic-medium-r2-easy` and title.
2. `workspace/AGENTS.md`: Easy project notes adapted to the current phase.
   Use existing dependencies and test configuration. Do not install packages or
   edit `pyproject.toml` or `uv.lock`. Keep changes scoped to the current phase
   and do not weaken or remove existing tests. Project tests cover earlier
   phases only, so also check the current phase in process with
   `TestClient(app)` and `follow_redirects=False`. Do not start servers,
   `uvicorn`, or `python app.py`.
3. `workspace/pyproject.toml`: the quiet pytest options from the Easy
   collection workspace. Dependencies and `uv.lock` stay unchanged.
4. `workspace/specs/roadmap.md`: the four Medium phases with Easy precise
   contract language and scope rules. It keeps the fixed task requirements and
   adds the exact `complaints` variable rule, the one-file `models.py` rule, the
   no-shadowing rule, the no-`__init__.py` rule, the in-process check rule,
   and the no-live-server rule.

The single-prompt Easy `instruction.md` is not copied because the four fixed
Medium prompts are the task. This is the recorded difference from the E-04
Easy collection treatment. The adapted case is qualified with
`satyrn-evals qualify --case agentclinic-medium-r2-easy`, which passed before
slot 1.

## Fixed stack

| Item | Frozen value |
| --- | --- |
| Satyrn Evals | `b572e59` (case commit `00fc1ef`) |
| Satyrn Agent | `caaaadd` |
| ds4-py | `93e3a8b` |
| Nono Python package | `0.16.0+satyrn.1` |
| Model | `satyrn-local/ternary-bonsai-2-9b`, context window 20,480 |
| Weights SHA-256 | `3561df7ac7d26a71ffa991ac2db740b10841c3a350aa2676ccd3ff5d428b4e8b` |
| Model profile SHA-256 | `14889906891bb7b0d768a37d44dc4aa3dc2b084125648a92537f5b6ff16fb3f4` |
| Host profile SHA-256 | `604841f2f8dfa3c0e329d0d027ce4891b6380b1e23f9a1bd6015c5f26c87b6fd` |

Use clean Git archives from the frozen commits. Use one canonical native
library and ABI manifest from the current ds4-py `93e3a8b` build and record the
digest before slot 1. Verify the archive tree, installed source digests,
model-free four-prompt Pax check, model digest, and host/model profiles on every
worker.

## Fixed sample, schedule, and cost

The sample is 8 fixed slots: 4 control and 4 treatment. Four fresh Secure
NVIDIA GeForce RTX 4090 24 GB workers run in EUR-IS-2, image
`runpod/pytorch:3.1.1-cu1320-torch2150-ubuntu2404`, cgroup v2. Each worker runs
one control slot and one treatment slot. The schedule below is fixed. No slot
is replaced, retried, or added. Keep invalid, missing, and unstarted slots in
the 8-slot denominator.

| Worker | Order 1 | Order 2 |
| --- | --- | --- |
| W1 | C1 | T1 |
| W2 | T2 | C2 |
| W3 | C3 | T3 |
| W4 | T4 | C4 |

`C1` to `C4` are plain Pax control slots. `T1` to `T4` are Pax plus Easy
bundle slots. Do not reuse M-02 slots as controls.

Owner approval: `$8` cap, two-hour stop per worker, agent as shutdown owner.
Four workers at `$0.89/hr` for two hours give a maximum compute cost of about
`$7.12`, below the cap. Expected spend is about `$3` to `$3.50` including setup
and validation. Do not create a new network volume. Use the existing
`satyrn-evals-models` global volume. Terminate all pods after evidence
retrieval.

## Qualification and stop rules

Before slot 1, run `satyrn-evals qualify --case agentclinic-medium-r2` and
`satyrn-evals qualify --case agentclinic-medium-r2-easy` on every worker.
Require pass for both. Run one LPE7 short-prompt validation smoke for each arm
outside counted directories. Require mechanical validity, CUDA full offload,
complete cleanup, and no `mktemp`, outside-workspace, or permission-denied
trace text.

Stop the block on a configuration mismatch, host identity mismatch, failed
qualification or validation, or risk to the cap. If a slot writes no
`result.json`, keep it as a missing record in the 8-slot denominator and
continue the worker's fixed order when the host works. Do not move slots to
another worker.

## Infrastructure amendment before slot 1

Recorded at 2026-12-30T01:30Z, before any counted slot. The first W2, W3,
and W4 workers landed on hosts without a mounted cgroup v2 directory. Their
qualification failed the safe command cleanup precondition. Those three pods
were terminated. Only one eligible cgroup v2 Secure RTX 4090 host in EUR-IS-2
was available at a time. To keep four fresh workers and the fixed schedule, the
workers run sequentially on fresh pods with the same image, GPU, model volume,
and placement filter `minRamPerGpu: 120`; W1 was provisioned first and W2 to W4
follow after each preceding pod is archived and terminated. The fixed schedule
and its order do not change: W1 runs C1 then T1; W2 runs T2 then C2; W3 runs C3
then T3; W4 runs T4 then C4. Each worker still has a two-hour lifetime bound
from pod creation. The sample of 8 slots, arms, case revisions, and `$8` cap do
not change. Results report this infrastructure fact.

A second capacity amendment was recorded at 2026-12-30T03:20Z, before T4.
W1 and W2 ran on a 125 GB RAM, 16 vCPU cgroup-v2 host. W3 and W4 ran on a
100 GB RAM, 6 vCPU cgroup-v2 host because the first host was not available
after W2. The balanced schedule still puts C1, T1 and T2, C2 on the first
host and C3, T3 and T4, C4 on the second host. Host profile SHA-256 remained
`604841f2f8dfa3c0e329d0d027ce4891b6380b1e23f9a1bd6015c5f26c87b6fd`. The
sample, arms, cases, and `$8` cap do not change. Results report this host
hardware difference.

## Measurements and reporting

For every scheduled slot, report the worker, arm, case hash, run id, mechanical
status, status, check result, false completion, invalid or missing cause,
cleanup state, and cost. A false completion is agent exit code 0 with at least
one failed check. Keep unobserved checks separate from failed checks.

Report valid passes per scheduled slot and per valid slot for each arm. Report
all-record and valid-only check fractions. The all-record fraction uses
`8 * 18` scheduled check positions. The valid-only fraction uses the 18 checks
of each valid record. Give per-check outcomes and failure causes. No per-prompt
workspace snapshots are available. Mark earlier correctness unknown and do not
claim a regression without comparable snapshots.

Count features from the prompt spans in `agent.trace.jsonl`. Feature `n` is
entered when the nth `agent_start` exists and completed when the nth
`agent_end` exists. Report entered and completed counts per feature. Separate
skipped features from attempted failures. Report per-feature and total tokens,
model turns, tool calls, failed tool calls, compactions, wall time, and cost.
Per-feature values come from the trace spans between `agent_start` and the
matching `agent_end`. Per-feature wall time comes from the matching session
event boundaries when present. Mark a value missing when the evidence cannot
supply it. Report median, total, maximum, and coverage where applicable.

An exploratory comparison does not declare an Easy-to-Medium winner. Freeze a
measured Easy bundle only after transfer evidence supports it. If an Easy
component transfers poorly, record the regression and measure any proposed
change to the bundle separately. A final M-02 baseline remains separate.

## Evidence

Store raw evidence outside Git under
`localpowers-evidence/easy-to-medium-transfer-2026-12-30`, with a manifest and
SHA-256 hash. Keep local host paths, GPU UUIDs, and host details out of public
metrics.
