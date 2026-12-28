# LPE2 name layout preregistration

- Date: 2026-12-28
- Lesson: [LPE2 Name the layout](../lessons/easy/lpe2-name-layout.md)
- Status: preregistered before the first counted trial. Revised to n=2 per arm
  with a shared LPE5 control baseline before the first counted layout trial.
- Purpose: exploratory single-factor screen. The result reports a measured
  delta and its limits. It does not declare a winner.

## Case and single-factor revision

The control arm reuses the two retained LPE5 control records from
`localpowers-evidence/lpe5-quiet-pytest-n2-2026-12-27`. Both records use the
repaired Phase 2 case `agentclinic-workshop-01-complaints-board` with case
hash
`b3d9f11260efe1b354a1a327a6a46ba4d38b3eacc02b96e77bdb93c12cd76372`, the arm
label `LPE5 control`, and the same model, host, agent, and Satyrn Evals runtime
configuration. The baseline is reused. No fresh control trials run.

The layout arm uses a new revision on the Satyrn Evals branch
`experiment/lpe2-name-layout` at commit
`cfb1a003b8335342ba209f87c67107de2481b276`. The branch starts at the
integration commit `404b0bdde074337878b0f77ff10014a61623bc41`.

| Arm | Source | Case id | Case hash | Change to `instruction.md` |
| --- | --- | --- | --- | --- |
| LPE5 control | Two retained LPE5 control records | `agentclinic-workshop-01-complaints-board` | `b3d9f11260efe1b354a1a327a6a46ba4d38b3eacc02b96e77bdb93c12cd76372` | No change. |
| LPE2 layout | Two fresh trials | `agentclinic-workshop-01-complaints-board-lpe2-layout` | `c5fc15dc333a6bbbfffadaa088ab5813a8037269f87a22814cb1889c059b8860` | Append one layout guidance line. |

The layout revision copies the base case files. The `case.yaml` id also
changes to match the manifest entry. The agent-visible difference is only the
appended line in `instruction.md`:

```text
Read the project's own spec or notes for where each file and route belongs, and create files at exactly those paths — do not invent your own layout.
```

The base project facts stay the same in both arms. The `## Mellum` block in
`workspace/AGENTS.md` stays unchanged, and `workspace/pyproject.toml` stays
unchanged. The experiment does not stack LPE1, LPE5, or any other lesson. The
two cases stay local-only in the manifest. Both cases passed
`satyrn-evals qualify` with the host profile before this preregistration. No
harness source changes are in this experiment.

The shared control records use arm label `LPE5 control` and effective
configuration hash
`59b4f1a0d00a7ba4003a0edf1e902b4e641276844734ca0cd98c1a413d2e1f4e`. The
command digest is
`7b61b651efd7f1e6255429c731aa88c63f3cc89d8303c0a5589d7748b95d0c88` and the
input digest is
`a435333852720e1d3de3f2b07ac491fdf14e23b9c0e6fa0204e375a8723543dc`. A fresh
LPE2 control would differ from the shared control only by the arm label in the
effective configuration hash. The treatment arm uses arm label
`LPE2 layout`.

## Model, agent, and configuration

| Item | Value |
| --- | --- |
| Model | `satyrn-local/ternary-bonsai-2-9b` |
| Weights SHA-256 | `7a89ab48f5038c704480f60781f9b8d4035351f5f6beb7d11fad80001fde23f9` |
| Model profile SHA-256 | `dbd52e6e4bdad767caa4ed56f5ace629c3f12b6488c13b6ee352fc1ea93957c5` |
| Host profile SHA-256 | `656b661bdcc38ecd35f992c421f525441600128b733ea1da933ebca4bde0345a` |
| Provider | `nono` `0.16.0` |
| Inference package | `prism-b12335-2a9effa+2a9effa08` |
| Agent | `satyrn-agent` `0.1.0` at `69678b81b5df7e915589fced9b09d8fe4f62ee26` |
| ds4-py | `45170e2523988d61b88c4677aa1aea5a7a21c702` |
| Satyrn Evals harness | `c6cd700a9ec84dbaa374af9ec44a3ba852e5a590` |
| Satyrn Evals case branch | `cfb1a003b8335342ba209f87c67107de2481b276` |
| Platform | Local Mac arm64 Metal host |

Both arms use the same agent command policy. Satyrn Evals supplies
`--no-context-files` and `--no-skills`. The arm uses `--remediations none` and
loads no extension, guard, acceptance gate, or workflow hook. Automatic context
discovery stays disabled for both arms. The case instruction names `AGENTS.md`,
so the model can read the project notes from the workspace.

The arm labels are `LPE5 control` for the shared baseline and `LPE2 layout`
for the fresh treatment trials. The effective configuration digests are
recorded in each result record and in the trial record. The arm label is part
of the effective configuration identity.

## Fixed sample and order

Two partial LPE2 runs stopped during trial 1 before the public trial record
existed. The partial runs `pydantic-evals-20261228T081056Z-8d4aa5` and
`pydantic-evals-20261228T081203Z-449ab5` have no `runs/<run>/result.json` file.
The partial attempts and the roots
`localpowers-evidence/lpe2-name-layout-n4-2026-12-28` and
`localpowers-evidence/lpe2-name-layout-n2-2026-12-28` are discarded. They do
not count in the sample or the denominator.

The counted sample has two shared control records and two fresh layout
trials. The shared control records are the LPE5 control runs
`pydantic-evals-20261228T025503Z-7db85d` and
`pydantic-evals-20261228T030903Z-668080` from the retained LPE5 root. No fresh
control trials run.

The two fresh layout trials run in this fixed order:

1. LPE2 layout
2. LPE2 layout

Each fresh trial starts from a fresh workspace and sandbox. A mechanically
invalid trial stays in the sample. Do not replace an invalid trial. Do not
stop early on a result.

## Measurements and decision rule

Record the outcome, mechanical status, failed checks, passed checks, turns,
tool calls, failed tool calls, input tokens, output tokens, total tokens,
compactions, wall time, guard blocks, guard replacements, timeout replacements,
and capability registrations. Record the configuration identity for each trial.

For the layout measure, record the out-of-layout files from the public trial
record. The grader compares the workspace with the approved layout. Record the
full `out_of_layout` list and the model file list that excludes
`.pydantic-ai-harness/` paths.

This is an exploratory screen at n=2 per arm. It does not make a rate claim and
does not declare a winner. Report the measured delta, the invalid trials, and
the limits.

## Raw evidence and retention

The fresh raw evidence root for the two layout trials is
`localpowers-evidence/lpe2-name-layout-n2-shared-control-2026-12-28` from
`~/projects/satyrn`, outside Git. The root holds the host and model profiles,
the trial records, and the session artifacts. The shared control records stay
in `localpowers-evidence/lpe5-quiet-pytest-n2-2026-12-27`. After the run, write
the evidence manifest for the fresh root to
`localpowers-evidence/lpe2-name-layout-n2-shared-control-2026-12-28.manifest.jsonl`
with `satyrn-evals evidence-index`. Keep both raw roots while the lesson
record is open. Raw transcripts and workspaces do not go into Git.

The local host supplies the model, so the cloud cost is zero. Record the
duration of each trial and the total elapsed time.
