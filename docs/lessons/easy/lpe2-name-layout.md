# Name the layout

Point the model to the layout in the project spec so it creates files at the named paths.

- **Lesson:** LPE2
- **Status:** measured exploratory screen. No winner.
- **Mechanism:** persuasion
- **Easy rule:** no extensions, guards, or workflow hooks
- **Case:** `agentclinic-workshop-01-complaints-board` (`b3d9f11260ef`) and
  `agentclinic-workshop-01-complaints-board-lpe2-layout` (`c5fc15dc333a`)
- **Model profile:** `satyrn-local/ternary-bonsai-2-9b`, profile SHA-256
  `dbd52e6e4bdad767caa4ed56f5ace629c3f12b6488c13b6ee352fc1ea93957c5`

## Problem

A small model invents its own file layout and puts working code where the grader does not look.

## Eval case

The shared control arm uses the repaired AgentClinic Phase 2 case
`agentclinic-workshop-01-complaints-board` with case hash
`b3d9f11260efe1b354a1a327a6a46ba4d38b3eacc02b96e77bdb93c12cd76372`. The two
control records are reused LPE5 control records from the retained LPE5 root.
No fresh control trials ran.

The layout arm uses a new revision on the Satyrn Evals branch
`experiment/lpe2-name-layout` at commit
`cfb1a003b8335342ba209f87c67107de2481b276`. The branch starts at the
integration commit `404b0bdde074337878b0f77ff10014a61623bc41`. The layout case
hash is
`c5fc15dc333a6bbbfffadaa088ab5813a8037269f87a22814cb1889c059b8860`. The
revision copies the base case files. The `case.yaml` id changes to match the
manifest entry. The agent-visible difference is only the appended line in
`instruction.md`.

Both arms use the same model, Satyrn Agent `0.1.0`, provider `nono` `0.16.0`,
and agent policy. The policy supplies `--no-context-files` and `--no-skills`
and uses `--remediations none`. Both arms include the same base project notes
and the same `workspace/pyproject.toml`. The experiment does not stack LPE1,
LPE5, or any other lesson. No extension, guard, acceptance gate, or workflow
hook is loaded. The two cases stay local-only in the manifest. The Satyrn Evals
harness is `c6cd700`, and this experiment changes no harness source.

## Evidence

Mellum Worker E1 appended one line and moved Easy from 0/3 to 2/3. It also beat
the six-guard worker on turns. That source evidence is in the
[Easy persuasion and configuration harvest](../../research/2026-12-27-easy-persuasion-configuration-harvest.md).

Localpowers exploratory screen at two trials per arm with a shared control
baseline:

- Preregistration:
  [LPE2 name layout preregistration](../../research/2026-12-28-lpe2-name-layout-preregistration.md)
- Results:
  [LPE2 name layout results](../../research/2026-12-28-lpe2-name-layout-results.md)
- Fresh raw evidence root:
  `localpowers-evidence/lpe2-name-layout-n2-shared-control-2026-12-28` from
  `~/projects/satyrn`, outside Git
- Fresh manifest SHA-256:
  `941107c3c93b4d07174e933fd0c891559e89580e64391020448bb5d508f0f46a`
- Shared baseline root:
  `localpowers-evidence/lpe5-quiet-pytest-n2-2026-12-27`
- Shared baseline manifest SHA-256:
  `809e590ccd7103e9e282550807067cf7c63c3de208e067973edee9a7e3355f99`

The baseline is reused. No fresh control trials ran. The command digest and
input digest match across all four records. The effective configuration hash
input differs only in the arm label. A fresh LPE2 control would differ from the
shared control only by the arm label in the effective configuration hash.

Two partial LPE2 attempts stopped before the public trial record existed. The
partial runs `pydantic-evals-20261228T081056Z-8d4aa5` and
`pydantic-evals-20261228T081203Z-449ab5` have no `runs/<run>/result.json` file.
The partial attempts and their roots are discarded. They do not count in the
sample or the denominator.

## Change

Append one agnostic line to the task in `instruction.md`. The line reads:

```text
Read the project's own spec or notes for where each file and route belongs, and create files at exactly those paths — do not invent your own layout.
```

The line does not name a path or route. It points the model to the project spec
or notes.

## Validation

The counted sample has four trials, two per arm. All four trials were
mechanically valid with complete cleanup. No record has an error block. No
guard block, guard replacement, or timeout replacement fired. Both arms
recorded 11 capability registrations per trial.

| Arm | Trials | Valid | Passed | Valid checks | All-trial checks | Out-of-layout files | Turns median | Tokens median | Wall median | Tool errors | Compactions |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| LPE5 control | 2 | 2 | 0 | 18/26 (69.2%) | 18/26 (69.2%) | 2 | 71.0 | 39,008.5 | 340.5s | 5 | 5 |
| LPE2 layout | 2 | 2 | 0 | 21/26 (80.8%) | 21/26 (80.8%) | 0 | 63.5 | 24,690.0 | 444.7s | 8 | 3 |

Both arms passed 0 of 2 trials. The layout arm passed 3 more checks in the
aggregate. One shared control trial created `models/__init__.py` and
`models/complaints.py` outside the approved layout. Both layout trials created
`models.py` and `templates/complaints.html`, and modified `app.py`. Neither
layout trial produced an out-of-layout file.

The layout arm used fewer turns, tool calls, tokens, and compactions in the
medians. The layout arm had more tool errors and a higher median wall time. Run
`821f22` failed only the timezone-aware timestamp check. Run `3cbf2e` failed
the two card checks, the seeded-list count, and the scope-creep seed.

The arm labels are `LPE5 control` for the shared baseline and `LPE2 layout` for
the fresh treatment trials. The command hash is
`7b61b651efd7f1e6255429c731aa88c63f3cc89d8303c0a5589d7748b95d0c88` for both
arms. The input hash is
`a435333852720e1d3de3f2b07ac491fdf14e23b9c0e6fa0204e375a8723543dc` for both
arms. The shared control effective configuration hash is
`59b4f1a0d00a7ba4003a0edf1e902b4e641276844734ca0cd98c1a413d2e1f4e`. The
layout effective configuration hash is
`cf63ce51c5b0cb2146a28b10f377a17da1440b7b06c5f4c873a076fbc6eededc`.

The four counted entries are in `scorecards/entries/` and on the
[scorecard](../../scorecard.md) page. The two shared control entries keep the
arm label `LPE5 control`. The two fresh entries use the arm label
`LPE2 layout`.

## Interpretation

This Easy persuasion lesson does not load an extension. The layout arm
produced no out-of-layout files in two trials, and the shared control arm
produced two out-of-layout files in one of two trials. The layout arm passed
more checks in the aggregate and used fewer turns, tool calls, tokens, and
compactions in the medians. Both arms passed 0 of 2 trials. The layout arm had
more tool errors and a higher median wall time. The screen does not support a
claim that the layout line improves pass rate. It does not declare a winner.

The sample is two trials per arm on one case, one model profile, and a
configuration with automatic context discovery disabled. It is an exploratory
screen, not a rate. The baseline is reused from the LPE5 fixed sample and is
from an earlier time window. A fresh control would differ from the shared
control only by the arm label in the effective configuration hash, but the
reuse is a limit. A repeated fixed sample is necessary before any rate claim.

### Run it yourself

Use the Satyrn Evals branch `experiment/lpe2-name-layout` at `cfb1a003` for the
layout case revision. Start each trial from a fresh workspace with the profile
files in the raw evidence root. The shared control records stay in the retained
LPE5 root. If you run a fresh control, use the base case in the same branch.

```bash
uv run --frozen satyrn-evals run \
  --case agentclinic-workshop-01-complaints-board-lpe2-layout \
  --provider nono --agent satyrn-agent --arm "LPE2 layout" \
  --host-profile <host-profile.json> --model-profile <model-profile.json> \
  --run-root <run-root> --runs 1

uv run --frozen satyrn-evals run \
  --case agentclinic-workshop-01-complaints-board \
  --provider nono --agent satyrn-agent --arm "LPE5 control" \
  --host-profile <host-profile.json> --model-profile <model-profile.json> \
  --run-root <run-root> --runs 1
```
