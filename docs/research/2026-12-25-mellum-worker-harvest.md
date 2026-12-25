# Mellum Worker harvest

Date: 2026-12-25

This record lists the Mellum Worker source parts, their license state, and their
destination in Localpowers or Satyrn Evals.

## Source and license

Path: `../pauleveritt/mellum-worker`

Commit: `7d4576ec814335d333ce7acd38f1b10caf7726cb` on branch
`docs/sft-tunes-easy-screen`. The branch is not the default branch. The
checkout has one untracked file,
`learn/code/suites/medium/base/data.db`.

License: MIT License, Copyright (c) 2026 Paul Everitt. The README points to
the package at `github.com/andrevanzuydam/mellum-worker`. The source is prior
art for the JetBrains Mellum 2.1 12B-A2.5B Thinking model and Pi.

The checkout has 6,289 tracked files. The `runs/` directory is 15 GB and stays
local. The `evals/` directory is 13 MB and holds 55 trial directories. Raw
transcripts, full prompts, and large trial output stay out of Git. See
[research and eval evidence rules](../sdd.md#research-and-eval-evidence).

The local snapshot `mellum-source` is a linked worktree of
`../pauleveritt/mellum-worker` at detached HEAD
`0e4a9b6859cbe447adbca537c5738f24a862d214`. That commit is 13 commits behind
the recorded checkout revision. It has 3,956 files and 26,706,089 bytes outside
`runs/`, caches, and editor directories. Its tree SHA-256 is
`ea99e258b23d6324d572a740fb36c909504c79ddb75cb829c08c0048271e11ec`.
The README, license, and main docs match the current checkout. Its `runs/`
directory is 41 MB and holds 2,242 files.

## Inventory

| Area | Tracked files | Contents |
| --- | ---: | --- |
| `evals/` | 2,750 | 55 trial directories for the ladder and flow screens. |
| `runs/` | 2,245 | Local run output. The directory is 15 GB and stays out of Git. |
| `learn/` | 608 | Learning center, lessons, challenges, suites, flow runner, and tests. |
| `docs/` | 241 | Flow harness, extensions, recipe, SDD, backend notes, and Superpowers records. |
| `ladder/` | 224 | Rung runner, score, sandbox, Pi launch and trace, records, and 24 tests. |
| `tests/` | 79 | Node tests for extensions, docs, lessons, and behavior. |
| `extensions/` | 35 | 34 TypeScript extension files and package files. |
| `remedies/` | 31 | Remedy units in 8 categories and 5 presets. |
| `scripts/` | 27 | Ladder, baseline, and containment scripts. |
| `skills/` | 11 | `mellum-setup` skill. |
| `templates/`, `dashboard/`, `.pi/`, `.github/` | 12 | Templates, dashboard, Pi settings, and workflows. |

The main documents are `docs/flow-harness.md`, `docs/harness-learnings.md`,
`docs/recipe.md`, `docs/developing-with-extensions.md`, `docs/sdd.md`, and
`docs/local-primary.md`. The backend notes are in `docs/backends/` for
llama.cpp, mlx-lm, ollama, and omlx.

The 34 TypeScript files in `extensions/` are:
- Commands and plan: `bounded.ts`, `mellum-check.ts`, `mellum-commands.ts`,
  `mellum-control.ts`, `mellum-plan.ts`, `mellum-worker.ts`, and
  `mellum-acceptance.ts`.
- Context and facts: `mellum-context.ts`, `mellum-facts.ts`, `mellum-feed.ts`,
  `mellum-knowledge.ts`, `mellum-last.ts`, `mellum-nonblock.ts`,
  `mellum-override.ts`, and `mellum-think-tags.ts`.
- Guards and quality: `mellum-guards.ts`, `mellum-loop.ts`,
  `mellum-loopguard.ts`, `mellum-quality.ts`, `mellum-surgical.ts`,
  `mellum-verify.ts`, and `mellum-vision.ts`.
- Flow and records: `mellum-flow.ts`, `mellum-record.ts`,
  `mellum-recorder.ts`, and `mellum-replay.ts`.
- Files and remedies: `mellum-files.ts`, `mellum-remedies.ts`, and
  `mellum-rethink.ts`.
- Learning: `mellum-learn.ts`, `mellum-lesson-tutor.ts`, and
  `mellum-lessons.ts`. The `skills/` directory holds the `mellum-setup`
  skill.
- Tool call assist: `content-tool-call-assist/index.ts` and
  `content-tool-call-assist/parse.ts`.

The remedy directory has 25 units, `install.ts`, and 5 presets. The remedy
categories are `check`, `context`, `delegate`, `guard`, `nudge`, `prompt`,
`tool`, and `workflow`. The presets are `baseline-worker`, `easy`, `medium`,
`hard`, and `pre-thin-worker`.

The learning center has an index, glossary, pathology map, scoreboard, lessons,
challenges, project notes, and the `learn/code/` runner and suites. The suites
are `learn/code/suites/easy`, `learn/code/suites/medium`, and
`learn/code/suites/hard`. The flow runner is `learn/code/flow_run.py`.

## Port map

| Source part | What it gives Localpowers | Destination |
| --- | --- | --- |
| `ladder/` | Rung runner, score, sandbox, Pi launch and trace, and baseline method. | LP.3 trusted baseline. Satyrn Evals #29, #33, #64, and #69 |
| `docs/flow-harness.md`, `extensions/mellum-flow.ts`, `learn/code/flow_run.py` | Flow harness with phase tools, per-phase gates, fixture restore, and hidden final grader. | LP.5 workflow candidates |
| `docs/harness-learnings.md` | Measured lessons: oracle against proxy, per-phase scoring, fixture restore, schema injection, failure feedback. | LP.5 design input, LP.3 design input |
| `docs/recipe.md`, `docs/local-primary.md` | Worker role inversion and prompt facts. | LP.3 baseline input, LP.8 |
| `docs/developing-with-extensions.md` | Extension guidance and boundaries. | LP.4 design input |
| `docs/sdd.md`, `docs/superpowers/` | Local SDD process and Superpowers-format specs, plans, and research. | LP.7 compatibility input, LP.1 reference |
| Root notes (`README.md`, `LEARNING.md`, `LESSONS.md`, `THEORIES.md`, `HANDOVER.md`, `ROADMAP*.md`) | Prior-art narrative and roadmap. | LP.8 learning content, LP.3 design reference |
| `extensions/` | 34 TypeScript extensions, including guard, flow, remedy, learning, and tool-call assist parts. | LP.4 ports. LP.5 workflow parts. LP.6 tool-call candidate |
| `remedies/` | 25 remedy units and 5 presets, including nudge, guard, context, prompt, tool, and workflow units. | LP.4 extension units. Satyrn Evals #60 arm policy |
| `learn/code/suites/` | Easy, medium, and hard suites with expected checks and layout. | Satyrn Evals #65 suite metadata. LP.3 suite selection |
| `learn/` | Lessons, pathologies, glossary, scoreboard, and challenges. | LP.8 learning center. LP.3 pathology list |
| `evals/` | 55 trial directories and the ladder evidence. | Local evidence store. LP.3 method and results |
| `runs/` | 15 GB of raw run output. | Local evidence store only |
| `docs/backends/` | Backend setup notes for llama.cpp, mlx-lm, ollama, and omlx. | LP.8 docs |
| `skills/mellum-setup/SKILL.md` | Setup skill for a local Mellum host. | LP.8 docs |
| `scripts/`, `templates/`, `dashboard/` | Support scripts, templates, and scoreboard source. | LP.3 support. LP.8 evaluation |
| `prompts/` | Prompt reference. | LP.4 and LP.5 prompt input |

The docs, learning center, templates, and prompts need a port decision and a
sanitized copy in a reviewed cycle. Do not copy the learning center or the
trial evidence in this cycle.

## Notes for later cycles

- The `evals/` and `runs/` directories hold the measured history behind the
  ladder and flow results. They stay in the local evidence store.
- The suite files are MIT licensed. A suite port still needs a provenance
  record with the source commit and the license evidence.
- The flow harness and the remedy units are prior art. They are not Localpowers
  product code until a reviewed cycle ports them.
- The model is Mellum 2.1. Localpowers uses Ternary Bonsai 2 9B. Do not
  transfer a measured rate from Mellum to Bonsai without a new run.

Related records: `KICKOFF.md`, `PATHS.md`,
[AI Dev Workshop harvest](2026-12-25-ai-dev-workshop-harvest.md),
[development process](../sdd.md).
