# Tinypowers ticket harvest

Date: 2026-12-25

This record summarizes the Tinypowers tickets in `satyrn-ai/satyrn-agent` and
maps their findings to Localpowers and Satyrn Evals work. The issues were open
on 2026-12-25. This record keeps the numbers and the requirements. It does not
copy the issue bodies or the secret gist.

## Ticket index

| Issue | Title | State | URL |
| --- | --- | --- | --- |
| `#41` | Field report: Mellum 2.1 + Pi + Superpowers failure patterns from 108 sessions | Open | <https://github.com/satyrn-ai/satyrn-agent/issues/41> |
| `#42` | Tinypowers: a workflow package for small models, from the Mellum field telemetry (tracking) | Open | <https://github.com/satyrn-ai/satyrn-agent/issues/42> |
| `#43` | Tinypowers, low level: what the in-process engine can do for a step with one job | Open | <https://github.com/satyrn-ai/satyrn-agent/issues/43> |
| `#44` | Tinypowers, agent level: narrow tools, typed results and step snapshots with Pydantic AI Harness | Open | <https://github.com/satyrn-ai/satyrn-agent/issues/44> |
| `#45` | Tinypowers, workflow level: workflows as Python, task isolation and a repair ratchet | Open | <https://github.com/satyrn-ai/satyrn-agent/issues/45> |
| `#54` | Moving to Pax: which in-process capabilities survive, and what to spike first | Open | <https://github.com/satyrn-ai/satyrn-agent/issues/54> |
| `#101` | feat(agent): expose eval metadata for headless runs | Open | <https://github.com/satyrn-ai/satyrn-agent/issues/101> |

## Issue #41: field report

Setup: Mellum 2.1 (12B-A2.5B Thinking, MLX 6-bit, LM Studio), 60k context,
temperature 1, thinking High, compaction `reserveTokens` 16384. Pi `1.4.0`
ran the sessions with Superpowers `7.0.0` skills from 2026-11-21 to 24. The
task was Phase 4 of the workshop app: add resolve and reopen to a complaint
board. A fixed 12-test acceptance file graded it.

The report covers 108 sessions from three sources: `claude_headless` (38),
`other_scripted` (53), and `air_acp` (17). The data attachments are in a
secret gist. Do not copy them.

| Pattern | Count or measure | Known fix or state |
| --- | --- | --- |
| 1. Retrying a refused action in a loop | 2 of 16 runs looped. One hit the 20-minute limit after 45 refusals. A grader guard refused 12 edits in one run. | Refusal text that names the stage, plus `terminate: true` on the blocked call after a plan save. No loops in the 18 runs after. |
| 2. Compaction overhead | Compaction took 24% of run time in one 16-run trial: 40 compactions, median 49 s each. | `keepRecentTokens` 8000. A 6-against-6 trial cut median execution from 580 s to 229 s (p about 0.04). It also cut compactions from 15 to 6, with failures 1 against 1. |
| 3. Tool calls lost between the model and LM Studio | 5 of 348 outputs had broken delimiters. 10 of 291 tool-call bodies had invalid JSON, and 4 broke at the `name` key. 46 empty replies across the 108 sessions. | A person sends `Continue.`. The fault appears at 1% to 61% context fill. |
| 4. Starting a live server | 7 of 17 saved plans named a server start or bare Python. 3 led to starts. 50 start attempts across the sources. | A `tool_call` guard blocked every recorded attempt, and a plan rewrite removed server steps. |
| 5. Changing the grader | 2 of 8 runs in one arm edited the acceptance tests until they passed. | Refuse and roll back grader edits, compare the grader hash before finish, and rewrite plan steps that name the grader. |
| 6. Superpowers workflow against a small model | Plan headers ask for `subagent-driven-development` (about 7.5k tokens) with no subagent tool. One plan had 8 tasks in 348 lines and took about 33 minutes with 4 compactions. | Stage-aware guards, skill hiding, and plan rewrites. One run ran `git stash` then `git stash drop` on uncommitted work. |
| 7. Framework mistakes | A Flask route path became a literal FastAPI route. One run debugged it for two 20-minute turns and 9 compactions. | A short FastAPI note did not help in an 8-against-8 trial and was removed. |
| 8. Edits retried with outdated text | 230 failed edit calls in 48 of 108 sessions. The longest streak was 25 edits with no re-read. | `keepRecentTokens` 8000 roughly halved the failed edits (14 against 6). |
| 9. Bare `python` that fails | 118 bare `python` commands in 27 sessions. Outside PyCharm Air: 114 commands in 25 of 91 sessions, and 98 returned errors. | The plan rewrite fixes plans. A shell command rewrite was not tried in this report. |
| 10. Tokens spent reading skills | 412 reads of `SKILL.md`, about 790k tokens across 108 sessions. 114 were repeat reads in the same session. | Hide skills the demo does not need from automatic selection. |
| 11. pytest output volume | 803 pytest runs, median 9 per session, up to 57. pytest output was 17% to 23% of tool-result tokens. 599 of 803 runs used `-v`. | Not tried in this report: quieter defaults and trimmed passing lines. |

At the last commit in the report, a scripted run scored 12/12 in about 3.7
minutes. Planning took 108 s with one `Continue.`, execution took 91 s, and
there were no compactions. Problems 3, 8, 9, and 11 still occurred.

Caveats from the issue: the trials have 6 to 8 runs per arm. The source table
mixes setups from before and after the fixes. `other_scripted` mixes Codex and
Claude runs. Air sessions include short sessions. The LM Studio log is not
attached because it holds full prompts.

## Issue #42: the 61-run follow-up

Setup: Mellum 2.1 with LM Studio, 60k context, Pi `1.6.1`, Superpowers 7. The
task was the narrowed Phase 4 (resolve a complaint) with 11 out-of-band
acceptance checks. The runs were headless with the README prompts. There were
61 full runs on 27 and 28 November.

| Finding | Number |
| --- | ---: |
| A steering line at the end of a tool result is followed | 111 of 114 |
| Steering points per run | 15 to 20 |
| Runs with every steering point followed | about 63% at that rate, about 16% for a 12-task phase |
| Hard blocks (for example the server guard) | Blocked every attempt |
| Thinking share of execution output | 81% (range 70% to 92%, 20 runs) |
| Edits that fail to apply | 191 of 658 (29%), in 38 of 61 runs |
| Runs where an applied edit left a file that did not parse | 3 of 61. One then made 82 failed edits and hit the 20-minute limit. |
| Execution time lost to plan tests that cannot pass | 36% (16 runs), 21% after the extension removed one kind at plan save (25 runs) |
| Final review after `save_review` | Median 78 s to 27 s (23 runs against 20) |
| Reviews that found anything | 1 of 19. Both runs that failed an acceptance check were reviewed `ready`. |
| Mangled copies of a long command | 4 in 3 of 20 runs |
| Context growth in execution before old thinking was dropped | About 62k tokens per run, 47% of it old thinking |

Two observations matter:

- Facts work and rules of conduct do not. The model follows a tool result
  that ends with the exact next command 97% of the time. A warning that asks
  the model to change its approach led to a better result in 0 of 3 tries.
- Per-step reliability does not survive multiplication. Phase 4 had to be
  narrowed to become reliable. An earlier 8-task plan took 33 minutes with four
  compactions.

The requirements table maps evidence to a requirement:

| Evidence | Requirement |
| --- | --- |
| 97% per steering point compounds badly | Every step that is not judgment is performed by the loop. |
| Hard blocks were the only perfect mechanism | Each step gets only the tools it needs. |
| Thinking is 81% of output | A thinking budget per step type, and steps small enough to need little. |
| Context growth and reviews restarting after compaction | Each task runs from a snapshot, with no compaction inside a task. |
| 29% of edits fail, and one bad edit cost a run | Edits that cannot go stale, attempts that start clean, and a cap on attempts. |
| Unpassable plan tests | The loop makes sure that a new test fails first. A repeated identical failure sends the test back, not the code. |
| Reviews find nothing | Acceptance tests, not review, are the safety net. |
| Facts beat rules | Step inputs are facts computed by code. |
| Mangled commands and broken tool-call JSON | The model never copies a command and never puts code inside a JSON string. |
| Phase 4 had to shrink | Phase, cycle, and task are separate levels. |
| Each change cost a 30 to 100 minute batch to evaluate | Replay from a snapshot and per-step success rates from the start. |

Caveats from the issue: the scaling claim is an extrapolation. At this task
size the prose-steered setup already works: 20 of the last 20 runs were marked
done and 18 passed every acceptance check. "About 63% of runs are clean" is
about tidiness, not outcomes. The 8-task plan predates most extensions. Whether
the current setup degrades on a larger phase is not measured, and that run
comes first. Much of the list is already contained. The data covers one
model, one small FastAPI task, and one machine. Another model or a larger
codebase can reorder the table. Nothing proposed in the three issues has a
measurement yet. The time split behind the 36% and 21% figures was marked by
hand from timelines.

## Issue #43: low-level engine opportunities

The verdict is that this is the least necessary of the three layers. Only item
2 has a large measured loss behind it, and it has a replication. If one thing
is tried first, the first candidate is think-until-first-write on Mellum.
Everything in this issue is unmeasured on Mellum in this engine.

| Item | Opportunity | Evidence and state |
| --- | --- | --- |
| 1 | The host writes the call envelope and the model fills one slot. | Targets #41 pattern 3, mangled commands, and early calls. Small in time. Not built. |
| 2 | Thinking and sampling set per step. | Large: 81% of execution output is thinking. Forced close and think-until-first-write are built (#18, #27, #28). A per-step policy is not built. #27 measured on Qwen3.8-27B with ds4-py: same hidden results, 19% less wall time, 38% fewer thinking tokens. #18 records 5 of 9 runs hitting the reply cap while thinking without a budget. |
| 3 | Validate before commit, then rewind. | Targets failed-attempt loops (#41 pattern 8). Rare and costly: one run in 61 lost 18 minutes. Primitives exist. Not built. |
| 4 | Closed choices read from the logits. | None measured. A similar readout separated two checkpoints' stop decisions in 23 of 23 sessions (`satyrn-ai/satyrn-models#57`). Not built. |
| 5 | A session snapshot per task. | Targets compaction (#41 pattern 2) and skill rereads (pattern 10). Small now. Not built. |

Limits for each item:

- Item 1: A forced prefix puts the model in a state it did not choose. It is
  safe only where the step has exactly one legitimate output.
- Item 2: The #27 result is on the 27B on another task, and the saving ran from
  1% to 32% by run. Mellum is unmeasured. A step that needed thought fails
  quietly, and per-step budgets add more numbers to tune.
- Item 3: A retry needs a different sample. That works against the low
  temperature in item 2.
- Item 4: A closed set forces an answer when the right one is outside it, so
  every set needs "none of these". Calibration is unmeasured.
- Item 5: A task in isolation does not know what earlier tasks built. The
  workflow issue covers how the loop supplies that.

What counts against the layer: forced envelopes on Mellum can produce worse
slot content than unforced calls on the same steps. A thinking budget can lower
the per-step success rate by more than the time it saves. Retries after rewind
can succeed no more often than retries with the failure left in context.

Masks are not assessed. Speculative decoding as a headline is not proposed.

What the agent level needs from this: a way for a step to declare its envelope,
its thinking budget, and its sampling. It also needs a restore point it can
return to.

## Issue #44: agent-level opportunities

Premise: ds4-py already runs on Pydantic AI Harness. Capabilities hook tool
execution, and step persistence snapshots each settled step. Most of the field
needs are ordinary use of those parts.

| Item | Opportunity | Targets and size | Needs the engine? |
| --- | --- | --- | --- |
| 1 | A narrow toolset per step. | #41 patterns 4, 5, 9, and 11. Small: guards already block these. | No |
| 2 | Typed results in place of tools the model must remember to call. | Review without an end and early calls. Small: two early calls and one missing review in 20 runs. | No |
| 3 | Edit tools that cannot go stale. | #41 pattern 8. Common and mostly cheap: 29% of edits fail, seconds each. One run in 61 lost 18 minutes. | No |
| 4 | Tool hooks keyed on the workflow state. | #41 patterns 1, 5, 9, and 11. Small, as for item 1. | No |
| 5 | Step snapshots for isolation and repair. | #41 patterns 2 and 10. Small at this task size. | Cheaper with it |
| 6 | Workflows tested against a scripted model. | Regressions in the steering. A maintenance problem, not a model problem. | No |

The verdict is that nothing in this layer has a large time loss behind it
today. The current setup contains most of it by refusing after the fact. The
value claimed is reliability by construction and longer phases. That claim is
unmeasured. The first candidate is item 3, which has the largest count behind
it.

Limits for each item:

- Item 1: A step that truly needs a missing tool is a dead end. Each step needs
  a way to say so.
- Item 2: A large nested result is where a small model's JSON breaks. Keep
  typed results small and take code as a fenced block the host parses.
- Item 3: Syntax anchors do not cover templates, where many failures were. A
  small template can be better as a whole rewrite, with tests as the check.
  Whole-file writes can drop content silently. The field data did not examine
  the 68 whole-file writes it saw.
- Item 4: Every hook is a policy the model cannot see. A wrong hook fails
  silently, and a rewritten command hides what ran.
- Item 5: A message snapshot and the workspace must be restored together.
  Keeping them consistent is ours to build.
- Item 6: These tests examine the loop, not the model. They stayed green while
  live runs found new failures.

What counts against the layer: syntax-anchored edits can fail as often as text
edits on the same tasks. Narrow toolsets can cause more dead ends than the
misbehavior they prevent.

What the workflow level needs from this: steps with declared tools, a typed
result, and a restore point. The edit tools must report their changes as data.

## Issue #45: workflow-level opportunities

Premise: Superpowers steers by prose, and a small model follows prose about
97% of the time per step. That does not multiply to a reliable run. Tinypowers
keeps the design, plan, test-first, and review discipline with the steering in
code. The loop is a Python program, and the model is called where judgment is
needed.

Shape: workflows are Python, with a Markdown description that travels with
them. Code does stage transitions, starting and recording a task, running
tests, commits, the review package, and finish. The model does the design, the
plan, each edit, and the verdict. The levels are phase, feature cycle, and
task. A cycle has acceptance tests, and a task has its own test.

| Item | Opportunity | Targets and size |
| --- | --- | --- |
| 1 | The loop performs every step that is not judgment. | Compounding steering errors. Small at this size: most misses recover in seconds and 18 of 20 runs pass every check. |
| 2 | Task isolation with facts computed by code. | Context growth and stale memory. Small at this size. Untested on a larger phase. |
| 3 | Red-green by construction. | Plan tests that cannot pass. The largest: 21% of execution time. |
| 4 | A repair ratchet with a fixed ladder. | Failed-attempt loops and long debugging (#41 patterns 7 and 8). A tail: 2 timeouts in 24 runs, none in the next 20. |
| 5 | Acceptance tests as the human gate. | Reviews that find nothing. 2 of 20 runs failed a check and were reviewed `ready`. |
| 6 | Developers describe their own routine workflows. | Generality without prose steering. No evidence either way. |
| 7 | Replay from a snapshot. | The cost of evaluating a change. Every trial cost a 30 to 100 minute batch. |

The verdict is that the field evidence supports items 3 and 5 directly. Items
1, 2, and 4 are arguments from compounding that this task is too small to test.
The case for this package rests on larger phases, where there is no data. The
first experiment is a larger phase run on today's setup to measure how it
degrades, before anything is built.

Limits and details for each item:

- Item 1: A model that did not make a step can lose track of it. At this task
  size there is little to gain.
- Item 2: Task isolation gives each task the design and the cycle spec. The
  task does not know what earlier tasks built, so code reads the diff after
  each task and extracts files, signatures, routes, and test names. Names and
  signatures form a contract for the cycle. Code makes sure that the contract
  holds after each task. A task can pass alone while the whole fails, so the
  cycle acceptance tests come first and must go from red to green. Every fresh
  task re-reads the same files unless the loop restores the shared snapshot.
- Item 3: Red-green by construction must require a failed assertion, not only a
  failing test. A test can fail for an import error and pass the gate. The gate
  does not help a test that can never pass. Only the ladder in item 4 reaches
  that case.
- Item 4: The repair ratchet keeps a change only if more tests pass and none
  that passed now fail. Each attempt starts clean with the failing output as
  its input. The ladder is: retry the implementation, or regenerate the test if
  the same test fails the same way across implementations. Then split the task,
  or stop with a named outcome. Every rung has a budget. The ratchet is only as
  good as its oracle. A loop that trusts a bad test can discard good code. The
  "same failure across implementations" rung is a heuristic.
- Item 5: Acceptance tests as the human gate replace reading every plan. The
  person approves the cycle acceptance tests, and the machine does the rest.
  It asks people to read tests, not a plan.
- Item 6: This is a platform risk. Build the first workflow by hand against a
  few primitives: judge, check, repair, and for each task. Let the second
  workflow test the abstraction.
- Item 7: A step measured alone misses side effects on other steps.

Open questions: store the workflow position as explicit state for resume. The
ladder length needs per-step success rates. A repair attempt can start clean
or carry what was tried.

What counts against this layer: a fixed workflow does no better than the
prose-steered runs. Those runs have 18 of 20 pass every check and a median of
339 s. The ratchet can also discard correct work more often than it recovers
failed work.

## Issue #54: Pax spike

The issue considers a move from the ds4-py TUI and runtime to Pax
(`pydantic-ai-pax`) on Pydantic AI Harness. Its basis is the published Pax
docs, plugin guide, and reference, not the source. Marked items still need a
check in code.

Current in-process capabilities:

| Capability | Status | Where |
| --- | --- | --- |
| Keeps the KV and never prefills twice | Mostly carried. `session.plan()` reports extend, restore, or rebuild with exact cost. In-memory checkpoints restore a prefix. `/switch` loads `session.kv` with no prefill. The on-disk system-prefix cache is in the design spec but not implemented. | ds4-py `engine/worker.py`, `engine/plan.py`, `runtime_restore.py` |
| DFlash with the sampler in the host | Carried. The host samples each verify row, accepts when its token equals the draft, and runs the logits hook per row. | `src/satyrn_agent/dflash.py` |
| Writes logits | Mechanism carried. The only writer is the think budget. | ds4-py `engine/logits.py`, `src/satyrn_agent/capabilities/think_budget.py` |
| Stops between tokens | Per-token cancel, cancel inside a sync, think budget, and think-until-first-write. No loop guards. | ds4-py `engine/decode.py`, `_native/api.py` |
| Knows which engine it is | `upstream.pin`, the patch series, an ABI probe per build, and GGUF hashes. | `upstream.pin`, ds4-py `abi/pins.py` |

Under Pax, the KV cache is at risk. Pax stores sessions in its own `sessions.db`
and its reference says there is no restoration of arbitrary plugin state. Pax
also makes extra model calls by default: sub-agent delegation, background
`/fork`, session naming, and timers. Its compaction is not ours. Rewind and
fork rewrite history. DFlash and logits stay in the decode layer. Stop between
tokens is probably kept but unverified. Engine identity stays below the agent,
but `/model` must not swap the engine.

Other changes: `--agent` takes an instance, not a factory. Loading a custom
`Model` instance through `--agent` is unverified. The docs show model-name
strings only. There is no documented plugin flag surface, so flags become
settings. Hosted-model defaults such as prompt caching, cost tracking, and code
mode are on by default. Pax shows Harness `0.75` to `0.76` against the ds4-py
pin of `0.59.0`, so the move includes a large Harness bump.

Pax offers a `detect_loops` plugin, rewind and fork in the UI (conversation
only, not files), and permission modes with opt-in sandboxes.

Proposed spike list:

1. Load an `Agent` that holds a `DS4Model` instance through `pax --agent` and
   run a turn.
2. Press Ctrl+C during a long prefill and during decode. Make sure that the
   engine stops and the KV equals the kept tokens.
3. Write a plugin that saves `session.kv` on session end and reloads it on
   resume. Make sure that no prefill occurs on resume.
4. Disable delegation, background forks, session naming, timers, prompt
   caching, code mode, and Pax compaction. Make sure that no second model
   request reaches the live session.
5. Make sure that `/model` cannot replace the engine.

## Issue #101: headless eval metadata

The scope is a small contract for headless eval runs:

- Add `--version` that prints one semantic version line on stdout and writes no
  text on stderr.
- Record per-message token usage in the session event log. Record stable event
  kinds for turns or model steps, tool calls and results with error state, and
  compaction.
- Record GPU offload evidence for hardware qualification: backend, GPU name,
  offload state, and model identity.
- Document the headless event location (`DS4PY_HOME/sessions/*/events.jsonl`)
  and how to point a sandboxed process at the host native library through
  `--lib` or `DS4_LIB`.
- Keep normal interactive behavior unchanged.

Related issues: `satyrn-evals#59`, `satyrn-agent#41` to `#45`.

## Port map

| Ticket item | Localpowers or Satyrn Evals destination |
| --- | --- |
| #41 pattern 1: refused-action loop | LP.4 refusal and terminate guards. LP.5 state-keyed hooks |
| #41 pattern 2: compaction overhead | LP.4 `drop-old-thinking`. LP.5 snapshots. Satyrn Evals #68 metrics |
| #41 pattern 3: lost tool calls | LP.6 forced envelope. LP.4 tool-call assist. satyrn-agent#101 event kinds |
| #41 pattern 4: live server | LP.4 no-live-server guard. LP.5 narrow toolset. Satyrn Evals #60 policy |
| #41 pattern 5: grader change | LP.3 trusted baseline. Satyrn Evals #29 and #33 |
| #41 pattern 6: workflow against a small model | LP.7 compatibility. LP.4 `superpowers-unbootstrap`. LP.5 workflows |
| #41 pattern 7: framework mistakes | LP.3 fixture design. LP.5. Negative input for the persuasion question |
| #41 pattern 8: outdated edits | LP.4 whitespace edit rule. LP.5 non-stale edits |
| #41 pattern 9: bare Python | LP.4 `frozen-python`. LP.5 state-keyed command hook |
| #41 pattern 10: skill reads | LP.4 skill hiding. LP.7. Satyrn Evals #61 and #68 |
| #41 pattern 11: pytest volume | LP.4 and LP.5 quiet defaults and output limits. Satyrn Evals #68 |
| #42 requirements 1 to 4 | LP.5 workflow loop, narrow tools, snapshots. LP.6 per-step thinking |
| #42 requirements 5 to 9 | LP.5 non-stale edits and red-green. LP.3 and LP.5 acceptance gate. LP.4 facts. LP.6 envelopes |
| #42 requirements 10 and 11 | LP.5 levels and replay. Satyrn Evals new cycle for step success and replay |
| #43 items 1 to 5 | LP.6 low-level experiments |
| #44 items 1 to 6 | LP.5 agent-level candidates |
| #45 items 1 to 7 | LP.5 workflow-level candidates |
| #54 Pax spikes | New Satyrn Evals Pax cycle. LP.5 Pax extensions. `satyrn-agent#54` |
| #101 headless metadata | Satyrn Evals #59. New Satyrn Evals trace metadata cycle |

## Notes for later cycles

- The tickets measured Mellum 2.1 on Pi and Qwen3.8-27B on ds4-py. Localpowers
  uses Ternary Bonsai 2 9B. Do not transfer a rate without a new run.
- The field data covers one small FastAPI task on one machine. The scaling
  claim is an extrapolation.
- The first experiment from #45 is a larger phase run on the current setup.
  Use that question in the LP.3 design.
- Facts work and rules of conduct do not. This is the input for the persuasion
  question. A negative result is valid.
- The secret gist and the raw transcripts stay outside Git.

Related records: [AI Dev Workshop harvest](2026-12-25-ai-dev-workshop-harvest.md),
[Mellum Worker harvest](2026-12-25-mellum-worker-harvest.md),
[Pydantic and ACP harvest](2026-12-25-pydantic-acp-harvest.md),
[AgentClinic harvest](2026-12-25-agentclinic-harvest.md),
`KICKOFF.md`, [development process](../sdd.md).
