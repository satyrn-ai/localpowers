# Superpowers harvest

Date: 2026-12-25

This record lists the Superpowers workflow, artifact formats, and skills. It
records the compatibility target for Localpowers.

## Source and license

Path: `../../PycharmProjects/superpowers`

Commit: `522986dabe61efd8bee711a6ffe30df679cf6195` on branch `main`.

Version: `7.1.0`.

License: MIT License, Copyright (c) 2025 Jesse Vincent.

The checkout has 15 skills under `skills/` and 80 files under `tests/`. It
holds a Pi extension at `.pi/extensions/superpowers.ts`, an OpenCode plugin,
harness ports, and a porting guide at `docs/porting-to-a-new-harness.md`.

## Skills

| Skill | Purpose |
| --- | --- |
| `brainstorming` | Find intent, lay out approaches, write the design, and obtain approval. |
| `diagnosing-superpowers` | Explain a session failure and build a bug report. |
| `dispatching-parallel-agents` | Split independent work across agents. |
| `executing-plans` | Execute a plan in the current session with a ledger and per-task checks. |
| `finishing-a-development-branch` | Test the branch, then merge, push, or keep it, and clean up. |
| `receiving-code-review` | Examine review feedback before a change. |
| `requesting-code-review` | Dispatch a review with a focused package. |
| `subagent-driven-development` | Run a plan with a fresh implementer and reviewer per task. |
| `systematic-debugging` | Find a fault cause before a fix. |
| `test-driven-development` | Write the failing test before product code. |
| `using-git-worktrees` | Isolate work in a worktree. |
| `using-superpowers` | Load the applicable skill before an action. |
| `verification-before-completion` | Require evidence before a completion claim. |
| `writing-plans` | Write an implementation plan from the spec. |
| `writing-skills` | Create, edit, and test a skill. |

The workflow helpers include `task-start`, `task-done`, `sdd-workspace`,
`task-brief`, `sdd-repo`, and `review-package`. They keep a plan ledger and
review package in `.superpowers/sdd/<plan>/`.

The Localpowers development process also uses the external `pr-review-loop`
skill from `rochecompaan/pi-config`. That skill is not in this checkout.

## Artifact formats

Superpowers writes specifications to
`docs/superpowers/specs/YYYY-MM-DD-<topic>-design.md` and plans to
`docs/superpowers/plans/YYYY-MM-DD-<feature-name>.md`.

Localpowers uses three record locations:
`docs/specs/YYYY-MM-DD-<topic>-design.md`,
`docs/plans/YYYY-MM-DD-<topic>.md`, and
`docs/research/YYYY-MM-DD-<topic>.md`.

The workflow sequence stays the same: brainstorm, approaches, design,
writing-plans, execution choice, executing-plans or subagent-driven-development,
review, and finishing-a-development-branch.

Superpowers injects a synthetic bootstrap message with the `using-superpowers`
rule. The `session_start` and `session_compact` events refresh the
`injectBootstrap` flag and the bootstrap timestamp. The `context` handler
injects the request-local bootstrap on every prompt unless the incoming
messages already contain it. The injection stays active for the whole session.
The AI Dev Workshop `superpowers-unbootstrap.ts` extension removes that
bootstrap and disables automatic selection of the listed skills.

The Localpowers `docs/sdd.md` and `AGENTS.md` already adopt the Superpowers
cycle. The artifact path difference is open work for LP.7.

## Port map

| Source part | What it gives Localpowers | Destination |
| --- | --- | --- |
| Skill workflow and sequence | The design, plan, execute, review, and finish process. | LP.7 compatibility target. See [development process](../sdd.md) |
| `brainstorming`, `writing-plans`, `executing-plans` | Design approval, plan tasks, ledger, and per-task checks. | LP.7. Localpowers cycle process |
| `requesting-code-review`, `receiving-code-review`, `verification-before-completion` | Review and evidence rules. | Localpowers cycle process |
| `finishing-a-development-branch` | Branch completion menu and cleanup rules. | Localpowers cycle closure |
| `subagent-driven-development`, `dispatching-parallel-agents`, `using-git-worktrees` | Parallel and isolated execution patterns. | LP.7 compatibility input |
| `systematic-debugging`, `test-driven-development` | Fault and test-first rules. | Localpowers cycle process |
| `writing-skills`, `diagnosing-superpowers` | Skill authoring and diagnosis. | LP.8 docs and LP.7 |
| `docs/superpowers/specs/` and `docs/superpowers/plans/` | Default artifact paths. | LP.7 compatibility decision |
| `.pi/extensions/superpowers.ts` and the bootstrap injection | Runtime skill delivery and bootstrap behavior. | LP.4 `superpowers-unbootstrap` counter. LP.7 |
| `tests/` and `scripts/` | Skill layout, size, and harness checks. | LP.7 check reference |
| `docs/porting-to-a-new-harness.md` | Guidance for another harness. | LP.7 and LP.5 input |

## Notes for later cycles

- Keep the Superpowers artifact formats and workflow as the compatibility
  target. LP.7 must decide how Localpowers maps `docs/superpowers/` to
  `docs/specs/`, `docs/plans/`, and `docs/research/`.
- Do not fork Superpowers without a recorded decision. The AI Dev Workshop
  `superpowers-unbootstrap.ts` is a Pi extension that counters the bootstrap
  without a fork.
- Superpowers is MIT licensed. A copied passage still needs a source note.

Related records: [AI Dev Workshop harvest](2026-12-25-ai-dev-workshop-harvest.md),
`docs/sdd.md`, `AGENTS.md`, [development process](../sdd.md).
