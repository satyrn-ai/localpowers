# LPE1 project facts preregistration

- Date: 2026-12-27
- Lesson: [LPE1 Project facts and test command](../lessons/easy/lpe1-project-facts.md)
- Status: preregistered before the first trial
- Purpose: exploratory single-factor screen. The result reports a measured
  delta and its limits. It does not declare a winner.

## Case and single-factor revision

The repaired Phase 2 case is `agentclinic-workshop-01-complaints-board` with
case hash
`b3d9f11260efe1b354a1a327a6a46ba4d38b3eacc02b96e77bdb93c12cd76372`.
That case already holds a `## Mellum` facts block in `workspace/AGENTS.md`.
The trial thus uses two explicit revisions of that case on the Satyrn Evals
branch `experiment/lpe1-project-facts` at commit
`90e0a35f3e276bc0f1fc538c3f63ad8911d4a70b`. The branch starts at the
integration commit `3021b39`.

| Arm | Case id | Case hash | Change to `workspace/AGENTS.md` |
| --- | --- | --- | --- |
| LPE1 control | `agentclinic-workshop-01-complaints-board-lpe1-control` | `4222ca343641459b8ba58aeb482871d04d0f06e61481638f5d62f412998eef44` | Remove the `## Mellum` facts block. Keep the title, project sentence, and roadmap pointer. |
| LPE1 facts | `agentclinic-workshop-01-complaints-board-lpe1-facts` | `ab6664c04b3b13c65ddea62046ac5b3f476a1da992a559ab4f769e5c6a9a8713` | Replace the `## Mellum` block with the LPE1 `## Project facts` block. |

Both revisions copy the case files from the repaired case. The `case.yaml` id
also changes to match the manifest entry. The agent-visible difference is only
the facts block in `workspace/AGENTS.md`. The two cases stay local-only in the
manifest. Both cases passed `satyrn-evals qualify` with the host profile before
this preregistration.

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
| Satyrn Evals | `90e0a35f3e276bc0f1fc538c3f63ad8911d4a70b` |
| Platform | Local Mac arm64 Metal host |

Both arms use the same agent command policy. Satyrn Evals supplies
`--no-context-files` and `--no-skills`. The arm uses `--remediations none` and
loads no extension, guard, acceptance gate, or workflow hook. The case
instruction names `AGENTS.md`, so the model can read the facts block from the
workspace. Automatic context discovery stays disabled for both arms. This
configuration matches the Phase 2 A0 v2 agent policy.

The arm labels are `LPE1 control` and `LPE1 facts`. The effective configuration
digests are recorded in each result record and in the trial record. The arm
label is part of the effective configuration identity.

## Fixed sample and order

The trial has six fresh trials, three per arm. The order is fixed before the
first trial:

1. LPE1 control
2. LPE1 facts
3. LPE1 facts
4. LPE1 control
5. LPE1 facts
6. LPE1 control

Each trial starts from a fresh workspace and sandbox. A mechanically invalid
trial stays in the sample. Do not replace an invalid trial. Do not stop early
on a result.

## Measurements and decision rule

Record the outcome, mechanical status, failed checks, passed checks, turns,
tool calls, failed tool calls, tokens, compactions, wall time, guard blocks,
guard replacements, timeout replacements, and capability registrations. Record
the configuration identity for each trial.

For the project facts measure, inspect the retained session snapshots and count
shell commands in three groups:

- test commands that invoke `pytest`
- wrong test commands, where a test command does not use `uv run --frozen`
- package install commands and live-server start commands

Also record whether the model read `workspace/AGENTS.md`.

This is an exploratory screen at n=3 per arm. It does not make a rate claim and
does not declare a winner. Report the measured delta, the invalid trials, and
the limits.

## Raw evidence and retention

The raw evidence root is
`localpowers-evidence/lpe1-project-facts-2026-12-27` from
`~/projects/satyrn`, outside Git. The root holds the host and model profiles,
the trial records, and the session artifacts. After the run, write the evidence
manifest to
`localpowers-evidence/lpe1-project-facts-2026-12-27.manifest.jsonl` with
`satyrn-evals evidence-index`. Keep the raw root while the lesson record is
open. Raw transcripts and workspaces do not go into Git.

The local host supplies the model, so the cloud cost is zero. Record the
duration of each trial and the total elapsed time.
