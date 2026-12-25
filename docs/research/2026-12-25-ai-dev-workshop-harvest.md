# AI Dev Workshop harvest

Date: 2026-12-25

This record lists the AI Dev Workshop source parts, their license and permission
state, and their destination in Localpowers or Satyrn Evals.

## Source and permission

Path: `../jetbrains/ai-dev-workshop`

Supported branches:

| Branch | Commit | Date | Role |
| --- | --- | --- | --- |
| `dev` | `6364f8f06d38fa9ff89417d1e964917d0b3bf134` | 2026-12-18 | Default workshop branch. |
| `phase-4-run` | `0442e265d1569cc96d93f1c6fbdbc0d7a955c567` | 2026-12-05 | Phase 4 rehearsal branch. |

The current checkout is on branch `satyrn-accept` at
`a744bcca582747fc33fc0ad4e13de7d7d5048de1`. Read a supported branch with
`git show` or a separate worktree. Do not read the current checkout as a
source branch.

The repository has no `LICENSE` file. GitHub reports no license. Paul Everitt
confirmed that the code is his work, and he is with JetBrains. The source
record keeps that permission statement. The license and permission state for
an eval case belongs to `satyrn-ai/satyrn-evals#63`. Do not treat the source
as a published open-source package.

The raw evidence path is `../jetbrains/ai-dev-workshop-mellum-evidence`. It
stays local. See the [evidence index](2026-12-25-ai-dev-workshop-evidence-index.md).

## Branch inventory

Both branches have 12 TypeScript extension files in `pi-extensions/`. The
extensions differ by 2 insertions and 1 deletion in `plan-approval.ts`.

`dev` holds the Phase 1 to Phase 4 FastAPI complaint app and its `templates/`,
`models.py`, and `app.py`. It also has two Python tests under `tests/`, three
root test files, and specification and plan records for Phases 1 to 4. Its
`specs/roadmap.md` lists Phases 1 to 4 and marks only Phase 1 as done.

`phase-4-run` holds `pi-extension.md`, `tests/conftest.py`, four Python test
files under `tests/`, and 17 scripted extension tests under `tests/pi/`. Its
`specs/roadmap.md` marks Phases 2 and 3 as done. Its Superpowers records use
dated file names for Phases 1 to 3.

Both branches enable 10 extension paths in `.pi/settings.json`. The settings
set `keepRecentTokens` to 8000, add the `find` and `grep` tools, and pin the
Superpowers package to
`git:github.com/obra/superpowers@22f0b463e7a5e579904dd6211a520321035526f7`.

## Extension inventory

The line count is from the `phase-4-run` branch.

| Extension | Lines | Function | Destination |
| --- | ---: | --- | --- |
| `bash-timeout.ts` | 38 | Limits every `bash` call to 30 seconds and adds a hint on timeout. | LP.4 |
| `drop-old-thinking.ts` | 33 | Removes old assistant thinking from the request through the `context` event. | LP.4, LP.5 |
| `edit-whitespace.ts` | 70 | Supplies the file text for an edit that differs only in whitespace. | LP.4, LP.5 |
| `final-review.ts` | 201 | Runs the final review chain and records the verdict through `save_review`. | LP.4, LP.5 |
| `frozen-pytest-plans.ts` | 438 | Rewrites commands, checks, and headings in saved plans under `docs/superpowers/plans/`. | LP.4, LP.5, LP.7 |
| `frozen-python.ts` | 24 | Rewrites a bare `python` shell segment to `uv run --frozen python`. | LP.4 |
| `keep-branch.ts` | 200 | Blocks direct Git branch changes and runs the finish check for Phase 4. | LP.4, LP.5 |
| `no-live-server.ts` | 75 | Blocks a shell call that starts a server or sends a loopback request. | LP.4 |
| `plan-approval.ts` | 936 | Enforces the design, plan, approval, and execution stages and the task ledger. | LP.4, LP.5 |
| `project-check.ts` | 34 | Compares the Pi model context window and thinking level with `.pi/project.json`. | LP.4 |
| `project-config.ts` | 85 | Reads `.pi/project.json` for paths, prompts, commands, servers, and tools. | LP.4 |
| `superpowers-unbootstrap.ts` | 66 | Hides the Superpowers bootstrap and unused skills from automatic selection. | LP.4, LP.7 |

`tests/pi/` holds 17 scripted `.test.mjs` files for the extension handlers and
integration behavior. These tests are prior art for the scripted-model tests
in `satyrn-agent#44`.

## Project files and port map

| Source part | Contents | Destination |
| --- | --- | --- |
| `pi-extension.md` | Design and measurement record for the extension set on `phase-4-run`. | LP.4 design input, LP.7 compatibility input |
| `pi-extensions/` | The 12 extensions and package files above. | LP.4 ports, LP.5 state-keyed hooks |
| `tests/pi/` | 17 scripted `.test.mjs` files. | LP.4 scripted test pattern |
| `.pi/project.json` | Roadmap path, prompt patterns, planning skill, commands, tools, server patterns, shell limit, and model settings. | LP.4 configuration arm, Satyrn Evals #60 policy |
| `.pi/settings.json` | Extension list, tools, compaction, and Superpowers pin. | LP.4 configuration arm, Satyrn Evals #60 policy |
| `.pi/skills/fastapi-testing/SKILL.md` | Cut-down testing skill for the workshop app. | LP.4 skill arm |
| `AGENTS.md` | Project commands and the rule that forbids a live server. | LP.3 fixture, LP.7 input |
| `specs/` | Mission, roadmap, and tech stack. | LP.3 fixture, LP.7 input |
| `docs/superpowers/` | Spec and plan files in the Superpowers format. | LP.7 artifact format input |
| `app.py`, `models.py`, `templates/`, `tests/` | The FastAPI complaint app and its tests. | LP.3 fixture, Satyrn Evals AgentClinic cases |
| Evidence grader | `grader/phase4_acceptance.py` and `grading/` in the evidence directory. | LP.3 grading reference, Satyrn Evals #29 and #33 |
| `../jetbrains/ai-dev-workshop-mellum-evidence` | Raw session and trial evidence. | Local evidence store, LP.3 and LP.4 analysis |
| `README.md` prompts and `setup.md` | Design, plan, approval, and finish prompts, plus host setup. | LP.3 baseline prompt input, Satyrn Evals #60, LP.8 setup |

The evidence directory index is in
[the AI Dev Workshop evidence index](2026-12-25-ai-dev-workshop-evidence-index.md).
No raw evidence goes into Git.

## Notes for later cycles

- The extension set moves steering from prompt text into code. This is the
  LP.4 input and the prior art for the persuasion question.
- The scripted tests examine the loop with a scripted model. They do not prove
  model behavior.
- The app source has permission from the author and no license file. A public
  case needs a recorded permission state under Satyrn Evals #63.
- The raw evidence holds full prompts and host paths. Keep it local.

Related records: `KICKOFF.md`, `PATHS.md`, [development process](../sdd.md).
