# LPE10 recent-context compaction results

- Date: 2026-12-28
- Lesson: [LPE10 Recent-context compaction](../lessons/easy/lpe10-recent-context.md)
- Preregistration:
  [LPE10 recent-context compaction preregistration](2026-12-28-lpe10-recent-context-preregistration.md)
- Status: exploratory screen completed. No winner declaration.
- Case: `agentclinic-workshop-01-complaints-board`, hash
  `b3d9f11260efe1b354a1a327a6a46ba4d38b3eacc02b96e77bdb93c12cd76372`
  for both arms
- Fresh raw root:
  `localpowers-evidence/lpe10-recent-context-n2-2026-12-28` from
  `~/projects/satyrn`
- Manifest:
  `localpowers-evidence/lpe10-recent-context-n2-2026-12-28.manifest.jsonl`,
  SHA-256
  `6fd9138d13b74a77845bbc836b2a6026cbe14e84e284e61509b78b92180f0d04`,
  12,537 files

The counted sample has two fresh control trials and two fresh treatment
trials. Both arms completed the fixed order. One treatment trial was
mechanically invalid with `agent_failed` at the 200-turn request limit, and it
stayed in the sample.

## Configuration identities

Both arms used the base case and the Phase 2 A0 v2 agent policy:
`--no-context-files`, `--no-skills`, and `--remediations none`. The case
content does not change, so the case hash is the same in both arms. The
control arm used the default compaction tail budget of
`min(20480 // 10, 50000) = 2048` tokens. The treatment arm added
`--compaction-keep-recent-tokens 8000`.

The support change is in Satyrn Agent `e9f2017` and Satyrn Evals `4a9f507`.
Satyrn Evals accepts `satyrn-evals run --compaction-keep-recent-tokens N` for
Satyrn Agent only. Pi rejects the option. Satyrn Agent replaces the default
`LLMCompaction` owner with a `RecentContextCompaction` owner that keeps the
pinned ds4-py trigger, summary, commit, and failure behavior and changes only
the retained tail budget. The default command and runtime event for existing
arms do not change. The Satyrn Agent package pin remains public ds4-py
`fb813a8`. The experiment branch `experiment/lpe10-recent-context` points at
`4a9f50763273211851da8dd00557ec5c2d482c71` and has no case commit.

| Item | Value |
| --- | --- |
| Model | `satyrn-local/ternary-bonsai-2-9b` |
| Context window | `20480` tokens |
| Maximum output tokens | `4096` |
| Model profile SHA-256 | `dbd52e6e4bdad767caa4ed56f5ace629c3f12b6488c13b6ee352fc1ea93957c5` |
| Host profile SHA-256 | `656b661bdcc38ecd35f992c421f525441600128b733ea1da933ebca4bde0345a` |
| Satyrn Evals harness | `4a9f50763273211851da8dd00557ec5c2d482c71` |
| Satyrn Agent | `e9f2017e9a32b8563db0d3df9b3927c5322376d6` |
| ds4-py | `45170e2523988d61b88c4677aa1aea5a7a21c702` |
| Control command SHA-256 | `7b61b651efd7f1e6255429c731aa88c63f3cc89d8303c0a5589d7748b95d0c88` |
| Treatment command SHA-256 | `027ee451bd411dda5277a00c2608111a0d2032e23642d81e6da550fdd0d8726a` |
| Inputs SHA-256 | `a435333852720e1d3de3f2b07ac491fdf14e23b9c0e6fa0204e375a8723543dc` |
| Control effective SHA-256 | `c396b9910f0bbd052a98e825d4122d18e3c697367e773b07ec7f84bc00e243ea` |
| Treatment effective SHA-256 | `07793072765a945bca95c9ba398198fb6e1f001071ce5203addcbf02b627bbf8` |

## Configuration verification

The model-free command check and all four trials confirmed the configuration:

- Each treatment `agent-config.json` records `compaction_keep_recent_tokens`
  as `8000`. The control `agent-config.json` has no such field.
- Each treatment `configuration_effective` event records
  `compaction_keep_recent_tokens: 8000`. Each control event omits the field.
- Each treatment trial registers `recent_context_compaction` in place of
  `LLMCompaction`. Each control trial keeps `LLMCompaction`. Both arms have 11
  capability registrations per trial.
- All four trial instructions match the base case instruction. Both arms keep
  automatic context and skill discovery disabled. No extension, guard,
  acceptance gate, or workflow hook is loaded.
- No guard block, guard replacement, or timeout replacement fired.

## Fixed sample

The four trials ran in the preregistered order. Completed compactions count
`compacted` events. Compaction attempts count `before_compact` events; a
`compaction_finished` event with `outcome: noop` means the attempt planned no
cut. The record `metrics.compactions.count` counts completed compactions.

| Order | Arm | Run | Outcome | Mechanical | Checks | Turns | Tool calls | Tool errors | Tokens in | Tokens out | Tokens | Completed compactions | Attempts (noop) | Wall |
| ---: | --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | LPE10 control | `pydantic-evals-20261228T125806Z-e058ad` | failed | valid | 11/13 | 57 | 56 | 3 | 17,724 | 10,674 | 28,398 | 2 | 2 (0) | 257.2s |
| 2 | LPE10 recent-8000 | `pydantic-evals-20261228T130225Z-ce0339` | failed | valid | 8/13 | 24 | 23 | 0 | 6,729 | 3,552 | 10,281 | 0 | 0 (0) | 93.2s |
| 3 | LPE10 recent-8000 | `pydantic-evals-20261228T130359Z-66a082` | agent_failed | invalid | 0/13 | 200 | 200 | 2 | 28,133 | 38,247 | 66,380 | 7 | 27 (20) | 1009.4s |
| 4 | LPE10 control | `pydantic-evals-20261228T132050Z-1d146c` | failed | valid | 8/13 | 37 | 36 | 1 | 8,693 | 4,701 | 13,394 | 0 | 0 (0) | 89.5s |

## Arm summary

The medians include all counted trials, including the invalid treatment trial.

| Arm | Trials | Valid | Invalid | Passed | Valid checks | All-trial checks | Turns median | Input tokens median | Output tokens median | Tokens median | Wall median | Tool errors | Completed compactions | Capability registrations |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| LPE10 control | 2 | 2 | 0 | 0 | 19/26 (73.1%) | 19/26 (73.1%) | 47.0 | 13,208.5 | 7,687.5 | 20,896.0 | 173.4s | 4 | 2 | 11 |
| LPE10 recent-8000 | 2 | 1 | 1 | 0 | 8/13 (61.5%) | 8/26 (30.8%) | 112.0 | 17,431.0 | 20,899.5 | 38,330.5 | 551.3s | 2 | 7 | 11 |

Both arms passed 0 of 2 trials. The treatment arm had one invalid trial and
passed fewer valid checks. The control arm created no out-of-layout file; the
treatment invalid trial created `__init__.py`.

## Compaction and requirement measures

The control trial 1 compacted twice: a `tool_result` compaction changed
15,358 to 4,784 tokens and generated a 334-token summary; a `threshold`
compaction changed 18,868 to 4,950 tokens and generated a 333-token summary.
The treatment trial 3 completed seven `threshold` compactions. The first
changed 18,594 to 11,219 tokens; the other six changed 18,327 to 18,406 tokens
to 10,668 to 10,749 tokens. The other 20 threshold attempts returned `noop`.
The treatment arm kept roughly 6,000 more tokens after compaction than the
control trial.

The summary text check decodes the ordered `SummaryToken` `text_bytes` values
and tests eight task requirements: `/complaints`, `Complaint`, positional
constructor, timezone-aware timestamp, module-level seeded list, the exact
"Scope creep never ends." seed, card fields, and shared layout/home page.

| Order | Arm | Completed | Attempts (noop) | New token range | Summary bytes | Summary omissions |
| ---: | --- | ---: | ---: | --- | --- | --- |
| 1 | LPE10 control | 2 | 2 (0) | 4,784–4,950 | 1,277–1,336 | `seeded_list`, `card_fields`, `shared_layout_home` |
| 2 | LPE10 recent-8000 | 0 | 0 (0) | n/a | n/a | n/a |
| 3 | LPE10 recent-8000 | 7 | 27 (20) | 10,668–11,219 | 1,501–1,604 | none |
| 4 | LPE10 control | 0 | 0 (0) | n/a | n/a | n/a |

The control trial 1 summaries kept the route, model, positional constructor,
timezone timestamp, and scope-creep seed, but omitted the exact
`models.complaints` list name, the card field details, and the shared-layout
details. Every treatment trial 3 summary named all eight requirement probes.
No compaction summary dropped the `/complaints` route, `Complaint` model,
positional constructor, timezone timestamp, or scope-creep seed.

Task requirements still failed in the final workspace. Control trial 1 failed
the positional constructor and timezone timestamp checks after two
compactions, although both summaries named those requirements. Treatment trial
3 failed all 13 checks and wrote `models.complaints = [...]` inside
`models.py`, which raised a name error and lost the working module-level list.
The summaries named the requirements while the model repeatedly rewrote a
broken file. The evidence shows summary omission in the control summaries but
does not show that a summary omission caused a final check failure in either
arm.

## Failure patterns

- Trial 1 (control, 11/13): the model used a Pydantic `BaseModel` with
  `__post_init__` and a timestamp property. It failed the positional
  constructor and timezone timestamp checks. The two compactions named those
  requirements.
- Trial 2 (treatment, 8/13): no compaction occurred. The model used a Pydantic
  `BaseModel` with a default `None` timestamp and did not pass the complaints
  list to the template. The positional, timestamp, card, and scope-creep seed
  checks failed.
- Trial 3 (treatment, invalid): the model looped to the 200-turn request
  limit. It wrote `models.complaints` inside `models.py`, added
  `__init__.py`, and repeatedly rewrote `models.py`. Seven compactions
  completed and 20 attempts returned `noop`. All 13 checks failed because the
  app could not import the broken model. This is a model loop, not a harness
  fault.
- Trial 4 (control, 8/13): no compaction occurred. The template read
  `models.complaints` while the route passed no list. The route, heading,
  shared layout, card, and card-field checks failed.

## Harness findings

No harness problem occurred in the counted trials. All four trials completed
with no error block and complete sandbox cleanup. All four instructions match
the base case instruction. The treatment option reached all commands,
`agent-config.json`, runtime events, capability lists, and public records as
specified. Trial 3 reached the configured `--request-limit 200` and stopped
with `agent_failed`; it is mechanically invalid because the agent did not
finish.

## Limits

The sample is two trials per arm on one case and one model profile at a
20,480-token context window. The result is an exploratory screen, not a rate
estimate. The invalid trial stays in the sample. The screen does not declare a
winner.

This experiment changes one configuration factor: the recent-context tail
budget. It runs Satyrn Agent only; it does not run Pi. The treatment tail of
8,000 tokens is a large part of the 20,480-token window. It raised the
post-compaction token count, produced many `noop` compaction attempts, and
coincided with a 200-turn loop in one trial. The sample cannot separate the
window effect from the model's loop behavior. The tool allowlist, discovery
policy, model, prompt, workspace, grader, and host stay identical to the base
case.

The local host supplied the model, so the cloud cost is zero. The four trials
took 1,449.4 seconds of trial wall time in total.

## Integration and records

- The two fresh control entries are in `scorecards/entries/` with arm label
  `LPE10 control` and run ids
  `pydantic-evals-20261228T125806Z-e058ad` and
  `pydantic-evals-20261228T132050Z-1d146c`.
- The two fresh treatment entries are in `scorecards/entries/` with arm label
  `LPE10 recent-8000` and run ids
  `pydantic-evals-20261228T130225Z-ce0339` and
  `pydantic-evals-20261228T130359Z-66a082`.
- The rendered page is [docs/scorecard.md](../scorecard.md).
- The support commits are Satyrn Agent `e9f2017` and Satyrn Evals `4a9f507`.
  The lesson has no case commit. The experiment branch
  `experiment/lpe10-recent-context` points at the Satyrn Evals harness commit.
- Raw evidence stays outside Git under the fresh root named above. The fresh
  manifest is complete at 12,537 files.

## Interpretation

The pass-rate signal is null. Both arms passed 0 of 2 trials. The treatment arm
passed 8/13 valid checks against 19/26 for the control arm, and its one invalid
trial has an all-trial check rate of 8/26 against 19/26. The treatment arm had
higher medians for turns, tokens, and wall time, and more completed compactions.

The compaction configuration worked as specified. The treatment summaries kept
all eight requirement probes; the control summaries omitted three detail
probes. The larger window also kept more recent tokens, produced 20 `noop`
compaction attempts in one trial, and one treatment trial reached the request
limit. The failure pattern limits the lesson: the model still failed the
positional constructor, timezone timestamp, template context wiring, and
module list checks, and one trial looped on a broken `models.py` rewrite.

A later combined Easy collection must watch the compaction window against the
context window. A large retained tail can reduce summary detail loss but leave
less room for threshold recovery and can increase compaction attempts and
tokens. It must also watch the recurring model contract and template wiring
failures and the 200-turn request limit.
