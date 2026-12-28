# LPE6 lean discovery and tools preregistration

- Date: 2026-12-28
- Lesson: [LPE6 Lean discovery and tools](../lessons/easy/lpe6-lean-discovery-tools.md)
- Status: preregistered before the first counted trial.
- Purpose: exploratory single-factor screen at n=4 per arm. The result reports
  a measured delta and its limits. It does not declare a winner.

## Case and configuration variant

Both arms run fresh trials on the base case
`agentclinic-workshop-01-complaints-board` with case hash
`b3d9f11260efe1b354a1a327a6a46ba4d38b3eacc02b96e77bdb93c12cd76372`. The case
content does not change. The experiment does not reuse the LPE9 control
records. The configuration variant is the lean tool allowlist on the treatment
arm, selected with a new explicit harness option. The Satyrn Evals experiment
branch `experiment/lpe6-lean-discovery-tools` points at the harness commit
`1c37de8c9049a1d2e02307cd96aec30aa66e3606` and has no case commit.

The `qualify` proof for the base case passed with the fresh host profile
before this preregistration.

| Arm | Case id | Case hash | Agent policy |
| --- | --- | --- | --- |
| LPE6 control | `agentclinic-workshop-01-complaints-board` | `b3d9f11260efe1b354a1a327a6a46ba4d38b3eacc02b96e77bdb93c12cd76372` | Plain Satyrn Agent with `--no-context-files --no-skills` and the default tool profile. |
| LPE6 lean | `agentclinic-workshop-01-complaints-board` | `b3d9f11260efe1b354a1a327a6a46ba4d38b3eacc02b96e77bdb93c12cd76372` | Satyrn Agent with `--no-context-files --no-skills --tool-allowlist read_file,write_file,edit_file,run_command`. |

Both arms use `--remediations none`. No extension, guard, acceptance gate, or
workflow hook is loaded. Automatic skill and context discovery stay disabled
for both arms. Stock Satyrn Agent has no MCP, code mode, or tool search
capability in this stack. Pi keeps its fixed no-discovery flags and its
`read`, `bash`, `edit`, and `write` tool list; this experiment does not run Pi.
The experiment does not stack LPE1, LPE2, LPE3, LPE4, LPE5, LPE7, LPE8, LPE9,
or any other lesson.

The support change is explicit and default-off. Existing arms keep their
command and effective configuration identity. The control command digest is
`7b61b651efd7f1e6255429c731aa88c63f3cc89d8303c0a5589d7748b95d0c88`. The lean
command digest is
`ff539d1cbda3456396af5f587bf87413a2e1d1b10a919c91c294b40e8d9175b2`. Both arms
have input digest
`a435333852720e1d3de3f2b07ac491fdf14e23b9c0e6fa0204e375a8723543dc`. The arm
labels are `LPE6 control` and `LPE6 lean`. The model-free command check
confirmed that the lean command includes the two discovery flags and the
`--tool-allowlist read_file,write_file,edit_file,run_command` option.

## Model, agent, and configuration

| Item | Value |
| --- | --- |
| Model | `satyrn-local/ternary-bonsai-2-9b` |
| Weights SHA-256 | `7a89ab48f5038c704480f60781f9b8d4035351f5f6beb7d11fad80001fde23f9` |
| Model profile SHA-256 | `dbd52e6e4bdad767caa4ed56f5ace629c3f12b6488c13b6ee352fc1ea93957c5` |
| Host profile SHA-256 | `656b661bdcc38ecd35f992c421f525441600128b733ea1da933ebca4bde0345a` |
| Provider | `nono` `0.16.0` |
| Inference package | `prism-b12335-2a9effa+2a9effa08` |
| Agent | `satyrn-agent` `0.1.0` at `0fe511231dea4fca0afc0ee3481b76292b2f211a` |
| ds4-py | `45170e2523988d61b88c4677aa1aea5a7a21c702` |
| Satyrn Evals harness | `1c37de8c9049a1d2e02307cd96aec30aa66e3606` |
| Platform | Local Mac arm64 Metal host |

## Fixed sample and order

The counted sample has eight fresh trials, four per arm. The order is fixed
before the first trial:

1. LPE6 control
2. LPE6 lean
3. LPE6 lean
4. LPE6 control
5. LPE6 control
6. LPE6 lean
7. LPE6 lean
8. LPE6 control

Each trial starts from a fresh workspace and sandbox. A mechanically invalid
trial stays in the sample. Do not replace an invalid trial. Do not stop early
on a result. No old trial record is in the sample.

## Measurements and decision rule

Record the outcome, mechanical status, failed checks, passed checks, turns,
tool calls, failed tool calls, input tokens, output tokens, total tokens,
compactions, wall time, guard blocks, guard replacements, timeout replacements,
capability registrations, capability ids, and out-of-layout files. Record the
configuration identity for each trial.

Also record these LPE6 measures for each trial:

- the system instruction bytes from the saved session `instructions` JSON
  file;
- the first model request input tokens from the session `model_usage` event;
- the runtime `context_files` and `skills` booleans and the `tool_allowlist`
  value from the session `configuration_effective` event;
- the registered capabilities, including the `tool_allowlist` capability on
  the lean arm;
- whether the trial instruction matches the base case instruction.

Check that every lean trial actually receives `context_files=false`,
`skills=false`, and exactly the four allowed tools. Report any harness fault or
configuration mismatch.

This is an exploratory screen at n=4 per arm. It does not make a rate claim and
does not declare a winner. Report the measured delta, the invalid trials, and
the limits.

## Raw evidence and retention

The fresh raw evidence root for the eight trials is
`localpowers-evidence/lpe6-lean-discovery-tools-n4-2026-12-28` from
`~/projects/satyrn`, outside Git. The root holds the host and model profiles,
the trial records, and the session artifacts. After the run, write the evidence
manifest for the fresh root to
`localpowers-evidence/lpe6-lean-discovery-tools-n4-2026-12-28.manifest.jsonl`
with `satyrn-evals evidence-index`. Keep the raw root while the lesson record is
open. Raw transcripts and workspaces do not go into Git.

The local host supplies the model, so the cloud cost is zero. Record the
duration of each trial and the total elapsed time.
