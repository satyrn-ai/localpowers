# LPE3 developer frame system-prefix preregistration

- Date: 2026-12-28
- Lesson: [LPE3 Developer frame](../lessons/easy/lpe3-developer-frame.md)
- Status: preregistered before the first corrected trial.
- Purpose: exploratory single-factor screen. The result reports a measured
  delta and its limits. It does not declare a winner.

## Superseded first screen

The first LPE3 screen is invalid. Both treatment trials were mechanically
invalid. Trial 1 hit the 1,200-second timeout. Trial 2 hit the 200-request
limit and had a cleanup monitor race. The screen had no valid treatment
trials. The records are:

- [First LPE3 preregistration](2026-12-28-lpe3-developer-frame-preregistration.md)
- [First LPE3 results](2026-12-28-lpe3-developer-frame-results.md)

The first raw evidence root
`localpowers-evidence/lpe3-developer-frame-n2-shared-control-2026-12-28` and
its manifest remain historical evidence. Do not delete them. This corrected
run replaces the first screen as the LPE3 measurement.

The harness fixes are in Satyrn Evals commit
`613c3ab93429ce1d846148851e2f9fc155328a93` and Satyrn Agent commit
`4abd1a7f058e493a0875b67d3f2650a3e788e425`:

- Satyrn Evals treats an empty-port `task_name_for_pid` result as an exited
  process. It also adds the case `inputs.system_prefix` file input.
- Satyrn Agent adds `--system-prefix TEXT` and prepends the text to the system
  instructions.

No harness source changes occur in this thread or in this experiment.

## Case and single-factor revision

The control arm reuses the two retained LPE5 control records from
`localpowers-evidence/lpe5-quiet-pytest-n2-2026-12-27`. Both records use the
repaired Phase 2 case `agentclinic-workshop-01-complaints-board` with case
hash
`b3d9f11260efe1b354a1a327a6a46ba4d38b3eacc02b96e77bdb93c12cd76372`, the arm
label `LPE5 control`, and the same base case, model profile, host profile,
agent version, and runtime policy. The baseline is reused. No fresh control
trials run.

The treatment arm uses a corrected revision on the Satyrn Evals branch
`experiment/lpe3-developer-frame-system-prefix` at commit
`597da395533ad89f6209d5350346cb0034960f75`. The branch starts at the
integration commit `613c3ab93429ce1d846148851e2f9fc155328a93`.

| Arm | Source | Case id | Case hash | Change |
| --- | --- | --- | --- | --- |
| LPE5 control | Two retained LPE5 control records | `agentclinic-workshop-01-complaints-board` | `b3d9f11260efe1b354a1a327a6a46ba4d38b3eacc02b96e77bdb93c12cd76372` | No change. |
| LPE3 developer frame | Two fresh trials | `agentclinic-workshop-01-complaints-board-lpe3-developer-frame-system-prefix` | `d4395d836ac06384f347b441fb4b9f4c6019d0a8a60bc3a502ff6eb8d426209d` | Declare `inputs.system_prefix` and add its hidden workspace file. |

The corrected revision copies the base case files. The `case.yaml` id changes
to match the manifest entry, and `inputs.system_prefix` names
`.lpe3/developer-frame.txt` below the workspace. The file holds only this
sentence:

```text
You are an experienced, meticulous python developer working in a spec driven paradigm.
```

`instruction.md` stays byte-identical to the base case. Every other workspace
file and every grader file stays byte-identical to the base case. The hidden
prefix file is part of the authored workspace and the pristine snapshot. The
experiment does not stack LPE1, LPE2, LPE5, or any other lesson. The two cases
stay local-only in the manifest. The corrected case passed `satyrn-evals
qualify` with the host profile before this preregistration.

The treatment changes only the system instructions. Satyrn Evals loads the
`system_prefix` text and passes it to Satyrn Agent with `--system-prefix`.
Satyrn Agent prepends the sentence and a blank line to its system instructions.
The task prompt, `instruction.md`, stays the same in both arms.

The shared control records use arm label `LPE5 control` and effective
configuration hash
`59b4f1a0d00a7ba4003a0edf1e902b4e641276844734ca0cd98c1a413d2e1f4e`. The
command digest is
`7b61b651efd7f1e6255429c731aa88c63f3cc89d8303c0a5589d7748b95d0c88` and the
input digest is
`a435333852720e1d3de3f2b07ac491fdf14e23b9c0e6fa0204e375a8723543dc`. A fresh
control under the corrected harness would have the same recorded configuration
and differ only by the arm label in the effective configuration hash. The
shared control records come from before the two harness fix commits. That
revision difference is a limit. The treatment arm uses arm label
`LPE3 developer frame`. The declared system prefix changes the treatment
command and input digests.

## Model, agent, and configuration

| Item | Value |
| --- | --- |
| Model | `satyrn-local/ternary-bonsai-2-9b` |
| Weights SHA-256 | `7a89ab48f5038c704480f60781f9b8d4035351f5f6beb7d11fad80001fde23f9` |
| Model profile SHA-256 | `dbd52e6e4bdad767caa4ed56f5ace629c3f12b6488c13b6ee352fc1ea93957c5` |
| Host profile SHA-256 | `656b661bdcc38ecd35f992c421f525441600128b733ea1da933ebca4bde0345a` |
| Provider | `nono` `0.16.0` |
| Inference package | `prism-b12335-2a9effa+2a9effa08` |
| Agent | `satyrn-agent` `0.1.0` at `4abd1a7f058e493a0875b67d3f2650a3e788e425` |
| ds4-py | `45170e2523988d61b88c4677aa1aea5a7a21c702` |
| Satyrn Evals harness | `613c3ab93429ce1d846148851e2f9fc155328a93` |
| Satyrn Evals case branch | `597da395533ad89f6209d5350346cb0034960f75` |
| Platform | Local Mac arm64 Metal host |

Both arms use the same agent command policy. Satyrn Evals supplies
`--no-context-files` and `--no-skills`. The runtime uses `--remediations none`
and loads no extension, guard, acceptance gate, or workflow hook. Automatic
context discovery stays disabled for both arms.

The arm labels are `LPE5 control` for the shared baseline and
`LPE3 developer frame` for the fresh treatment trials. The effective
configuration digests are recorded in each result record and in the trial
record. The arm label is part of the effective configuration identity.

## Fixed sample and order

The counted sample has two shared control records and two fresh treatment
trials. The shared control records are the LPE5 control runs
`pydantic-evals-20261228T025503Z-7db85d` and
`pydantic-evals-20261228T030903Z-668080` from the retained LPE5 root. No fresh
control trials run.

The two fresh treatment trials run in this fixed order:

1. LPE3 developer frame
2. LPE3 developer frame

Each fresh trial starts from a fresh workspace and sandbox. A mechanically
invalid trial stays in the sample. Do not replace an invalid trial. Do not
stop early on a result.

## Measurements and decision rule

Record the outcome, mechanical status, failed checks, passed checks, turns,
tool calls, failed tool calls, input tokens, output tokens, total tokens,
compactions, wall time, guard blocks, guard replacements, timeout replacements,
and capability registrations. Record the configuration identity for each trial.
Record whether the system-prefix text reaches the agent command and the
recorded trial artifacts.

This is an exploratory screen at n=2 per arm. It does not make a rate claim and
does not declare a winner. Report the measured delta, the invalid trials, and
the limits.

## Raw evidence and retention

The fresh raw evidence root for the two treatment trials is
`localpowers-evidence/lpe3-developer-frame-system-prefix-n2-shared-control-2026-12-28`
from `~/projects/satyrn`, outside Git. The root holds the host and model
profiles, the trial records, and the session artifacts. The shared control
records stay in `localpowers-evidence/lpe5-quiet-pytest-n2-2026-12-27`. The
first LPE3 root stays in
`localpowers-evidence/lpe3-developer-frame-n2-shared-control-2026-12-28` as
historical evidence. After the run, write the evidence manifest for the fresh
root to
`localpowers-evidence/lpe3-developer-frame-system-prefix-n2-shared-control-2026-12-28.manifest.jsonl`
with `satyrn-evals evidence-index`. Keep the raw roots while the lesson record
is open. Raw transcripts and workspaces do not go into Git.

The local host supplies the model, so the cloud cost is zero. Record the
duration of each trial and the total elapsed time.
