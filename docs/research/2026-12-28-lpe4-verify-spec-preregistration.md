# LPE4 verify the spec preregistration

- Date: 2026-12-28
- Lesson: [LPE4 Verify the whole spec](../lessons/easy/lpe4-verify-spec.md)
- Status: preregistered before the first counted trial.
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

The verification arm uses a new revision on the Satyrn Evals branch
`experiment/lpe4-verify-spec` at commit
`ee5b05bc182576cae2d715822d0818f3298df585`. The branch starts at the
integration commit `597da395533ad89f6209d5350346cb0034960f75`.

| Arm | Source | Case id | Case hash | Change to `instruction.md` |
| --- | --- | --- | --- | --- |
| LPE5 control | Two retained LPE5 control records | `agentclinic-workshop-01-complaints-board` | `b3d9f11260efe1b354a1a327a6a46ba4d38b3eacc02b96e77bdb93c12cd76372` | No change. |
| LPE4 verify spec | Two fresh trials | `agentclinic-workshop-01-complaints-board-lpe4-verify-spec` | `a3f3ea52487a43b9bf826a698e9305e9b84bc1a1b3890aee86d70f31b9b2d337` | Append the verification guidance and the test-command completion rule. |

The verification revision copies the base case files. The `case.yaml` id also
changes to match the manifest entry. Every other workspace file and every
grader file stays byte-identical to the base case. The agent-visible difference
is only the appended text in `instruction.md`:

```text
Before you finish, check that every requirement the spec lists is present in your code, and run the project's own tests to confirm — do not finish while a requirement is unimplemented or a test you can run is failing. Reading the files is not verification; run them.

The task is complete only when the test command exits 0. On failure, read the output, change the code, and run the command again.
```

The base project facts stay the same in both arms. The `## Mellum` block in
`workspace/AGENTS.md` stays unchanged, and `workspace/pyproject.toml` stays
unchanged. The experiment does not stack LPE1, LPE2, LPE3, LPE5, or any other
lesson. No extension, guard, acceptance gate, or workflow hook is loaded. The
two cases stay local-only in the manifest. The verification case passed
`satyrn-evals qualify` with the host profile before this preregistration. No
harness source changes are in this experiment.

The shared control records use arm label `LPE5 control` and effective
configuration hash
`59b4f1a0d00a7ba4003a0edf1e902b4e641276844734ca0cd98c1a413d2e1f4e`. The
command digest is
`7b61b651efd7f1e6255429c731aa88c63f3cc89d8303c0a5589d7748b95d0c88` and the
input digest is
`a435333852720e1d3de3f2b07ac491fdf14e23b9c0e6fa0204e375a8723543dc`. An
`instruction.md` change does not change the command or input digest. A fresh
LPE4 control would differ from the shared control only by the arm label in the
effective configuration hash. The shared control records come from before the
two harness fix commits. That revision difference is a limit. The treatment
arm uses arm label `LPE4 verify spec`.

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
| Satyrn Evals case branch | `ee5b05bc182576cae2d715822d0818f3298df585` |
| Platform | Local Mac arm64 Metal host |

Both arms use the same agent command policy. Satyrn Evals supplies
`--no-context-files` and `--no-skills`. The runtime uses `--remediations none`
and loads no extension, guard, acceptance gate, or workflow hook. Automatic
context discovery stays disabled for both arms. The case instruction names
`AGENTS.md`, so the model can read the project notes from the workspace.

The arm labels are `LPE5 control` for the shared baseline and
`LPE4 verify spec` for the fresh treatment trials. The effective configuration
digests are recorded in each result record and in the trial record. The arm
label is part of the effective configuration identity.

## Fixed sample and order

The counted sample has two shared control records and two fresh verification
trials. The shared control records are the LPE5 control runs
`pydantic-evals-20261228T025503Z-7db85d` and
`pydantic-evals-20261228T030903Z-668080` from the retained LPE5 root. No fresh
control trials run.

The two fresh verification trials run in this fixed order:

1. LPE4 verify spec
2. LPE4 verify spec

Each fresh trial starts from a fresh workspace and sandbox. A mechanically
invalid trial stays in the sample. Do not replace an invalid trial. Do not
stop early on a result.

## Measurements and decision rule

Record the outcome, mechanical status, failed checks, passed checks, turns,
tool calls, failed tool calls, input tokens, output tokens, total tokens,
compactions, wall time, guard blocks, guard replacements, timeout replacements,
and capability registrations. Record the configuration identity for each trial.

Record the number of test command runs. A test command is a shell tool call
whose command text invokes `pytest`. The count includes commands that failed
before tests ran and pipeline commands such as `2>&1 | tail`.

This is an exploratory screen at n=2 per arm. It does not make a rate claim and
does not declare a winner. Report the measured delta, the invalid trials, and
the limits.

## Raw evidence and retention

The fresh raw evidence root for the two verification trials is
`localpowers-evidence/lpe4-verify-spec-n2-shared-control-2026-12-28` from
`~/projects/satyrn`, outside Git. The root holds the host and model profiles,
the trial records, and the session artifacts. The shared control records stay
in `localpowers-evidence/lpe5-quiet-pytest-n2-2026-12-27`. After the run, write
the evidence manifest for the fresh root to
`localpowers-evidence/lpe4-verify-spec-n2-shared-control-2026-12-28.manifest.jsonl`
with `satyrn-evals evidence-index`. Keep both raw roots while the lesson
record is open. Raw transcripts and workspaces do not go into Git.

The local host supplies the model, so the cloud cost is zero. Record the
duration of each trial and the total elapsed time.
