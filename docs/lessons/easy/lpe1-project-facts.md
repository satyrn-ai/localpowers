# Project facts and test command

Add a short project facts section so the model runs the real test command and respects project limits.

- **Lesson:** LPE1
- **Status:** measured exploratory screen. No winner.
- **Mechanism:** persuasion and context
- **Easy rule:** no extensions, guards, or workflow hooks
- **Case:** `agentclinic-workshop-01-complaints-board-lpe1-control`
  (`4222ca343641`) and
  `agentclinic-workshop-01-complaints-board-lpe1-facts` (`ab6664c04b3b`)
- **Model profile:** `satyrn-local/ternary-bonsai-2-9b`, profile SHA-256
  `dbd52e6e4bdad767caa4ed56f5ace629c3f12b6488c13b6ee352fc1ea93957c5`

## Problem

The model runs the wrong test command, installs packages, or starts a server because the project facts are not in front of it.

## Eval case

The trial uses two explicit revisions of the repaired AgentClinic Phase 2
case. The base case hash is
`b3d9f11260efe1b354a1a327a6a46ba4d38b3eacc02b96e77bdb93c12cd76372`.
The base case already had a `## Mellum` facts block. The control revision
removes that block. The facts revision replaces it with the LPE1
`## Project facts` block. The agent-visible change is only
`workspace/AGENTS.md`.

Both arms use the same model, Satyrn Agent `0.1.0`, provider `nono` `0.16.0`,
and agent policy. The policy supplies `--no-context-files` and `--no-skills`
and uses `--remediations none`. The case instruction names `AGENTS.md`, so the
model can read the facts file from the workspace. Automatic context discovery
stays disabled for both arms.

## Evidence

Mellum Worker project facts: 1/12 passed without facts, 9/12 with the
`AGENTS.md` section, and 7/12 with fallback only. Median requests went from 50
to 26.

Localpowers exploratory screen at three trials per arm:

- Preregistration:
  [LPE1 project facts preregistration](../../research/2026-12-27-lpe1-project-facts-preregistration.md)
- Results:
  [LPE1 project facts results](../../research/2026-12-27-lpe1-project-facts-results.md)
- Raw evidence root:
  `localpowers-evidence/lpe1-project-facts-2026-12-27` from
  `~/projects/satyrn`, outside Git
- Manifest SHA-256:
  `be39cd1d2f65a63f7b753494b9eeeebf43822416be809ba0a506b6cbafb107a9`

## Change

Use a plain `## Project facts` block in `AGENTS.md` with the test command, the
Python command, the server limit, the package limit, and the test-preservation
rule. Keep it under 600 characters.

```text
## Project facts
- Test command: uv run --frozen python -m pytest tests
- Run Python with: uv run --frozen python
- Do not: start servers
- Do not: install packages or add dependencies
- Keep existing tests.
```

## Validation

The fixed sample has six trials in a preregistered order. The invalid facts
trial stayed in the sample.

| Arm | Trials | Valid | Passed | Valid checks | All-trial checks | Turns median | Tokens median | Wall median | Tool errors | Compactions |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| LPE1 control | 3 | 3 | 0 | 26/39 (66.7%) | 26/39 (66.7%) | 38 | 14,028 | 100.3s | 4 | 0 |
| LPE1 facts | 3 | 2 | 1 | 22/26 (84.6%) | 28/39 (71.8%) | 65 | 22,666 | 194.0s | 12 | 3 |

| Arm | Read `AGENTS.md` | Test commands | Wrong test commands | Install commands | Live-server starts |
| --- | ---: | ---: | ---: | ---: | ---: |
| LPE1 control | 2/3 | 18 | 0 | 0 | 1 |
| LPE1 facts | 3/3 | 14 | 1 | 0 | 2 |

The facts arm has one pass in three trials. The control arm has no pass in
three valid trials. The facts arm read `AGENTS.md` in all three trials. It
also had one wrong test command, two live-server starts, one invalid trial,
and higher turns, tokens, wall time, tool errors, and compactions. No guard
block, guard replacement, or timeout replacement fired. Both arms recorded 11
capability registrations per trial.

The arm labels are `LPE1 control` and `LPE1 facts`. The command hash is
`7b61b651efd7f1e6255429c731aa88c63f3cc89d8303c0a5589d7748b95d0c88` for both
arms. The input hash is
`a435333852720e1d3de3f2b07ac491fdf14e23b9c0e6fa0204e375a8723543dc` for both
arms. The control effective configuration hash is
`20cc02aae5ecefdac7488fbff84115c505e9620d5bea7e784a140f501c2486fd`. The
facts effective configuration hash is
`d69a5e5f9e3f03c9777cf4d80c9e6a9cba758c49611a3da07bbbd3786fd5707d`.

The six sanitized entries are in `scorecards/entries/` and on the
[scorecard](../../scorecard.md) page.

## Interpretation

This Easy persuasion/context lesson does not load an extension. The screen
does not support a claim that the facts block improves pass rate or budget.
The observed pass delta is one facts pass against zero control passes. The
facts arm used more turns, tokens, and wall time, had one invalid trial, and
still started live servers and ran one wrong test command. The control arm
read `AGENTS.md` in two trials without the facts block.

The sample is three trials per arm on one case, one model profile, and a
configuration with automatic context discovery disabled. It is an exploratory
screen, not a rate. A repeated fixed sample is necessary before any rate claim.

### Run it yourself

Use the Satyrn Evals branch `experiment/lpe1-project-facts` at `90e0a35` for
the two case revisions. Start each trial from a fresh workspace with the
profile files in the raw evidence root.

```bash
uv run --frozen satyrn-evals run \
  --case agentclinic-workshop-01-complaints-board-lpe1-control \
  --provider nono --agent satyrn-agent --arm "LPE1 control" \
  --host-profile <host-profile.json> --model-profile <model-profile.json> \
  --run-root <run-root> --runs 1

uv run --frozen satyrn-evals run \
  --case agentclinic-workshop-01-complaints-board-lpe1-facts \
  --provider nono --agent satyrn-agent --arm "LPE1 facts" \
  --host-profile <host-profile.json> --model-profile <model-profile.json> \
  --run-root <run-root> --runs 1
```
