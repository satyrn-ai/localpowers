# Scope fence and in-process checks

State the current phase only and require in-process TestClient checks instead of a live server.

- **Lesson:** LPE8
- **Status:** measured exploratory screen. No winner.
- **Mechanism:** persuasion and context
- **Easy rule:** no extensions, guards, or workflow hooks
- **Case:** `agentclinic-workshop-01-complaints-board` (`b3d9f11260ef`) and
  `agentclinic-workshop-01-complaints-board-lpe8-scope-in-process` (`a0b19766c309`)
- **Model profile:** `satyrn-local/ternary-bonsai-2-9b`, profile SHA-256
  `dbd52e6e4bdad767caa4ed56f5ace629c3f12b6488c13b6ee352fc1ea93957c5`

## Problem

Future phases and live-server starts pull the model out of scope and waste the trial.

## Eval case

The control arm uses the repaired AgentClinic Phase 2 case
`agentclinic-workshop-01-complaints-board` with case hash
`b3d9f11260efe1b354a1a327a6a46ba4d38b3eacc02b96e77bdb93c12cd76372`. The
experiment runs four fresh control trials. It does not reuse the LPE7 control
records.

The scope fence arm uses a new revision on the Satyrn Evals branch
`experiment/lpe8-scope-in-process` at commit
`019a6e2bb2fe639e185ff50ab3e8dd6343eec41e`. The branch starts at the
integration commit `fba4a3cbead12d8d1a4b43b0258e5397cccce341`. The scope fence
case hash is
`a0b19766c30921346fd5500856ea338f849c33da7682e014513ba97b1c5c9f70`. The
revision copies the base case files. The `case.yaml` id changes to match the
manifest entry. The agent-visible differences are only in `instruction.md`,
`workspace/specs/roadmap.md`, and `workspace/AGENTS.md`.

Both arms use the same model, Satyrn Agent `0.1.0`, provider `nono` `0.16.0`,
and agent policy. The policy supplies `--no-context-files` and `--no-skills`
and uses `--remediations none`. Both arms include the same base workspace and
grader. The experiment does not stack LPE1, LPE2, LPE3, LPE4, LPE5, LPE7, or
any other lesson. No extension, guard, acceptance gate, or workflow hook is
loaded. The two cases stay local-only in the manifest. The Satyrn Evals harness
is `613c3ab`, and this experiment changes no harness source.

## Evidence

AI Dev Workshop and AgentClinic `AGENTS.md` require `uv run --frozen python -m
pytest` and in-process `TestClient(app)` checks with `follow_redirects=False`.
They forbid running `uvicorn` or `python app.py`. Localpowers Phase 2 repair
removed future phases and the test-writer note. That source evidence is in the
[Easy persuasion and configuration harvest](../../research/2026-12-27-easy-persuasion-configuration-harvest.md).

Localpowers exploratory screen at four fresh trials per arm:

- Preregistration:
  [LPE8 scope fence preregistration](../../research/2026-12-28-lpe8-scope-in-process-preregistration.md)
- Results:
  [LPE8 scope fence results](../../research/2026-12-28-lpe8-scope-in-process-results.md)
- Fresh raw evidence root:
  `localpowers-evidence/lpe8-scope-in-process-n4-2026-12-28` from
  `~/projects/satyrn`, outside Git
- Fresh manifest SHA-256:
  `b78f0107cdac49a995821ae761975a3efb18e40ad835a30094f195f75d7aaf24`

The command digest and input digest match across all eight records. The arm
labels are `LPE8 control` and `LPE8 scope in-process`. The effective
configuration hash differs only by the arm label. The control effective
configuration hash is
`05f5f1e7cbae43de1179399d45a11b185cb9ad560f60ae69741af29cf18f1046`. The scope
fence effective configuration hash is
`80dab08d09f25e66acafe1b94b98988310452036af9fcf7be9a81b78c7b57f44`.

## Change

Keep only the current phase in the instruction and roadmap. Remove the Phase 1
user stories and acceptance list from the prompt. Keep the current Phase 2
work. Add the in-process check rule in `AGENTS.md`:

```text
- Check HTTP behavior in process with `TestClient(app)` and pass `follow_redirects=False`.
- Do not: start servers, run `uvicorn`, or run `python app.py`.
```

The control `instruction.md` is 2,640 bytes. The scope fence `instruction.md`
is 1,853 bytes, which is 787 fewer bytes or 29.8% fewer bytes. Every other
workspace file and every grader file stays byte-identical to the base case.

## Validation

The counted sample has eight fresh trials, four per arm, in a preregistered
order. One treatment trial was mechanically invalid with `agent_failed` and
stayed in the sample. All eight trials completed with no error block and no
out-of-layout file. No guard block, guard replacement, or timeout replacement
fired. Both arms recorded 11 capability registrations per trial.

| Arm | Prompt bytes | Trials | Valid | Passed | Valid checks | All-trial checks | Turns median | Tokens median | Wall median | Tool errors | Compactions |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| LPE8 control | 2,640 | 4 | 4 | 1 | 37/52 (71.2%) | 37/52 (71.2%) | 54.5 | 21,447.5 | 185.3s | 12 | 5 |
| LPE8 scope in-process | 1,853 | 4 | 3 | 2 | 33/39 (84.6%) | 44/52 (84.6%) | 50.0 | 21,253.5 | 186.4s | 1 | 7 |

The control arm made one live server start and no trial created an
out-of-scope route. The scope fence arm made no live server start and no trial
created an out-of-scope route. The model read `AGENTS.md` in 2 of 4 control
trials and 3 of 4 scope fence trials. All eight final workspaces contain
`TestClient` tests, and no trial wrote `follow_redirects=False` in its tests.

The current Satyrn Evals record has no separate model request field. The
results record reports the assistant `message_end` event count as the request
measure. It equals turns in all eight trials.

The scope fence arm passed 2 of 4 trials and the control arm passed 1 of 4.
The scope fence arm passed 7 more checks in the aggregate. The cost medians are
close. The five failed or invalid trials failed the card checks, module list
name, positional construction, timezone-aware timestamps, or template context.
The invalid treatment trial looped on a mistyped workspace path.

The eight sanitized entries are in `scorecards/entries/` and on the
[scorecard](../../scorecard.md) page. The four control entries use the arm
label `LPE8 control`. The four scope fence entries use the arm label
`LPE8 scope in-process`.

## Interpretation

This Easy persuasion lesson does not load an extension. The signal is a weak
positive lead for check coverage and pass count, and it is neutral on cost.
The scope fence arm passed one more trial, passed seven more checks, made no
live server start, and had fewer tool errors. The invalid treatment trial from a
model path-loop blocks a claim that the invalid rate improves.

The scope metric did not separate the arms. Both arms created only the two
in-scope routes. The in-process literal check also did not appear in the tests.
The rule can still help because the scope fence arm made no live server start,
while the control arm made one. The model still failed the module list
name, positional construction, timezone-aware timestamps, and template context
in failed trials.

The sample is four trials per arm on one case and one model profile. The
treatment bundles the scope fence and the in-process rule. The screen is not a
rate estimate and does not declare a winner. A later combined Easy collection
must watch whether the scope fence keeps live-server starts at zero when
combined with other lessons, whether it avoids new invalid loops, whether the
in-process rule shapes tests on cases with redirects, and whether any
combination fixes the model contract and template context failures that remain
the main blocker.

### Run it yourself

Use the Satyrn Evals branch `experiment/lpe8-scope-in-process` at `019a6e2` for
the scope fence case revision. Start each trial from a fresh workspace with the
profile files in the raw evidence root. Run both arms in the same experiment.
Do not reuse the LPE7 control records.

```bash
uv run --frozen satyrn-evals run \
  --case agentclinic-workshop-01-complaints-board \
  --provider nono --agent satyrn-agent --arm "LPE8 control" \
  --host-profile <host-profile.json> --model-profile <model-profile.json> \
  --run-root <run-root> --runs 1

uv run --frozen satyrn-evals run \
  --case agentclinic-workshop-01-complaints-board-lpe8-scope-in-process \
  --provider nono --agent satyrn-agent --arm "LPE8 scope in-process" \
  --host-profile <host-profile.json> --model-profile <model-profile.json> \
  --run-root <run-root> --runs 1
```
