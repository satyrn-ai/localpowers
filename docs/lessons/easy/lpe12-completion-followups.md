# Completion follow-up prompts

Send a capped Continue prompt after an empty reply or a refused finish so the
model can complete the work.

- **Lesson:** LPE12
- **Status:** measured exploratory screen. No winner.
- **Mechanism:** persuasion and harness configuration
- **Easy rule:** no extensions, guards, or workflow hooks
- **Case:** `agentclinic-workshop-01-complaints-board` (`b3d9f11260ef`) in
  both arms
- **Model profile:** `satyrn-local/ternary-bonsai-2-9b`, profile SHA-256
  `dbd52e6e4bdad767caa4ed56f5ace629c3f12b6488c13b6ee352fc1ea93957c5`
- **Model and context window:** context window `20480` tokens, model-profile
  application off in both arms

## Problem

A run stops with an empty reply, a question, or a refused finish while a small
fix remains.

## Eval case

Both arms run the repaired AgentClinic Phase 2 case
`agentclinic-workshop-01-complaints-board` with case hash
`b3d9f11260efe1b354a1a327a6a46ba4d38b3eacc02b96e77bdb93c12cd76372`. The
experiment runs two fresh control trials and two fresh treatment trials in a
fixed order. It does not reuse any earlier control record. The case content
does not change, so both arms use the same case hash.

Both arms use the plain Satyrn Agent policy: `--no-context-files`,
`--no-skills`, and `--remediations none`. The control arm leaves the follow-up
rule off. The treatment arm adds `--completion-followups`. The experiment does
not stack any other Easy lesson. No extension, guard, acceptance gate, or
workflow hook is loaded. Stock Satyrn Agent has no MCP, code mode, or tool
search capability in this stack. Pi is not run in this trial.

The support change is in Satyrn Agent `d6a232c` and Satyrn Evals `dd1c6a3`.
Satyrn Evals accepts `--completion-followups` for Satyrn Agent only and rejects
it for Pi. It forwards the flag and records the caps in `agent-config.json`.
Satyrn Agent runs the fixed rule in the same session and records the caps in
`configuration_effective`. The harness maps them into
`configuration.runtime.completion_followups` and maps the completion events
into trace metrics. The option is explicit and default-off. Existing arms keep
their command and effective configuration identity. The experiment branch
`experiment/lpe12-completion-followups` points at Satyrn Evals commit
`dd1c6a3` and has no case commit.

## Evidence

AgentClinic decisions skip questions once, send `Continue.` up to three times
after an empty reply, and send one `Continue.` after a refused finish. The
rule comes from the workshop README. That source evidence is in the
[Easy persuasion and configuration harvest](../../research/2026-12-27-easy-persuasion-configuration-harvest.md).

Localpowers exploratory screen at two fresh trials per arm:

- Preregistration:
  [LPE12 completion follow-up prompts preregistration](../../research/2026-12-28-lpe12-completion-followups-preregistration.md)
- Results:
  [LPE12 completion follow-up prompts results](../../research/2026-12-28-lpe12-completion-followups-results.md)
- Fresh raw evidence root:
  `localpowers-evidence/lpe12-completion-followups-n2-2026-12-28` from
  `~/projects/satyrn`, outside Git
- Fresh manifest SHA-256:
  `713bc10ac98f34bb933ca8aaadc75de9b25eb70e37aa1058257680b8a3d28221`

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
`4d4af712338fdd521463f01609d0b14fcbd8f05ca10a3b3410b49daf85d6c706`.

## Change

Add a fixed capped follow-up rule to the runner: one skip of questions, up to
three `Continue.` prompts after an empty reply, and one after a refused finish.
Keep the cap in the configuration identity.

```text
Empty reply: Continue. (at most 3)
Refused finish: Continue. (at most 1)
Question: skip once
```

An empty reply is an empty or whitespace reply, a printed `{"name"` tool call,
or a printed `<tool_call>` block. A question is a reply that ends with `?`.
The skip-questions prompt is:

```text
Skip the questions; the task requirements have the decisions. Continue and complete the task.
```

The treatment `agent-config.json`, `configuration_effective` event, and
`configuration.runtime.completion_followups` record the caps and both prompt
texts. Each treatment trial records a `completion_check` for each reply and a
`completion_followup` for each sent prompt. The harness counts them in
`metrics.followups`, `metrics.empty_turns`, `metrics.refused_finishes`, and
`metrics.question_turns`. The control arm records no completion follow-up
field and emits no completion events.

## Validation

The counted sample has four fresh trials, two per arm, in a preregistered
order. Three trials are mechanically valid. One treatment trial is
mechanically invalid with a cleanup fault and stayed in the sample. All four
trial instructions match the base case instruction. Both arms record 11
capability registrations and keep `LLMCompaction`. No guard block, guard
replacement, timeout replacement, truncation, or parse failure occurred.

| Arm | Trials | Valid | Passed | Valid checks | All-trial checks | Turns median | Tokens median | Wall median | Tool errors | Compactions | Out-of-layout files | Follow-ups |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| LPE12 control | 2 | 2 | 0 | 12/26 (46.2%) | 12/26 (46.2%) | 49.0 | 24,354.0 | 213.5s | 2 | 3 | 2 | 0 |
| LPE12 follow-ups | 2 | 1 | 0 | 9/13 (69.2%) | 22/26 (84.6%) | 47.5 | 18,567.0 | 179.9s | 4 | 2 | 0 | 0 |

Both arms passed 0 of 2 trials. The control trial 1 failed 9 of 13 checks after
the model created a `models/` package instead of the module-level `models.py`
layout. The control trial 2 failed 5 of 13 checks on timestamp, card, seeded
list, and template wiring. The treatment trial 2 failed 4 of 13 checks on
positional construction, timestamp, card, and one-card-per-complaint checks.
The treatment trial 3 passed all 13 checks but is mechanically invalid because
the cleanup stage monitor failed after the agent exited 125. It stayed in the
sample.

The follow-up rule sent zero prompts in both treatment trials. Each treatment
trial records one `completion_check` with reason `complete`. Empty turns,
refused finishes, question turns, and follow-up prompts are all zero. The
plain arm has no finish check, so the refused-finish branch cannot fire. No
cap was exceeded. The rule did not change these runs, so the check, turn,
token, and wall differences cannot be credited to it.

The four sanitized entries are in `scorecards/entries/` and on the
[scorecard](../../scorecard.md) page. The two control entries use the arm label
`LPE12 control`. The two treatment entries use the arm label
`LPE12 follow-ups`.

## Interpretation

This Easy harness lesson does not load an extension. The pass-rate signal is
null. Both arms passed 0 of 2 trials. The treatment arm has one valid trial at
9/13 and one invalid trial with 13/13 checks passed. The control arm passed
12/26 checks. The follow-up rule did not fire in either treatment trial, so
the screen shows no effect from the rule.

The configuration change worked as specified and stayed default-off. The
refused-finish branch is covered by model-free tests. The plain arm has no
finish check that can emit that refusal. One treatment trial is invalid from a
cleanup stage process monitor fault and stays in the sample.

The sample is two trials per arm on one case and one model profile. The model
still failed the recurring positional constructor, timezone timestamp, card
display, and one-card-per-complaint checks, and one control trial drifted to a
`models/` package. A later combined Easy collection must watch these recurring
model contract and template wiring failures, out-of-layout files, the cleanup
monitor fault on this macOS host, and whether the follow-up triggers fire at
all before crediting the completion follow-up rule. A repeated fixed sample or
a case that produces empty replies or questions is necessary before any rate
claim.

### Run it yourself

Use the Satyrn Evals integration commit `dd1c6a3` and Satyrn Agent `d6a232c`.
Start each trial from a fresh workspace with the profile files in the raw
evidence root. Run both arms in the same experiment.

```bash
uv run --frozen satyrn-evals run \
  --case agentclinic-workshop-01-complaints-board \
  --provider nono --agent satyrn-agent --arm "LPE12 control" \
  --host-profile <host-profile.json> --model-profile <model-profile.json> \
  --run-root <run-root> --runs 1

uv run --frozen satyrn-evals run \
  --case agentclinic-workshop-01-complaints-board \
  --provider nono --agent satyrn-agent --arm "LPE12 follow-ups" \
  --completion-followups \
  --host-profile <host-profile.json> --model-profile <model-profile.json> \
  --run-root <run-root> --runs 1
```
