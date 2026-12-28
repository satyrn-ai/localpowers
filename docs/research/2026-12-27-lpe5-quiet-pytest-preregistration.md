# LPE5 quiet pytest preregistration

- Date: 2026-12-27
- Lesson: [LPE5 Quiet pytest output](../lessons/easy/lpe5-quiet-pytest.md)
- Status: preregistered before the first trial. Revised to n=2 per arm before
  the first counted trial.
- Purpose: exploratory single-factor screen. The result reports a measured
  delta and its limits. It does not declare a winner.

## Case and single-factor revision

The control arm uses the repaired Phase 2 case
`agentclinic-workshop-01-complaints-board` with case hash
`b3d9f11260efe1b354a1a327a6a46ba4d38b3eacc02b96e77bdb93c12cd76372`. Its
`workspace/pyproject.toml` has no `[tool.pytest.ini_options]` block.

The quiet arm uses a new revision on the Satyrn Evals branch
`experiment/lpe5-quiet-pytest` at commit
`404b0bdde074337878b0f77ff10014a61623bc41`. The branch starts at the
integration commit `c6cd700a9ec84dbaa374af9ec44a3ba852e5a590`.

| Arm | Case id | Case hash | Change to `workspace/pyproject.toml` |
| --- | --- | --- | --- |
| LPE5 control | `agentclinic-workshop-01-complaints-board` | `b3d9f11260efe1b354a1a327a6a46ba4d38b3eacc02b96e77bdb93c12cd76372` | No change. |
| LPE5 quiet | `agentclinic-workshop-01-complaints-board-lpe5-quiet` | `e8fcd1db48c9d120f7a2f4b52afa31073413a6feaf2fc00245fd3babea13aa09` | Add the LPE5 `[tool.pytest.ini_options]` block. |

The quiet revision copies the base case files. The `case.yaml` id also changes
to match the manifest entry. The agent-visible difference is only the
`[tool.pytest.ini_options]` block in `workspace/pyproject.toml`. The two cases
stay local-only in the manifest. Both cases passed `satyrn-evals qualify` with
the host profile before this preregistration. No harness source changes are in
this experiment.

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
| Satyrn Evals case branch | `404b0bdde074337878b0f77ff10014a61623bc41` |
| Platform | Local Mac arm64 Metal host |

Both arms use the same agent command policy. Satyrn Evals supplies
`--no-context-files` and `--no-skills`. The arm uses `--remediations none` and
loads no extension, guard, acceptance gate, or workflow hook. Automatic context
discovery stays disabled for both arms. The case instruction names
`AGENTS.md`, so the model can read the project notes from the workspace.

The arm labels are `LPE5 control` and `LPE5 quiet`. The effective
configuration digests are recorded in each result record and in the trial
record. The arm label is part of the effective configuration identity.

## Fixed sample and order

An initial n=3 design was interrupted during trial 1 before the public trial
record existed. The partial run
`pydantic-evals-20261228T024746Z-4686ec` has no `runs/<run>/result.json` file.
The partial attempt and the root
`localpowers-evidence/lpe5-quiet-pytest-2026-12-27` are discarded. They do not
count in the sample or the denominator.

The counted trial has four fresh trials, two per arm. The order is fixed
before the first counted trial:

1. LPE5 control
2. LPE5 quiet
3. LPE5 quiet
4. LPE5 control

Each trial starts from a fresh workspace and sandbox. A mechanically invalid
trial stays in the sample. Do not replace an invalid trial. Do not stop early
on a result.

## Measurements and decision rule

Record the outcome, mechanical status, failed checks, passed checks, turns,
tool calls, failed tool calls, input tokens, output tokens, total tokens,
compactions, wall time, guard blocks, guard replacements, timeout replacements,
and capability registrations. Record the configuration identity for each trial.

For the quiet pytest measure, inspect the retained session snapshots and record:

- the number of shell commands that invoke `pytest`
- the test output bytes
- the output bytes for each test command

Use the latest complete session snapshot for each trial. Pair each `tool-call`
part with its `tool-return` part by `tool_call_id`. Sum the UTF-8 byte length
of `content` in the `tool-return` parts whose `run_command` command contains
`pytest`. Include all test command output, including command echoes and
truncation markers. If no complete snapshot exists, use the latest snapshot
and record that limit.

This is an exploratory screen at n=2 per arm. It does not make a rate claim and
does not declare a winner. Report the measured delta, the invalid trials, and
the limits.

## Raw evidence and retention

The fresh raw evidence root is
`localpowers-evidence/lpe5-quiet-pytest-n2-2026-12-27` from `~/projects/satyrn`,
outside Git. The root holds the host and model profiles, the trial records, and
the session artifacts. After the run, write the evidence manifest to
`localpowers-evidence/lpe5-quiet-pytest-n2-2026-12-27.manifest.jsonl` with
`satyrn-evals evidence-index`. Keep the raw root while the lesson record is
open. Raw transcripts and workspaces do not go into Git.

The local host supplies the model, so the cloud cost is zero. Record the
duration of each trial and the total elapsed time.
