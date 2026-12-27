# Easy persuasion and configuration harvest

- Date: 2026-12-27
- Sources: `pauleveritt/mellum-worker`, `pauleveritt/agentclinic`, and
  `jetbrains/ai-dev-workshop` (`dev` and `phase-4-run`)
- Focus: Easy lessons that use persuasion and project configuration only; no
  extensions, guards, or workflow hooks
- Status: proposed lesson experiments; no Localpowers lesson trial yet

## Rule for the Easy group

Easy lessons change only prompts, project notes, specs, tool policy, model
settings, or project files. They do not load an extension, guard, acceptance
gate, or custom tool. Extensions and enforcement belong to Medium and later.

Mellum Worker measured this boundary. Its Easy lessons found that three prompt
lines carried the tier while `guard/foreground-server` fired 0 times across the
measured n=6 runs and an acceptance gate fired 0 times. The lesson
“Guards You Didn't Need” says to read `guard_blocks` before crediting a guard.

## Source findings

### Mellum Worker

| Idea | Source | Evidence |
| --- | --- | --- |
| Name the layout | `learn/lessons/easy/name-the-layout.md`; `remedies/prompt/name-the-layout.ts` | One appended line took Easy from 0/3 to 2/3 and beat the old six-guard worker on turns. |
| Developer frame | `learn/lessons/easy/developer-frame.md`; `remedies/prompt/python-developer.ts` | One role sentence prepended to the system prompt took 2/3 to 3/3 at n=3; n=6 read 4/6. |
| Verify the whole spec | `learn/lessons/easy/verify-the-spec.md`; `remedies/prompt/verify-the-spec.ts` | Appending one line took 5/6 to 6/6 at n=6. |
| Project facts in `AGENTS.md` | `docs/recipe.md`; `docs/superpowers/research/2026-10-09-m7-project-facts.md` | Facts off 1/12 passed; `## Mellum` section 9/12; fallback only 7/12. Median requests fell 50 to 26. |
| Concise worker prompt | `docs/recipe.md`; `prompts/mellum-worker.md` | Worker prompt v5 is 643 characters. The test-command completion rule took rung 5 from 0/3 to 3/3. |
| Lean discovery, tools, and context | `docs/recipe.md`; `templates/pi/mellum-worker.agent.md` | Worker replaces the Pi prompt, disables project and global context, skills, and extensions, and exposes seven file tools. |
| Project facts format | `docs/recipe.md` | Plain `Test command:` bullet, plain `Do not:` bullets, 600-character cap; fallback detects pytest in `pyproject.toml`. |
| Guard caution | `learn/lessons/easy/guards-you-didnt-need.md` | Easy guards and verify gate fired 0 times; the gate scored 5/6 and added no pass. |

### AI Dev Workshop

| Idea | Source | Evidence |
| --- | --- | --- |
| Quiet pytest configuration | `dev:pyproject.toml` and `phase-4-run:pyproject.toml` | `[tool.pytest.ini_options]` sets `testpaths = ["tests"]`, `addopts = "-q --tb=short"`, `verbosity_assertions = 0`, and deprecation filters for Starlette and FastAPI. |
| Project rules in `AGENTS.md` | `dev:AGENTS.md` | Run pytest through `uv run --frozen python -m pytest`; check HTTP in process with `TestClient`; pass `follow_redirects=False`; never run `uvicorn` or `python app.py`; run tests before finish; give each phase acceptance bullet its own test. |
| Compact recent context | `.pi/settings.json` | `compaction.keepRecentTokens = 8000`; default tools add `find` and `grep`. |
| In-process hint | `.pi/project.json` (consumed by extensions) | `inProcessHint` names `TestClient` and `follow_redirects=False`. Keep the guidance without the extension. |
| Deterministic extensions are not Easy | `pi-extension.md`; `.pi/settings.json` | 10 extensions implement plan approval, frozen commands, review, branch, and server controls. These are prior art for Medium or later. |

### AgentClinic

| Idea | Source | Evidence |
| --- | --- | --- |
| Quiet pytest configuration | `starter/pyproject.toml` | Same pytest settings as AI Dev Workshop: `testpaths`, `addopts = "-q --tb=short"`, `verbosity_assertions = 0`, and deprecation filters. This is the example of configuration reducing test output and context. |
| Lean arm settings | `pi/arms/noext.json`; `pi/arms/ext.json` | No-extension arm disables MCP, code mode, and tool search; adds `find` and `grep`; keeps compaction at 8,000 recent tokens; sets HTTP idle timeout to 900 s. |
| Explicit skill isolation | `docs/decisions.md` | Use `--no-skills` plus explicit skill directories; avoid host skills that leak into runs. |
| Completion follow-ups | `docs/decisions.md` | Skip-questions once; `Continue.` up to three times after an empty reply; one `Continue.` after a refused finish. |
| Model and context settings | `docs/decisions.md` | Thinking level, max tokens, compaction reserve, HTTP idle timeout, stage timeout, model check before every prompt. |
| Project rules in `AGENTS.md` | `starter/AGENTS.md` | Same in-process test and finish rules as AI Dev Workshop. |

## Proposed Easy lessons

Each lesson is one bounded experiment with a fixed case, no extensions, and a
measured delta against the plain control. Each trial or experiment gets its own
writeup in [docs/lessons](../lessons/README.md), following the Mellum Worker
lesson shape.

### First experiments

| Lesson writeup | Change | Mechanism | Source and evidence | Measure |
| --- | --- | --- | --- | --- |
| [LPE1 Project facts and test command](../lessons/easy/lpe1-project-facts.md) | Add a short `## AgentClinic` facts section in `AGENTS.md`: test command, uv command, no server, no new dependencies, no weakening tests. | Persuasion/context | Mellum project facts: 1/12 to 9/12; requests 50 to 26. | Pass count, request count, wrong test command, wall, tokens. |
| [LPE2 Name the layout](../lessons/easy/lpe2-name-layout.md) | Point the model to the spec's own layout and exact paths. | Persuasion | Mellum E1: 0/3 to 2/3. | Pass count, out-of-layout files, turns. |
| [LPE3 Developer frame](../lessons/easy/lpe3-developer-frame.md) | Prepend the meticulous Python developer role. | Persuasion | Mellum E2: 2/3 to 3/3 screen; n=6 4/6. | Pass count, checks, turns. |
| [LPE4 Verify the whole spec](../lessons/easy/lpe4-verify-spec.md) | Require every spec requirement and a real test run before completion. | Persuasion | Mellum E3: 5/6 to 6/6; worker v5 rung 5: 0/3 to 3/3. | Pass count, failed checks, test commands, turns. |
| [LPE5 Quiet pytest output](../lessons/easy/lpe5-quiet-pytest.md) | Set `testpaths`, `addopts = "-q --tb=short"`, `verbosity_assertions = 0`, and warning filters in `pyproject.toml`. | Configuration | AgentClinic and AI Dev Workshop starter pyproject. | Tool output bytes, tokens, compactions, tool errors, wall. |
| [LPE6 Lean discovery and tools](../lessons/easy/lpe6-lean-discovery-tools.md) | Disable skills, context discovery, MCP, code mode, tool search, and prompt templates; expose the simple file and shell tools. | Configuration | Mellum worker profile; AgentClinic no-extension arm. | System prompt size, input tokens, tool errors, turns. |

### Later Easy candidates

| Lesson writeup | Change | Mechanism | Source |
| --- | --- | --- | --- |
| [LPE7 Short prompt from the spec](../lessons/easy/lpe7-short-prompt.md) | Use a short task line that points to the spec instead of repeating the full roadmap in the prompt; compare with a replaced, short system prompt. | Persuasion/configuration | Mellum one-line prompt and 643-character worker prompt; measured prompt-size and prefill reduction. |
| [LPE8 Scope fence and in-process checks](../lessons/easy/lpe8-scope-in-process.md) | State the current phase only; remove later-phase scope and test-writer notes; require in-process `TestClient` checks and `follow_redirects=False`; forbid live servers. | Persuasion/context | AI Dev Workshop and AgentClinic `AGENTS.md`; Phase 2 repair. |
| [LPE9 No-bend project facts](../lessons/easy/lpe9-no-bend.md) | Add plain `Do not:` bullets: no new dependencies, no `__init__.py`, `conftest.py`, `pytest.ini`, or `setup.cfg`; keep existing tests. | Persuasion/context | Mellum `bent-project` pattern and facts section. |
| [LPE10 Recent-context compaction](../lessons/easy/lpe10-recent-context.md) | Set `keepRecentTokens` to 8,000 and compare with the default. | Configuration | AI Dev Workshop and AgentClinic settings; Bonsai reserve notes. |
| [LPE11 Model and sampling profile](../lessons/easy/lpe11-model-profile.md) | Pin context window, max tokens, thinking level, sampling, and model identity checks. | Configuration | AgentClinic decisions; AI Dev Workshop model settings; Mellum recipe. |
| [LPE12 Completion follow-up prompts](../lessons/easy/lpe12-completion-followups.md) | Add a capped `Continue.` after an empty reply or refused finish. | Persuasion/harness | AgentClinic decisions. |

## Not Easy lessons

- `guard/foreground-server`, `guard/no-live-server`, loop breakers, tool
  budgets, and acceptance gates need an extension or capability. Keep them for
  Medium and later.
- Guards are not evidence unless they fire. Record `guard_blocks` and
  `guard_replacements`; a zero count means the guard did not affect that run.
- A screen at n=3 is a lead. Mellum’s developer frame went from 2/3 to 3/3 and
  then read 4/6 at n=6. Repeat promising lessons with a fixed sample.

## Experiment shape

Each lesson uses one fixed workspace, one case hash, one agent and model profile,
and no declared extensions. Record the prompt and configuration identity.
Compare the lesson arm with the plain control on pass count, failed checks,
tool output, tokens, requests, turns, compactions, tool errors, and wall time.
