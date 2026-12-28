# Short prompt from the spec

Use a short task line that points to the spec instead of repeating the roadmap in the prompt.

- **Lesson:** LPE7
- **Status:** measured exploratory screen. No winner.
- **Mechanism:** persuasion
- **Easy rule:** no extensions, guards, or workflow hooks
- **Case:** `agentclinic-workshop-01-complaints-board` (`b3d9f11260ef`) and
  `agentclinic-workshop-01-complaints-board-lpe7-short-prompt` (`a8e51aa1f082`)
- **Model profile:** `satyrn-local/ternary-bonsai-2-9b`, profile SHA-256
  `dbd52e6e4bdad767caa4ed56f5ace629c3f12b6488c13b6ee352fc1ea93957c5`

## Problem

A long prompt repeats the spec and adds context before the model reads the project. The model also sees the same roadmap text twice.

## Eval case

The control arm uses the repaired AgentClinic Phase 2 case
`agentclinic-workshop-01-complaints-board` with case hash
`b3d9f11260efe1b354a1a327a6a46ba4d38b3eacc02b96e77bdb93c12cd76372`. The
experiment runs four fresh control trials. It does not reuse the LPE5 control
records.

The short prompt arm uses a new revision on the Satyrn Evals branch
`experiment/lpe7-short-prompt` at commit
`fba4a3cbead12d8d1a4b43b0258e5397cccce341`. The branch starts at the
integration commit `ee5b05bc182576cae2d715822d0818f3298df585`. The short prompt
case hash is
`a8e51aa1f0829cb653a08e989b729c601e17be6af0f9f4e3f16cf61bcce2a08f`. The
revision copies the base case files. The `case.yaml` id changes to match the
manifest entry. The agent-visible difference is only `instruction.md`.

Both arms use the same model, Satyrn Agent `0.1.0`, provider `nono` `0.16.0`,
and agent policy. The policy supplies `--no-context-files` and `--no-skills`
and uses `--remediations none`. Both arms include the same base project notes,
the same `workspace/pyproject.toml`, and the same `workspace/specs/roadmap.md`.
The experiment does not stack LPE1, LPE2, LPE3, LPE4, LPE5, or any other
lesson. No extension, guard, acceptance gate, or workflow hook is loaded. The
two cases stay local-only in the manifest. The Satyrn Evals harness is
`613c3ab`, and this experiment changes no harness source.

## Evidence

Mellum Worker Easy uses one-line phase prompts. Its worker prompt v5 is 643
characters against a full profile prompt of about 17k characters. The shorter
prompt cut prefill cost in the recipe measurements. That source evidence is in
the [Easy persuasion and configuration harvest](../../research/2026-12-27-easy-persuasion-configuration-harvest.md).

Localpowers exploratory screen at four fresh trials per arm:

- Preregistration:
  [LPE7 short prompt preregistration](../../research/2026-12-28-lpe7-short-prompt-preregistration.md)
- Results:
  [LPE7 short prompt results](../../research/2026-12-28-lpe7-short-prompt-results.md)
- Fresh raw evidence root:
  `localpowers-evidence/lpe7-short-prompt-n4-2026-12-28` from
  `~/projects/satyrn`, outside Git
- Fresh manifest SHA-256:
  `1587b5ded485b2a7042c69b9edeea6a6c33fdd3e816d9e9872ef5b2a71c44a43`

The command digest and input digest match across all eight records. The arm
labels are `LPE7 control` and `LPE7 short prompt`. The effective configuration
hash differs only by the arm label. The control effective configuration hash
is `9aca2138fa5ecd5dd440f4feb93a7dc39680686e2e85b363410f307e3e54a03b`. The
short prompt effective configuration hash is
`f885bc1d01ffd190832b618f600b902df05dcdd07b5b5869387235a04db50aa4`.

## Change

Replace the repeated mission and roadmap in `instruction.md` with one short
task line that points to the workspace spec and the project notes:

```text
Implement Phase 2 of the AgentClinic app as specified in specs/roadmap.md. Follow the project notes in AGENTS.md.
```

The control `instruction.md` is 2,640 bytes. The short `instruction.md` is 114
bytes, which is 2,526 fewer bytes or 95.7% fewer bytes. Every workspace file
and every grader file stays byte-identical to the base case. Both instructions
name `specs/roadmap.md` and `AGENTS.md`.

## Validation

The counted sample has eight fresh trials, four per arm, in a preregistered
order. Three trials were mechanically invalid with `agent_failed` and stayed in
the sample. All eight trials completed with complete cleanup, no error block,
and no out-of-layout file. No guard block, guard replacement, or timeout
replacement fired. Both arms recorded 11 capability registrations per trial.

| Arm | Prompt bytes | Trials | Valid | Passed | Valid checks | All-trial checks | Turns median | Tokens median | Wall median | Tool errors | Compactions |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| LPE7 control | 2,640 | 4 | 2 | 0 | 14/26 (53.8%) | 26/52 (50.0%) | 129.5 | 38,593.0 | 489.2s | 10 | 12 |
| LPE7 short prompt | 114 | 4 | 3 | 0 | 28/39 (71.8%) | 36/52 (69.2%) | 33.0 | 12,054.0 | 93.3s | 2 | 3 |

The current Satyrn Evals record has no separate model request field. The
results record reports the assistant `message_end` event count as the request
measure. It equals turns in all eight trials.

Both arms passed 0 of 4 trials. The short prompt arm passed 10 more checks in
the aggregate and had one more valid trial. It used fewer turns, tool calls,
tokens, compactions, tool errors, and wall time in the medians. Every trial in
both arms failed both card checks. Most failures came from template context
wiring or card rendering. The invalid trials reached the 200-turn request
limit.

The eight sanitized entries are in `scorecards/entries/` and on the
[scorecard](../../scorecard.md) page. The four control entries use the arm
label `LPE7 control`. The four short prompt entries use the arm label
`LPE7 short prompt`.

## Interpretation

This Easy persuasion lesson does not load an extension. The signal is a weak
positive lead for prompt cost and check coverage, and it is neutral on pass
rate. The short prompt cut instruction bytes by 95.7% and showed lower turns,
tool calls, tokens, compactions, and wall time in the medians. It passed more
checks and had one fewer invalid trial. The result does not show a pass-rate
improvement because both arms passed 0 of 4 trials.

The failure pattern limits the lesson. All eight trials failed both card
checks, and most failures came from template context wiring or card rendering,
not from prompt length. A shorter prompt can reduce time and context cost, but
it does not make the model complete the template context and model contract.
The invalid trials also show that both arms can spend the full 200-turn budget.

The sample is four trials per arm on one case and one model profile. The
invalid trials stay in the sample, and the short prompt arm has one fewer
invalid trial than the control arm. The screen is not a rate estimate. A
repeated fixed sample is necessary before any rate claim. A later combined Easy
collection must watch whether the short prompt keeps its cost gain when it
combines with other lessons, whether the model reads the workspace spec after
the prompt stops repeating it, whether the invalid rate stays lower, and
whether any combination fixes the template context and model contract failures
that every trial in this screen had.

### Run it yourself

Use the Satyrn Evals branch `experiment/lpe7-short-prompt` at `fba4a3c` for the
short prompt case revision. Start each trial from a fresh workspace with the
profile files in the raw evidence root. Run both arms in the same experiment.
Do not reuse the older shared control baseline.

```bash
uv run --frozen satyrn-evals run \
  --case agentclinic-workshop-01-complaints-board \
  --provider nono --agent satyrn-agent --arm "LPE7 control" \
  --host-profile <host-profile.json> --model-profile <model-profile.json> \
  --run-root <run-root> --runs 1

uv run --frozen satyrn-evals run \
  --case agentclinic-workshop-01-complaints-board-lpe7-short-prompt \
  --provider nono --agent satyrn-agent --arm "LPE7 short prompt" \
  --host-profile <host-profile.json> --model-profile <model-profile.json> \
  --run-root <run-root> --runs 1
```
