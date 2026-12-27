# LP.4 Deterministic Pi extensions implementation plan

**Goal:** Port and clean up the AI Dev Workshop extension behavior from
`phase-4-run` into Localpowers, recreate the tests with scripted and live
checks, and compare the result against the LP.3 baseline.

**Architecture:** The extensions move steering and guardrails from prompt text
into code. The prior art is the twelve TypeScript extensions of the AI Dev
Workshop checkout, the seventeen scripted `.test.mjs` files, the `.pi` project
and settings configuration, and the cut-down FastAPI testing skill. Localpowers
holds the port and its tests.

**Tech Stack:** Markdown, Zensical, Python, Pi extensions, Nono, Satyrn Evals.

**Design:** `ROADMAP.md`,
`docs/research/2026-12-25-ai-dev-workshop-harvest.md`,
`docs/research/2026-12-25-tinypowers-harvest.md`,
`docs/research/2026-12-25-lp3-baseline-results.md`

- Status: superseded
- Date: 2026-12-27
- Cycle: LP.4 Deterministic Pi extensions
- Approval: The user picked LP.4 as the next cycle on 2026-12-27. The extension
  set that makes up the first bounded cycle still needs the human decision.

## Spec

This cycle changes Localpowers product behavior. It needs a Localpowers spec at
`docs/specs/YYYY-MM-DD-<topic>-design.md` before any extension is ported. The
spec names the extension set, the behavior of each extension, and the test
contract. It is the first task below.

## User documentation

This cycle adds user-facing behavior. It needs a Localpowers user documentation
page, written between the spec and the plan, as the project rules require.

## Inputs from the harvest

| Input | Source | Lines or size |
| --- | --- | --- |
| Extension set | `pi-extensions/` of the AI Dev Workshop `phase-4-run` branch | 12 files, 38 to 936 lines each |
| Scripted tests | `tests/pi/` | 17 `.test.mjs` files |
| Project configuration | `.pi/project.json`, `.pi/settings.json` | paths, prompts, commands, tools, server patterns, shell limit, model settings |
| Skill arm | `.pi/skills/fastapi-testing/SKILL.md` | cut-down testing skill |
| Design record | `pi-extension.md` | design and measurement record for the extension set |

The extension list is in the harvest record. The small guards are `bash-timeout`,
`frozen-python`, `no-live-server`, `project-check`, and `edit-whitespace`. The
larger ones are `plan-approval`, `frozen-pytest-plans`, `final-review`,
`keep-branch`, `project-config`, `superpowers-unbootstrap`, and
`drop-old-thinking`.

## Global Constraints

- Use ASD-STE100 Simplified Technical English, Issue 9, Strict mode for
  Localpowers documents.
- The Localpowers GitHub remote is skipped for now.
- Do not create GitHub issues until the user asks.
- Do not make a comparative claim without preregistration.
- Do not put raw telemetry, full prompts, or large trial output into Git.
- Use the Testing Value Gate before adding a test.
- Record model roles and pin changes in `PATHS.md`.

## Tasks

- [ ] Brainstorm the first bounded cycle with the human: which extensions go
      first and which are deferred to LP.5 or LP.7. The roadmap says the exit
      evidence is one or more reviewed extension cycles, so the first cycle does
      not need the whole set.
- [ ] Write the Localpowers spec for the extension set chosen in the brainstorm.
- [ ] Write the Localpowers user documentation page for the chosen extensions.
- [ ] Port the chosen extensions and their configuration contract.
- [ ] Recreate the scripted model tests for the chosen extensions, using the
      AI Dev Workshop `.test.mjs` files as prior art.
- [ ] Run the live checks against the local model, with a preregistered
      comparison against the LP.3 baseline.
- [ ] Record the result and close the cycle; supersede this plan with the next
      LP.4 cycle when the extension set is split.

## Open questions for the human

- Where does the port live: Python in Localpowers, or the TypeScript Pi
  extension format, or both for compatibility?
- Which of the twelve extensions form the first bounded cycle? The harvest
  marks the larger ones (`plan-approval`, `frozen-pytest-plans`, `final-review`,
  `keep-branch`, `project-config`) as LP.4 and LP.5 or LP.7 inputs alike.
- Does the first cycle use the FastAPI testing skill arm, or leave it to LP.5?
- Which local model and host profile is the live check run against, and does
  the comparison use the LP.3 baseline host or a fresh baseline?

## Result

Superseded on 2026-12-27. The user redirected the next work to Satyrn Agent
and the Small AI Learning Center recreation. LP.4 stays proposed with its
open questions. No extension was ported in this cycle. The LP.8a learning
center skeleton is the current cycle.
