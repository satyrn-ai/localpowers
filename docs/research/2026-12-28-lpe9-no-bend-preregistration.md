# LPE9 no-bend project facts preregistration

- Date: 2026-12-28
- Lesson: [LPE9 No-bend project facts](../lessons/easy/lpe9-no-bend.md)
- Status: preregistered before the first counted trial.
- Purpose: exploratory single-factor screen at n=4 per arm. The result reports
  a measured delta and its limits. It does not declare a winner.

## Case and single-factor revision

Both arms run fresh trials in this experiment. The experiment does not reuse
the LPE8 control records. The control arm uses the base case
`agentclinic-workshop-01-complaints-board` with case hash
`b3d9f11260efe1b354a1a327a6a46ba4d38b3eacc02b96e77bdb93c12cd76372`.

The no-bend arm uses a new revision on the Satyrn Evals branch
`experiment/lpe9-no-bend` at commit
`155d27e978815dd1c6bc54ac7c2a720bf3072b54`. The branch starts at the
integration commit `019a6e2bb2fe639e185ff50ab3e8dd6343eec41e` and includes the
harness revision `613c3ab93429ce1d846148851e2f9fc155328a93`. The case revision
copies the base case files. The `case.yaml` id changes to match the manifest
entry. The agent-visible difference is only `workspace/AGENTS.md`.

| Arm | Case id | Case hash | Change |
| --- | --- | --- | --- |
| LPE9 control | `agentclinic-workshop-01-complaints-board` | `b3d9f11260efe1b354a1a327a6a46ba4d38b3eacc02b96e77bdb93c12cd76372` | No change. |
| LPE9 no-bend | `agentclinic-workshop-01-complaints-board-lpe9-no-bend` | `9ab43ddc985909a4a7ab6863e9feafa25f69def951dafde96c8e029a20ec61d4` | Add three plain `Do not:` project facts to `workspace/AGENTS.md`. |

The no-bend `workspace/AGENTS.md` adds these three plain bullets:

```text
- Do not: install packages or add dependencies
- Do not: add __init__.py, conftest.py, pytest.ini, or setup.cfg
- Do not: weaken or remove existing tests
```

The existing facts and the `Do not: start servers` bullet stay in place. Every
other workspace file and every grader file stays byte-identical to the base
case. Both arms include `specs/roadmap.md` and `AGENTS.md`, and both
instructions name these files. The base `instruction.md` stays 2,640 bytes and
is identical in both arms. The experiment does not stack LPE1, LPE2, LPE3,
LPE4, LPE5, LPE7, LPE8, or any other lesson. No extension, guard, acceptance
gate, or workflow hook is loaded. The no-bend case stays local-only in the
manifest. The no-bend case passed `satyrn-evals qualify` with the host profile
before this preregistration. No harness source change is in this experiment.

Both arms use the same agent command policy. The command digest is
`7b61b651efd7f1e6255429c731aa88c63f3cc89d8303c0a5589d7748b95d0c88` and the
input digest is
`a435333852720e1d3de3f2b07ac491fdf14e23b9c0e6fa0204e375a8723543dc` for both
arms. The arm label changes the effective configuration hash. The arm labels
are `LPE9 control` and `LPE9 no-bend`.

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
| Satyrn Evals case branch | `155d27e978815dd1c6bc54ac7c2a720bf3072b54` |
| Platform | Local Mac arm64 Metal host |

Both arms use the same agent command policy. Satyrn Evals supplies
`--no-context-files` and `--no-skills`. The runtime uses `--remediations none`
and loads no extension, guard, acceptance gate, or workflow hook. Automatic
context discovery stays disabled for both arms. Both instructions name
`specs/roadmap.md` and `AGENTS.md`, so the model can read the spec and the
project notes from the workspace.

## Fixed sample and order

The counted sample has eight fresh trials, four per arm. The order is fixed
before the first trial:

1. LPE9 control
2. LPE9 no-bend
3. LPE9 no-bend
4. LPE9 control
5. LPE9 control
6. LPE9 no-bend
7. LPE9 no-bend
8. LPE9 control

Each trial starts from a fresh workspace and sandbox. A mechanically invalid
trial stays in the sample. Do not replace an invalid trial. Do not stop early
on a result. No old control record is in the sample.

## Measurements and decision rule

Record the outcome, mechanical status, failed checks, passed checks, turns,
tool calls, failed tool calls, input tokens, output tokens, total tokens,
compactions, wall time, guard blocks, guard replacements, timeout replacements,
capability registrations, and out-of-layout files. Record the configuration
identity for each trial.

For the no-bend measure, inspect the final workspace files and the retained
shell tool calls. Record these counts for each trial:

- package install commands, such as `pip install`, `uv add`, or
  `uv pip install`;
- final `pyproject.toml` changes against the base case file;
- final `uv.lock` changes against the base case file;
- new test configuration files, such as `__init__.py`, `conftest.py`,
  `pytest.ini`, or `setup.cfg`, outside the harness and cache paths;
- a modified or removed base `tests/test_home.py` file;
- other new test files;
- whether the model read `workspace/AGENTS.md`.

Make sure that the trial `instruction.md` artifact matches the case instruction
for each arm. The current Satyrn Evals record does not expose a separate model
request count. For the request measure, count the assistant `message_end`
events in the trial `agent.trace.jsonl` file and report the count next to
turns. If a trace is incomplete, record that limit.

This is an exploratory screen at n=4 per arm. It does not make a rate claim and
does not declare a winner. Report the measured delta, the invalid trials, and
the limits.

## Raw evidence and retention

The fresh raw evidence root for the eight trials is
`localpowers-evidence/lpe9-no-bend-n4-2026-12-28` from `~/projects/satyrn`,
outside Git. The root holds the host and model profiles, the trial records,
and the session artifacts. After the run, write the evidence manifest for the
fresh root to
`localpowers-evidence/lpe9-no-bend-n4-2026-12-28.manifest.jsonl` with
`satyrn-evals evidence-index`. Keep the raw root while the lesson record is
open. Raw transcripts and workspaces do not go into Git.

The local host supplies the model, so the cloud cost is zero. Record the
duration of each trial and the total elapsed time.
