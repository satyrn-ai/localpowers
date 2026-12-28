# Developer frame

Prepend a meticulous, spec-driven Python developer role to the agent prompt.

- **Lesson:** LPE3
- **Status:** measured exploratory screen. No winner.
- **Mechanism:** persuasion
- **Easy rule:** no extensions, guards, or workflow hooks
- **Case:** `agentclinic-workshop-01-complaints-board` (`b3d9f11260ef`) and
  `agentclinic-workshop-01-complaints-board-lpe3-developer-frame`
  (`ae831f361d5b`)
- **Model profile:** `satyrn-local/ternary-bonsai-2-9b`, profile SHA-256
  `dbd52e6e4bdad767caa4ed56f5ace629c3f12b6488c13b6ee352fc1ea93957c5`

## Problem

A model that finds the right layout still ships careless, unchecked mistakes
and declares done early.

## Eval case

The shared control arm uses the repaired AgentClinic Phase 2 case
`agentclinic-workshop-01-complaints-board` with case hash
`b3d9f11260efe1b354a1a327a6a46ba4d38b3eacc02b96e77bdb93c12cd76372`. The two
control records are reused LPE5 control records from the retained LPE5 root.
No fresh control trials ran.

The developer frame arm uses a new revision on the Satyrn Evals branch
`experiment/lpe3-developer-frame` at commit
`be95770ae2d8bffe60a802836be527d4dbc794a2`. The branch starts at the
integration commit `cfb1a003b8335342ba209f87c67107de2481b276`. The developer
frame case hash is
`ae831f361d5b7943c348a4272ae8be18796f0a36579165c1e743deef7307ecac`. The
revision copies the base case files. The `case.yaml` id changes to match the
manifest entry. The workspace, grader, baselines, provenance, interface,
sandbox, expected checks, and metadata stay unchanged. The agent-visible
difference is only the role sentence at the start of `instruction.md`.

Both arms use the same model, Satyrn Agent `0.1.0`, provider `nono` `0.16.0`,
and agent policy. The policy supplies `--no-context-files` and `--no-skills`
and uses `--remediations none`. The Satyrn Agent commit is `69678b8`, the
ds4-py commit is `45170e2`, and the host profile SHA-256 is
`656b661bdcc38ecd35f992c421f525441600128b733ea1da933ebca4bde0345a`. Both arms
include the same base project notes and the same `workspace/pyproject.toml`. The experiment does not stack LPE1,
LPE2, LPE5, or any other lesson. No extension, guard, acceptance gate, or
workflow hook is loaded. The two cases stay local-only in the manifest. The
Satyrn Evals harness is `c6cd700`, and this experiment changes no harness
source.

The LPE3 writeup describes a prepend to the system prompt. The Satyrn Evals
case format has no system-prompt input, and the Satyrn Evals Satyrn Agent
command does not pass `--system`. The treatment prepends the role sentence to
`instruction.md`, the first task prompt. The system prompt stays the same in
both arms. This screen measures a developer-frame task prompt, not a
system-prompt prepend. This is a limit of the screen.

## Evidence

Mellum Worker E2 prepended one role sentence to the system prompt. It moved Easy
from 2/3 to 3/3 at n=3, then n=6 read 4/6. That source evidence is in the
[Easy persuasion and configuration harvest](../../research/2026-12-27-easy-persuasion-configuration-harvest.md).

Localpowers exploratory screen at two trials per arm with a shared control
baseline:

- Preregistration:
  [LPE3 developer frame preregistration](../../research/2026-12-28-lpe3-developer-frame-preregistration.md)
- Results:
  [LPE3 developer frame results](../../research/2026-12-28-lpe3-developer-frame-results.md)
- Fresh raw evidence root:
  `localpowers-evidence/lpe3-developer-frame-n2-shared-control-2026-12-28`
  from `~/projects/satyrn`, outside Git
- Fresh manifest SHA-256:
  `0a18cf36ab6d50ecb46dcaf6969f3762997c9edce4bf5aaf17fd1bd827bcc2e1`
- Shared baseline root:
  `localpowers-evidence/lpe5-quiet-pytest-n2-2026-12-27`
- Shared baseline manifest SHA-256:
  `809e590ccd7103e9e282550807067cf7c63c3de208e067973edee9a7e3355f99`

The baseline is reused. No fresh control trials ran. The command digest and
input digest match across all four records. The effective configuration hash
input differs only in the arm label. A fresh LPE3 control would differ from the
shared control only by the arm label in the effective configuration hash.

## Change

Prepend the role sentence to `instruction.md`. The line reads:

```text
You are an experienced, meticulous python developer working in a spec driven paradigm.
```

The line sits before the `# Mission` heading. It names no suite, file, or
route. It changes the task prompt only because the case format has no
system-prompt input.

## Validation

The counted sample has four records, two per arm. Both shared control trials
were mechanically valid with complete cleanup. Both developer frame trials
were mechanically invalid with complete cleanup. No trial passed. No guard
block, guard replacement, or timeout replacement fired. Both arms recorded 11
capability registrations per trial. The role sentence is present in the trial
`instruction.md` artifact for both developer frame trials.

| Arm | Trials | Valid | Invalid | Passed | Valid checks | All-trial checks | Out-of-layout files | Turns median | Tokens median | Wall median | Tool errors | Compactions |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| LPE5 control | 2 | 2 | 0 | 0 | 18/26 (69.2%) | 18/26 (69.2%) | 2 | 71.0 | 39,008.5 | 340.5s | 5 | 5 |
| LPE3 developer frame | 2 | 0 | 2 | 0 | n/a | 4/26 (15.4%) | 1 | 170.0 | 54,393.5 | 742.8s | 2 | 7 |

The developer frame arm has no valid trial, so its valid check rate is not
available. The shared control arm has two valid trials and 0 of 2 passes. The
developer frame arm passed 4 of 26 checks in the all-trial count. The medians
include both developer frame trials and are descriptive only.

Developer frame trial 1 timed out at the 1,200-second agent limit with exit
code 124 and status `stopped`. It ended during a compaction. It left the app
with an import error (`NameError: name 'models' is not defined`) and all 13
checks failed. It created `test_import.py` outside the approved layout.
Developer frame trial 2 hit the 200-request limit with exit code 125 and
status `sandbox_failed`. It passed the 4 Phase 1 home checks and failed the 9
Phase 2 checks. It created and modified no workspace files. Its public record
has a `cleanup` error block with message
`The command process tree monitor failed: [Errno 5] task_name_for_pid returned an empty port for process 78700`.
The sandbox cleanup block reports complete with no error.

The shared control arm produced 2 out-of-layout files in run `668080`. The
developer frame arm produced 1 out-of-layout file in run `e8f5a7`.

The arm labels are `LPE5 control` for the shared baseline and
`LPE3 developer frame` for the fresh treatment trials. The command hash is
`7b61b651efd7f1e6255429c731aa88c63f3cc89d8303c0a5589d7748b95d0c88` for both
arms. The input hash is
`a435333852720e1d3de3f2b07ac491fdf14e23b9c0e6fa0204e375a8723543dc` for both
arms. The shared control effective configuration hash is
`59b4f1a0d00a7ba4003a0edf1e902b4e641276844734ca0cd98c1a413d2e1f4e`. The
developer frame effective configuration hash is
`e60190fad5cb83bf4590c1cba5ff37336e2717d59176cddfb8704722dc59d487`.

The four counted entries are in `scorecards/entries/` and on the
[scorecard](../../scorecard.md) page. The two shared control entries keep the
arm label `LPE5 control`. The two fresh entries use the arm label
`LPE3 developer frame`.

## Interpretation

This Easy persuasion lesson does not load an extension. Both developer frame
trials are mechanically invalid. The shared control arm has two valid trials
and no passes. The screen does not support a claim that the developer frame
improves or reduces pass rate, checks, turns, tokens, or wall time. It does
not declare a winner.

The sample is two trials per arm on one case, one model profile, and a
configuration with automatic context discovery disabled. The baseline is
reused from the LPE5 fixed sample and is from an earlier time window. A fresh
control would differ from the shared control only by the arm label in the
effective configuration hash, but the reuse is a limit.

The treatment applies the role to the task prompt, not the system prompt. A
system-prompt test needs a harness or case-input change and a new configuration
identity. The cleanup monitor failure in trial 2 is a harness finding. A
repeated fixed sample needs a decision about that failure. A repeated fixed
sample is necessary before any rate claim.

### Run it yourself

Use the Satyrn Evals branch `experiment/lpe3-developer-frame` at `be95770` for
the developer frame case revision. Start each trial from a fresh workspace
with the profile files in the raw evidence root. The shared control records
stay in the retained LPE5 root. If you run a fresh control, use the base case
in the same branch.

```bash
uv run --frozen satyrn-evals run \
  --case agentclinic-workshop-01-complaints-board-lpe3-developer-frame \
  --provider nono --agent satyrn-agent --arm "LPE3 developer frame" \
  --host-profile <host-profile.json> --model-profile <model-profile.json> \
  --run-root <run-root> --runs 1

uv run --frozen satyrn-evals run \
  --case agentclinic-workshop-01-complaints-board \
  --provider nono --agent satyrn-agent --arm "LPE5 control" \
  --host-profile <host-profile.json> --model-profile <model-profile.json> \
  --run-root <run-root> --runs 1
```
