# Verify the whole spec

Require the model to account for every spec requirement and run the project tests before finishing.

- **Lesson:** LPE4
- **Status:** measured exploratory screen. No winner.
- **Mechanism:** persuasion
- **Easy rule:** no extensions, guards, or workflow hooks
- **Case:** `agentclinic-workshop-01-complaints-board` (`b3d9f11260ef`) and
  `agentclinic-workshop-01-complaints-board-lpe4-verify-spec` (`a3f3ea52487a`)
- **Model profile:** `satyrn-local/ternary-bonsai-2-9b`, profile SHA-256
  `dbd52e6e4bdad767caa4ed56f5ace629c3f12b6488c13b6ee352fc1ea93957c5`

## Problem

The model finishes while a requirement is unimplemented or untested because it
checks only the one thing it thought to test.

## Eval case

The shared control arm uses the repaired AgentClinic Phase 2 case
`agentclinic-workshop-01-complaints-board` with case hash
`b3d9f11260efe1b354a1a327a6a46ba4d38b3eacc02b96e77bdb93c12cd76372`. The two
control records are reused LPE5 control records from the retained LPE5 root.
No fresh control trials ran.

The verification arm uses a new revision on the Satyrn Evals branch
`experiment/lpe4-verify-spec` at commit
`ee5b05bc182576cae2d715822d0818f3298df585`. The branch starts at the
integration commit `597da395533ad89f6209d5350346cb0034960f75`. The
verification case hash is
`a3f3ea52487a43b9bf826a698e9305e9b84bc1a1b3890aee86d70f31b9b2d337`. The
revision copies the base case files. The `case.yaml` id changes to match the
manifest entry. The agent-visible difference is only the appended text in
`instruction.md`.

Both arms use the same model, Satyrn Agent `0.1.0`, provider `nono` `0.16.0`,
and agent policy. The policy supplies `--no-context-files` and `--no-skills`
and uses `--remediations none`. Both arms include the same base project notes
and the same `workspace/pyproject.toml`. The experiment does not stack LPE1,
LPE2, LPE3, LPE5, or any other lesson. No extension, guard, acceptance gate, or
workflow hook is loaded. The two cases stay local-only in the manifest. The
Satyrn Evals harness is `613c3ab`, and this experiment changes no harness
source.

## Evidence

Mellum Worker E3 appended one line and moved 5/6 to 6/6. Mellum worker prompt
v5 added a test-command completion rule and moved rung 5 from 0/3 to 3/3. That
source evidence is in the
[Easy persuasion and configuration harvest](../../research/2026-12-27-easy-persuasion-configuration-harvest.md).

Localpowers exploratory screen at two trials per arm with a shared control
baseline:

- Preregistration:
  [LPE4 verify the spec preregistration](../../research/2026-12-28-lpe4-verify-spec-preregistration.md)
- Results:
  [LPE4 verify the spec results](../../research/2026-12-28-lpe4-verify-spec-results.md)
- Fresh raw evidence root:
  `localpowers-evidence/lpe4-verify-spec-n2-shared-control-2026-12-28` from
  `~/projects/satyrn`, outside Git
- Fresh manifest SHA-256:
  `ec7ca27e9430d38756bef0760b7e2eae72f0328dc6140d099c7d2b58e9b42761`
- Shared baseline root:
  `localpowers-evidence/lpe5-quiet-pytest-n2-2026-12-27`
- Shared baseline manifest SHA-256:
  `809e590ccd7103e9e282550807067cf7c63c3de208e067973edee9a7e3355f99`

The baseline is reused. No fresh control trials ran. The command digest and
input digest match across all four records. The effective configuration hash
differs only in the arm label. A fresh LPE4 control would differ from the
shared control only by the arm label in the effective configuration hash.

## Change

Append the verification guidance and the test-command completion rule to the
task in `instruction.md`. The text reads:

```text
Before you finish, check that every requirement the spec lists is present in your code, and run the project's own tests to confirm — do not finish while a requirement is unimplemented or a test you can run is failing. Reading the files is not verification; run them.

The task is complete only when the test command exits 0. On failure, read the output, change the code, and run the command again.
```

The text names no path, route, or value. It tells the model to check every spec
requirement and run the tests before it finishes. It also tells the model to
repair a failing test command and run it again.

## Validation

The counted sample has four records, two per arm. All four records were
mechanically valid with complete cleanup. No record has an error block. No
guard block, guard replacement, or timeout replacement fired. Both arms
recorded 11 capability registrations per trial.

| Arm | Trials | Valid | Passed | Valid checks | All-trial checks | Out-of-layout files | Test commands | Turns median | Tokens median | Wall median | Tool errors | Compactions |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| LPE5 control | 2 | 2 | 0 | 18/26 (69.2%) | 18/26 (69.2%) | 2 | 24 | 71.0 | 39,008.5 | 340.5s | 5 | 5 |
| LPE4 verify spec | 2 | 2 | 1 | 20/26 (76.9%) | 20/26 (76.9%) | 0 | 17 | 42.5 | 20,330.0 | 174.0s | 1 | 2 |

A test command is a shell tool call whose command text invokes `pytest`. The
run count includes commands that failed before tests ran and pipeline
commands.

The verification arm passed one of two trials. Verification trial 1 passed all
13 checks. Its test command ran 7 times, and it made 4 direct `TestClient`
calls to the complaints board. Verification trial 2 failed six checks: the two
card checks, the positional constructor, the timezone-aware timestamp, the
seeded-list count, and the scope-creep seed. It ran the test command 10 times
and then claimed that all acceptance criteria were met. Its `models.py` defines
a broken `__getattr__` and a `timestamp` property that returns a string from a
`timezone` object.

The shared control arm passed 0 of 2 trials. The verification arm passed 2 more
checks in the aggregate. The verification arm used fewer test commands, turns,
tool calls, tokens, compactions, and tool errors. It produced no out-of-layout
files. Run `668080` in the shared control arm created `models/__init__.py` and
`models/complaints.py` outside the approved layout.

The arm labels are `LPE5 control` for the shared baseline and
`LPE4 verify spec` for the fresh treatment trials. The command hash is
`7b61b651efd7f1e6255429c731aa88c63f3cc89d8303c0a5589d7748b95d0c88` for both
arms. The input hash is
`a435333852720e1d3de3f2b07ac491fdf14e23b9c0e6fa0204e375a8723543dc` for both
arms. The shared control effective configuration hash is
`59b4f1a0d00a7ba4003a0edf1e902b4e641276844734ca0cd98c1a413d2e1f4e`. The
verification effective configuration hash is
`82ff86295bf5ba7b43a5034adea9532e7da8b9c04a909edd8cf63ba96c2ec42e`.

The four counted entries are in `scorecards/entries/` and on the
[scorecard](../../scorecard.md) page. The two shared control entries keep the
arm label `LPE5 control`. The two fresh entries use the arm label
`LPE4 verify spec`.

## Interpretation

This Easy persuasion lesson does not load an extension. The signal is a weak
positive lead for the lesson, not confirmation. The verification arm passed one
of two trials, and it passed more checks with fewer test commands, turns,
tokens, compactions, and errors. Trial 2 still shows the core failure: the
model ran the project test command many times, saw the Phase 1 home test pass,
and declared all Phase 2 acceptance criteria met while its `models.py` was
broken. The guidance can prompt extra checks, as in trial 1, but it does not
guarantee whole-spec verification.

The sample is two trials per arm on one case, one model profile, and a
configuration with automatic context discovery disabled. It is an exploratory
screen, not a rate. The baseline is reused from the LPE5 fixed sample and is
from an earlier time window and an earlier harness revision. The treatment
bundles the verification line and the completion rule into one factor. A
repeated fixed sample is necessary before any rate claim. The lesson does not
declare a winner.

### Run it yourself

Use the Satyrn Evals branch `experiment/lpe4-verify-spec` at `ee5b05b` for the
verification case revision. Start each trial from a fresh workspace with the
profile files in the raw evidence root. The shared control records stay in the
retained LPE5 root. If you run a fresh control, use the base case in the same
branch.

```bash
uv run --frozen satyrn-evals run \
  --case agentclinic-workshop-01-complaints-board-lpe4-verify-spec \
  --provider nono --agent satyrn-agent --arm "LPE4 verify spec" \
  --host-profile <host-profile.json> --model-profile <model-profile.json> \
  --run-root <run-root> --runs 1

uv run --frozen satyrn-evals run \
  --case agentclinic-workshop-01-complaints-board \
  --provider nono --agent satyrn-agent --arm "LPE5 control" \
  --host-profile <host-profile.json> --model-profile <model-profile.json> \
  --run-root <run-root> --runs 1
```
