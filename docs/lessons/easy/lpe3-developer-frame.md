# Developer frame

Prepend a meticulous, spec-driven Python developer role to the system prompt.

- **Lesson:** LPE3
- **Status:** measured exploratory screen. Corrected system-prefix run. No
  winner.
- **Mechanism:** persuasion
- **Easy rule:** no extensions, guards, or workflow hooks
- **Case:** `agentclinic-workshop-01-complaints-board` (`b3d9f11260ef`) and
  `agentclinic-workshop-01-complaints-board-lpe3-developer-frame-system-prefix`
  (`d4395d836ac0`)
- **Model profile:** `satyrn-local/ternary-bonsai-2-9b`, profile SHA-256
  `dbd52e6e4bdad767caa4ed56f5ace629c3f12b6488c13b6ee352fc1ea93957c5`

## Problem

A model that finds the right layout still ships careless, unchecked mistakes
and declares done early.

## Eval case

The shared control arm uses the repaired AgentClinic Phase 2 case
`agentclinic-workshop-01-complaints-board` with case hash
`b3d9f11260efe1b354a1a327a6a46ba4d38b3eacc02b96e77bdb93c12cd76372`. The two
control records are reused LPE5 control records from the retained LPE5 root.
No fresh control trials ran.

The developer frame arm uses a corrected revision on the Satyrn Evals branch
`experiment/lpe3-developer-frame-system-prefix` at commit
`597da395533ad89f6209d5350346cb0034960f75`. The branch starts at the
integration commit `613c3ab93429ce1d846148851e2f9fc155328a93`. The case hash is
`d4395d836ac06384f347b441fb4b9f4c6019d0a8a60bc3a502ff6eb8d426209d`. The
revision copies the base case files. The `case.yaml` id changes to match the
manifest entry. `instruction.md` stays byte-identical to the base case. Every
other workspace file and every grader file stays byte-identical to the base
case. The revision adds the hidden file
`workspace/.lpe3/developer-frame.txt` and declares it as
`inputs.system_prefix`. The file holds only the role sentence.

Both arms use the same model, Satyrn Agent `0.1.0`, provider `nono` `0.16.0`,
and agent policy. The policy supplies `--no-context-files` and `--no-skills`
and uses `--remediations none`. Both arms include the same base project notes
and the same `workspace/pyproject.toml`. The experiment does not stack LPE1,
LPE2, LPE5, or any other lesson. No extension, guard, acceptance gate, or
workflow hook is loaded. The two cases stay local-only in the manifest. The
corrected Satyrn Evals harness is `613c3ab`, the Satyrn Agent commit is
`4abd1a7`, and ds4-py is `45170e2`. The host profile SHA-256 is
`656b661bdcc38ecd35f992c421f525441600128b733ea1da933ebca4bde0345a`.

The role sentence reaches the system prompt through the case
`inputs.system_prefix` input. Satyrn Evals passes it to Satyrn Agent with
`--system-prefix`. Satyrn Agent prepends the sentence and a blank line to its
system instructions. The task prompt stays the same in both arms. This
corrected run replaces the first LPE3 screen, which is superseded and invalid.

## Evidence

Mellum Worker E2 prepended one role sentence to the system prompt. It moved Easy
from 2/3 to 3/3 at n=3, then n=6 read 4/6. That source evidence is in the
[Easy persuasion and configuration harvest](../../research/2026-12-27-easy-persuasion-configuration-harvest.md).

Localpowers corrected exploratory screen at two trials per arm with a shared
control baseline:

- Preregistration:
  [LPE3 developer frame system-prefix preregistration](../../research/2026-12-28-lpe3-developer-frame-system-prefix-preregistration.md)
- Results:
  [LPE3 developer frame system-prefix results](../../research/2026-12-28-lpe3-developer-frame-system-prefix-results.md)
- Fresh raw evidence root:
  `localpowers-evidence/lpe3-developer-frame-system-prefix-n2-shared-control-2026-12-28`
  from `~/projects/satyrn`, outside Git
- Fresh manifest SHA-256:
  `3d8d0fbc2904c261ea98da94ebdb791002b054be36d7a7d9276d2da903aaa594`
- Shared baseline root:
  `localpowers-evidence/lpe5-quiet-pytest-n2-2026-12-27`
- Shared baseline manifest SHA-256:
  `809e590ccd7103e9e282550807067cf7c63c3de208e067973edee9a7e3355f99`

The first LPE3 screen is superseded and invalid. Both treatment trials were
mechanically invalid because of harness problems: trial 1 hit the 1,200-second
timeout, and trial 2 hit the 200-request limit and a cleanup monitor race. It
had no valid treatment trials. Its records and raw root stay as historical
evidence:

- [First LPE3 preregistration](../../research/2026-12-28-lpe3-developer-frame-preregistration.md)
- [First LPE3 results](../../research/2026-12-28-lpe3-developer-frame-results.md)

The baseline is reused. No fresh control trials ran. The shared control
records use arm label `LPE5 control`, command SHA-256
`7b61b651efd7f1e6255429c731aa88c63f3cc89d8303c0a5589d7748b95d0c88`,
input SHA-256
`a435333852720e1d3de3f2b07ac491fdf14e23b9c0e6fa0204e375a8723543dc`, and
effective configuration SHA-256
`59b4f1a0d00a7ba4003a0edf1e902b4e641276844734ca0cd98c1a413d2e1f4e`. The
shared records come from before the two harness fix commits. The recorded
configuration identity for a fresh control would differ only by the arm label.
The older revision is a limit.

## Change

Declare the role sentence as the case `inputs.system_prefix` file at
`workspace/.lpe3/developer-frame.txt`. The file reads:

```text
You are an experienced, meticulous python developer working in a spec driven paradigm.
```

The case `case.yaml` adds this input:

```yaml
  system_prefix: .lpe3/developer-frame.txt
```

Satyrn Evals loads the text and passes it to Satyrn Agent with
`--system-prefix`. Satyrn Agent prepends the sentence and a blank line to its
system instructions. The sentence names no suite, file, or route. Both
treatment trials record the sentence SHA-256
`2037ad8427b0fc6b763c85b147cc6ac42246be504b5915dc5ae53571754a1254` in
`agent-config.json`. Their `instruction.md` artifact has no role sentence.

## Validation

The counted sample has four records, two per arm. Both shared control trials
were mechanically valid with complete cleanup. Developer frame trial 1 was
mechanically valid. Developer frame trial 2 was mechanically invalid because
the agent reached the 200-request limit and exited 1. Both treatment trials
had complete cleanup with no error block. No trial passed. No guard block,
guard replacement, or timeout replacement fired. Both arms recorded 11
capability registrations per trial.

| Arm | Trials | Valid | Invalid | Passed | Valid checks | All-trial checks | Out-of-layout files | Turns median | Tokens median | Wall median | Tool errors | Compactions |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| LPE5 control | 2 | 2 | 0 | 0 | 18/26 (69.2%) | 18/26 (69.2%) | 2 | 71.0 | 39,008.5 | 340.5s | 5 | 5 |
| LPE3 developer frame | 2 | 1 | 1 | 0 | 7/13 (53.8%) | 7/26 (26.9%) | 1 | 132.0 | 55,224.5 | 741.9s | 4 | 7 |

The developer frame arm has one valid trial with 7 of 13 checks passed. The
shared control arm has two valid trials and 0 of 2 passes. The developer frame
arm passed 7 of 26 checks in the all-trial count. The medians include the
invalid treatment trial and are descriptive only.

Developer frame trial 1 passed the 4 Phase 1 home checks, the complaints board
200 check, the heading check, and the shared-layout check. It failed the two
card checks, the positional constructor, the timezone-aware timestamp, the
seeded-list count, and the scope-creep seed. It created `__init__.py`,
`models.py`, and `templates/complaints.html`, and it modified `app.py`. The
file `__init__.py` is outside the approved layout.

Developer frame trial 2 hit the 200-request limit with exit code 1 and status
`agent_failed`. Its agent stderr records
`The next request would exceed the request_limit of 200`. The sandbox cleanup
block reports complete with no error. The trial failed all 13 checks. It
created `models.py` and `templates/complaints.html`, and it modified `app.py`.
It produced no out-of-layout file.

The shared control arm produced 2 out-of-layout files in run `668080`. The
developer frame arm produced 1 out-of-layout file in run `5686a8`. The first
screen's cleanup monitor race did not recur. Trial 2's request-limit exit is
an agent budget outcome, not a cleanup fault. No harness change occurred in
this experiment.

The arm labels are `LPE5 control` for the shared baseline and
`LPE3 developer frame` for the fresh treatment trials. The treatment command
hash is
`a874fefef3a7b00730095a15e5d7d306081d204fe4c3125d740774c33ffbdbc5` and the
treatment input hash is
`405b13b5c532c1f5bf3fd272a8304a8d35cf5225fa70b7185327a9d4a2bc534c` for both
treatment records. The developer frame effective configuration hash is
`ace957d2d86b34b087faee02a3ff62f0f47d8a0174520b1588b6d81756dfeafa`.

The four counted entries are in `scorecards/entries/` and on the
[scorecard](../../scorecard.md) page. The two shared control entries keep the
arm label `LPE5 control`. The two fresh entries use the arm label
`LPE3 developer frame`. The two first-screen entries stay in the scorecard as
superseded invalid history.

## Interpretation

This Easy persuasion lesson does not load an extension. The role sentence now
reaches the system prompt prefix. The developer frame arm has one valid trial
with 7 of 13 checks and one invalid trial at the request limit. The shared
control arm has two valid trials and no passes. The screen does not support a
claim that the developer frame improves or reduces pass rate, checks, turns,
tokens, or wall time. It does not declare a winner.

The sample is two trials per arm on one case, one model profile, and a
configuration with automatic context discovery disabled. The baseline is
reused from the LPE5 fixed sample, and no fresh control trials ran. The shared
control records are from an earlier time window and from before the harness fix
commits. A fresh control would have the same recorded configuration and differ
only by the arm label in the effective configuration hash, but the reuse is a
limit. The invalid treatment trial stays in the sample. A repeated fixed
sample is necessary before any rate claim.

### Run it yourself

Use the Satyrn Evals branch `experiment/lpe3-developer-frame-system-prefix` at
`597da39` for the corrected developer frame case revision. Start each trial
from a fresh workspace with the profile files in the raw evidence root. The
shared control records stay in the retained LPE5 root. If you run a fresh
control, use the base case in the same branch.

```bash
uv run --frozen satyrn-evals run \
  --case agentclinic-workshop-01-complaints-board-lpe3-developer-frame-system-prefix \
  --provider nono --agent satyrn-agent --arm "LPE3 developer frame" \
  --host-profile <host-profile.json> --model-profile <model-profile.json> \
  --run-root <run-root> --runs 1

uv run --frozen satyrn-evals run \
  --case agentclinic-workshop-01-complaints-board \
  --provider nono --agent satyrn-agent --arm "LPE5 control" \
  --host-profile <host-profile.json> --model-profile <model-profile.json> \
  --run-root <run-root> --runs 1
```
