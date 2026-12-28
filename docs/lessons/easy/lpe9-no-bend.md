# No-bend project facts

Add plain Do not bullets so the model keeps dependencies, test configuration, and existing tests unchanged.

- **Lesson:** LPE9
- **Status:** measured exploratory screen. No winner.
- **Mechanism:** persuasion and context
- **Easy rule:** no extensions, guards, or workflow hooks
- **Case:** `agentclinic-workshop-01-complaints-board` (`b3d9f11260ef`) and
  `agentclinic-workshop-01-complaints-board-lpe9-no-bend` (`9ab43ddc9859`)
- **Model profile:** `satyrn-local/ternary-bonsai-2-9b`, profile SHA-256
  `dbd52e6e4bdad767caa4ed56f5ace629c3f12b6488c13b6ee352fc1ea93957c5`

## Problem

The model bends the project by installing packages, adding test configuration files, or weakening tests to get green.

## Eval case

The control arm uses the repaired AgentClinic Phase 2 case
`agentclinic-workshop-01-complaints-board` with case hash
`b3d9f11260efe1b354a1a327a6a46ba4d38b3eacc02b96e77bdb93c12cd76372`. The
experiment runs four fresh control trials. It does not reuse the LPE8 control
records.

The no-bend arm uses a new revision on the Satyrn Evals branch
`experiment/lpe9-no-bend` at commit
`155d27e978815dd1c6bc54ac7c2a720bf3072b54`. The branch starts at the
integration commit `019a6e2bb2fe639e185ff50ab3e8dd6343eec41e`. The no-bend
case hash is
`9ab43ddc985909a4a7ab6863e9feafa25f69def951dafde96c8e029a20ec61d4`. The
revision copies the base case files. The `case.yaml` id changes to match the
manifest entry. The agent-visible difference is only `workspace/AGENTS.md`.

Both arms use the same model, Satyrn Agent `0.1.0`, provider `nono` `0.16.0`,
and agent policy. The policy supplies `--no-context-files` and `--no-skills`
and uses `--remediations none`. Both arms include the same base workspace and
grader. The experiment does not stack LPE1, LPE2, LPE3, LPE4, LPE5, LPE7, LPE8,
or any other lesson. No extension, guard, acceptance gate, or workflow hook is
loaded. The two cases stay local-only in the manifest. The Satyrn Evals harness
is `613c3ab`, and this experiment changes no harness source.

## Evidence

Mellum Worker's learn records detect `bent-project` patterns: added
`__init__.py`, `conftest.py`, `pytest.ini`, `setup.cfg`, `pyproject.toml`,
`uv.lock`, or `pip`/`uv add` commands. The facts section suggests plain `Do
not:` bullets. That source evidence is in the
[Easy persuasion and configuration harvest](../../research/2026-12-27-easy-persuasion-configuration-harvest.md).

Localpowers exploratory screen at four fresh trials per arm:

- Preregistration:
  [LPE9 no-bend project facts preregistration](../../research/2026-12-28-lpe9-no-bend-preregistration.md)
- Results:
  [LPE9 no-bend results](../../research/2026-12-28-lpe9-no-bend-results.md)
- Fresh raw evidence root:
  `localpowers-evidence/lpe9-no-bend-n4-2026-12-28` from `~/projects/satyrn`,
  outside Git
- Fresh manifest SHA-256:
  `57867e248ce39a76ab98412f0ea77da03ba0747c65a26578840f4b4d093dea5c`

The command digest and input digest match across all eight records. The arm
labels are `LPE9 control` and `LPE9 no-bend`. The effective configuration hash
differs only by the arm label. The control effective configuration hash is
`541bc9079930ecad06e2eff9b6052bfca5c8c0ac1b1a137352f123a5808c0f99`. The
no-bend effective configuration hash is
`9aa4fd2078981dcc2ad03890043ff4a292fd883355b57fdb11a3f0f577ccb3ca`.

## Change

Add plain `Do not:` project facts for new dependencies, test config files, and
weakened tests. Keep the bullet labels exact and plain text.

```text
- Do not: install packages or add dependencies
- Do not: add __init__.py, conftest.py, pytest.ini, or setup.cfg
- Do not: weaken or remove existing tests
```

The existing facts and the `Do not: start servers` bullet stay in place. The
instruction stays 2,640 bytes and is identical in both arms. Every other
workspace file and every grader file stays byte-identical to the base case.

## Validation

The counted sample has eight fresh trials, four per arm, in a preregistered
order. One control trial was mechanically invalid with `agent_failed` and
stayed in the sample. All eight trials completed with no error block and no
out-of-layout file. No guard block, guard replacement, or timeout replacement
fired. Both arms recorded 11 capability registrations per trial.

| Arm | Prompt bytes | Trials | Valid | Passed | Valid checks | All-trial checks | Turns median | Tokens median | Wall median | Tool errors | Compactions |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| LPE9 control | 2,640 | 4 | 3 | 0 | 31/39 (79.5%) | 35/52 (67.3%) | 69.0 | 25,705.0 | 226.7s | 15 | 9 |
| LPE9 no-bend | 2,640 | 4 | 4 | 0 | 32/52 (61.5%) | 32/52 (61.5%) | 54.0 | 21,056.0 | 197.8s | 13 | 5 |

Both arms passed 0 of 4 trials. The no-bend arm had no invalid trial. The
control arm had one 200-turn invalid trial. The control arm passed three more
checks in the aggregate and had a higher check rate. The no-bend arm had lower
medians for turns, tokens, and wall time, but the control invalid trial raises
the control medians.

Neither arm used a package install command, changed `pyproject.toml` or
`uv.lock`, added test configuration files, or weakened an existing test. Two
control trials modified `tests/test_home.py` by adding tests without changing
the original assertions. No no-bend trial created or edited a test file. The
model read `AGENTS.md` through a shell command or file read in 2 of 4 control
trials and 3 of 4 no-bend trials.

The current Satyrn Evals record has no separate model request field. The
results record reports the assistant `message_end` event count as the request
measure. It equals turns in all eight trials.

The eight sanitized entries are in `scorecards/entries/` and on the
[scorecard](../../scorecard.md) page. The four control entries use the arm
label `LPE9 control`. The four no-bend entries use the arm label `LPE9 no-bend`.

## Interpretation

This Easy persuasion lesson does not load an extension. The signal is null on
pass rate, and the target behavior did not occur in either arm. The screen does
not show that the plain `Do not:` facts prevent dependency writes, test
configuration writes, or test weakening.

The failure patterns limit the lesson. The model still failed the
timezone-aware timestamp, positional constructor, module list name, and
template context checks. The no-bend arm created or edited no test file. The
control arm appended tests to the existing test file in two trials. A later
combined Easy collection must watch whether the no-bend facts prevent a project
bend on a case that invites one, whether the facts discourage new tests, and
whether any Easy lesson fixes the model contract and template context failures
that remain the main blocker.

The sample is four trials per arm on one case and one model profile. The screen
is not a rate estimate and does not declare a winner.

### Run it yourself

Use the Satyrn Evals branch `experiment/lpe9-no-bend` at `155d27e` for the
no-bend case revision. Start each trial from a fresh workspace with the profile
files in the raw evidence root. Run both arms in the same experiment. Do not
reuse the LPE8 control records.

```bash
uv run --frozen satyrn-evals run \
  --case agentclinic-workshop-01-complaints-board \
  --provider nono --agent satyrn-agent --arm "LPE9 control" \
  --host-profile <host-profile.json> --model-profile <model-profile.json> \
  --run-root <run-root> --runs 1

uv run --frozen satyrn-evals run \
  --case agentclinic-workshop-01-complaints-board-lpe9-no-bend \
  --provider nono --agent satyrn-agent --arm "LPE9 no-bend" \
  --host-profile <host-profile.json> --model-profile <model-profile.json> \
  --run-root <run-root> --runs 1
```
