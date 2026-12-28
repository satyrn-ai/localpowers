# LPE12 completion follow-up prompts preregistration

- Date: 2026-12-28
- Lesson: [LPE12 Completion follow-up prompts](../lessons/easy/lpe12-completion-followups.md)
- Status: preregistered before the first counted trial.
- Purpose: exploratory single-factor screen at n=2 per arm. The result reports
  a measured delta and its limits. It does not declare a winner.

## Case and configuration variant

Both arms run fresh trials on the base case
`agentclinic-workshop-01-complaints-board` with case hash
`b3d9f11260efe1b354a1a327a6a46ba4d38b3eacc02b96e77bdb93c12cd76372`. The case
content does not change, so both arms use the same case hash. The experiment
does not reuse any earlier control record.

This experiment compares one factor: the fixed capped completion follow-up
rule. Both arms use the same model, model profile, host profile, case, agent
policy, and workspace. The control arm keeps the plain Satyrn Agent reply
behavior. The treatment arm adds `--completion-followups`.

The support change is in Satyrn Agent `d6a232c` and Satyrn Evals `dd1c6a3`.
Satyrn Evals accepts `--completion-followups` for Satyrn Agent only. It passes
`--completion-followups` to Satyrn Agent and records the caps in
`agent-config.json`. Pi rejects the option. Satyrn Agent runs the fixed rule in
the same session and emits `completion_check` and `completion_followup` events.
The harness maps the caps into `configuration.runtime.completion_followups` and
the events into the trace metrics. The option is explicit and default-off.
Existing arms keep their command and effective configuration identity. The
experiment branch `experiment/lpe12-completion-followups` points at Satyrn
Evals commit `dd1c6a37f81c80b5a9f329976c3194d0de0bfa65` and has no case commit.

The fixed rule is:

```text
Empty reply: Continue. (at most 3)
Refused finish: Continue. (at most 1)
Question: skip questions once
```

An empty reply is an empty or whitespace reply, a printed tool call that
starts with `{"name"`, or a printed `<tool_call>` block. A refused finish is a
`finish_refused` session event. A question is a reply that ends with `?`. The
skip-questions prompt is:

```text
Skip the questions; the task requirements have the decisions. Continue and complete the task.
```

The caps count each reason separately and reset for each base prompt. The
plain arm has no finish check, so the refused-finish branch is expected to fire
zero times in the counted trials. The support tests cover the branch.

| Arm | Case id | Case hash | Agent policy |
| --- | --- | --- | --- |
| LPE12 control | `agentclinic-workshop-01-complaints-board` | `b3d9f11260efe1b354a1a327a6a46ba4d38b3eacc02b96e77bdb93c12cd76372` | Plain Satyrn Agent with `--no-context-files --no-skills` and `--remediations none`. |
| LPE12 follow-ups | `agentclinic-workshop-01-complaints-board` | `b3d9f11260efe1b354a1a327a6a46ba4d38b3eacc02b96e77bdb93c12cd76372` | Same policy plus `--completion-followups`. |

Both arms use `--remediations none`. No extension, guard, acceptance gate, or
workflow hook is loaded. Automatic skill and context discovery stay disabled
for both arms. Stock Satyrn Agent has no MCP, code mode, or tool search
capability in this stack. The experiment does not stack any other Easy lesson.
Pi is not run in this trial.

The control command digest is
`7b61b651efd7f1e6255429c731aa88c63f3cc89d8303c0a5589d7748b95d0c88`. The
treatment command digest is
`3496dd3099e79c965eb5b9d90c48adec9fbfb2a4a45665d3dfaaed17c87346b8`. Both arms
have input digest
`a435333852720e1d3de3f2b07ac491fdf14e23b9c0e6fa0204e375a8723543dc`. The arm
labels are `LPE12 control` and `LPE12 follow-ups`. The control effective
configuration hash is
`202ceb7164a50be04fecf1af1d63dee41eec50896187959745a2553ac14cb15e`. The treatment
effective configuration hash is
`4d4af712338fdd521463f01609d0b14fcbd8f05ca10a3b3410b49daf85d6c706`. The
model-free command check confirmed that only the treatment command includes
`--completion-followups`, that the treatment `agent-config.json` includes the
caps and prompt texts, and that the control `agent-config.json` has no such
field. The `qualify` proof for the base case passed with the fresh host profile
before this preregistration.

## Model, agent, and configuration

| Item | Value |
| --- | --- |
| Model | `satyrn-local/ternary-bonsai-2-9b` |
| Weights SHA-256 | `7a89ab48f5038c704480f60781f9b8d4035351f5f6beb7d11fad80001fde23f9` |
| Model profile SHA-256 | `dbd52e6e4bdad767caa4ed56f5ace629c3f12b6488c13b6ee352fc1ea93957c5` |
| Context window | `20480` tokens |
| Model-profile application | off in both arms |
| Host profile SHA-256 | `656b661bdcc38ecd35f992c421f525441600128b733ea1da933ebca4bde0345a` |
| Provider | `nono` `0.16.0` |
| Inference package | `prism-b12335-2a9effa+2a9effa08` |
| Agent | `satyrn-agent` `0.1.0` at `d6a232c` |
| ds4-py | `45170e2523988d61b88c4677aa1aea5a7a21c702` |
| Satyrn Evals harness | `dd1c6a37f81c80b5a9f329976c3194d0de0bfa65` |
| Satyrn Evals branch | `experiment/lpe12-completion-followups` |
| Platform | Local Mac arm64 Metal host |

Both arms keep the model-profile application off. The model profile supplies
the model id, weights digest, and context window. The Satyrn Agent default
output, seed, and sampling settings stay fixed in both arms. The completion
follow-up rule is the only configuration factor.

## Fixed sample and order

The counted sample has four fresh trials, two per arm. The order is fixed
before the first trial:

1. LPE12 control
2. LPE12 follow-ups
3. LPE12 follow-ups
4. LPE12 control

Each trial starts from a fresh workspace and sandbox. A mechanically invalid
trial stays in the sample. Do not replace an invalid trial. Do not stop early
on a result. No old trial record is in the sample.

## Measurements and decision rule

Record the outcome, mechanical status, failed checks, passed checks, turns,
tool calls, failed tool calls, input tokens, output tokens, total tokens,
compactions, wall time, truncation or parse failures, guard blocks, guard
replacements, timeout replacements, capability registrations, capability ids,
and out-of-layout files. Record the configuration identity for each trial.

Also record these LPE12 measures for each trial:

- the `agent-config.json` completion follow-up field.
- the `configuration.runtime.completion_followups` object from the public
  record and the matching `configuration_effective` session event.
- the `completion_check` events and their reasons.
- the `completion_followup` events, their reasons, prompts, and counts.
- the public record `metrics.followups`, `metrics.empty_turns`,
  `metrics.refused_finishes`, and `metrics.question_turns`.
- whether each follow-up mechanism fired where claimed, and whether any cap
  was exceeded.

Check that every treatment trial records the fixed caps and prompt texts in
`agent-config.json` and in the runtime configuration, and that every control
trial omits them. Check that every empty reply, refused finish, or question
that produced a follow-up has a matching `completion_followup` event and that
the caps are 3, 1, and 1. Report any harness fault or configuration mismatch.

This is an exploratory screen at n=2 per arm. It does not make a rate claim and
does not declare a winner. Report the measured delta, the invalid trials, and
the limits.

## Raw evidence and retention

The fresh raw evidence root for the four trials is
`localpowers-evidence/lpe12-completion-followups-n2-2026-12-28` from
`~/projects/satyrn`, outside Git. The root holds the host profile, the model
profile, the trial records, and the session artifacts. After the run, write the
evidence manifest for the fresh root to
`localpowers-evidence/lpe12-completion-followups-n2-2026-12-28.manifest.jsonl`
with `satyrn-evals evidence-index`. Keep the raw root while the lesson record is
open. Raw transcripts and workspaces do not go into Git.

The local host supplies the model, so the cloud cost is zero. Record the
duration of each trial and the total elapsed time.
