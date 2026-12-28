# LPE Easy collection n=8 confirmation results

- Date: 2026-12-28
- Lesson: [LPE Easy collection](../lessons/easy/lpe-easy-collection.md)
- Preregistration:
  [LPE Easy collection n=8 confirmation preregistration](2026-12-28-lpe-easy-collection-n8-preregistration.md)
- Status: higher-n confirmation block completed. The n=4 pass-rate direction
  and cost direction repeated.
- Control case: `agentclinic-workshop-01-complaints-board`, hash
  `b3d9f11260efe1b354a1a327a6a46ba4d38b3eacc02b96e77bdb93c12cd76372`
- Collection case:
  `agentclinic-workshop-01-complaints-board-lpe-collection`, hash
  `4ea3d37a724319a927794a8db995d89fd3293738f165a5e12c84ac3c44bd6595`
- Fresh raw root: `localpowers-evidence/lpe-easy-collection-n8` from
  `~/projects/satyrn`, outside Git
- Manifest: `localpowers-evidence/lpe-easy-collection-n8.manifest.jsonl`,
  SHA-256
  `50bbc67997daf1ab04f51167faef1e13d4a62cbb832030c343f06af6011016cc`,
  50,092 files
- Analysis script and logs:
  `localpowers-evidence/lpe-easy-collection-n8-preflight/`, outside Git

The counted sample has eight fresh control trials and eight fresh collection
trials in the fixed counterbalanced order. All 16 slots wrote `result.json`.
No slot is `missing_record`. Thirteen slots are mechanically valid and three
slots are mechanically invalid. The invalid slots are one control trial and
two collection trials, all with `status: agent_failed` at the 200-request
limit. All three invalid trials stay in the fixed denominator of 8 and are not
replaced. All configuration tests pass on all 16 slots. No halt rule
triggered.

In this fixed n=8 confirmation block, collection had 6 valid passes and 8
all-record 13/13 scores out of 8 slots against control 2 and 2. The n=4
pass-rate direction repeated. The n=4 cost direction also repeated. This block
is an independent sample. It does not pool the n=4 trials or the historical
controls.

## Configuration identities

The block uses the exact n=4 treatment and plain Satyrn Agent policy:
`--no-context-files --no-skills`, `--remediations none`, the default tool set,
the default `LLMCompaction`, and no extension, guard, acceptance gate, or
workflow hook. Both arms left `--apply-model-profile`, `--tool-allowlist`,
`--compaction-keep-recent-tokens`, and `--completion-followups` off. The two
cases use byte-identical grader files, baseline files, workspace application
files, templates, and lockfile. Only the five declared case files differ.

| Item | Value |
| --- | --- |
| Model | `satyrn-local/ternary-bonsai-2-9b` (profile model id `ternary-bonsai-2-9b`) |
| Weights SHA-256 | `7a89ab48f5038c704480f60781f9b8d4035351f5f6beb7d11fad80001fde23f9` |
| Model profile SHA-256 | `dbd52e6e4bdad767caa4ed56f5ace629c3f12b6488c13b6ee352fc1ea93957c5` |
| Host profile SHA-256 | `656b661bdcc38ecd35f992c421f525441600128b733ea1da933ebca4bde0345a` |
| Actual runtime sampling on both arms | `temperature 0.7`, `top_p 0.8`, `top_k 20`, `min_p 0.0`, `presence_penalty 1.5`, thinking `off`, per-process RNG seed from time and PID |
| Satyrn Evals worktree | `integration/agentclinic-bonsai9b` at `79a6155a9d056ba4fb2c81fb751d36d63b553ada`, same commit as local branch `experiment/lpe-easy-collection` |
| Satyrn Agent | `d6a232c28d59459af926e81587d54fe96bb44e5b` |
| ds4-py worktree | `45170e2523988d61b88c4677aa1aea5a7a21c702` |
| Installed ds4-py in Satyrn Agent `.venv` | `0.1.0` from public pin `fb813a8`, without `compose_capabilities` |
| Localpowers preregistration commit | `f6dfcf4725ed2c74d3f005878699724e17736488` |
| `command_sha256` (both arms) | `7b61b651efd7f1e6255429c731aa88c63f3cc89d8303c0a5589d7748b95d0c88` |
| `inputs_sha256` (both arms) | `a435333852720e1d3de3f2b07ac491fdf14e23b9c0e6fa0204e375a8723543dc` |
| Control effective SHA-256 | `59ed48a9412a70a569b329ff9cc9b09ffb15e5294fe6e4e01248da54f893b896` |
| Collection effective SHA-256 | `27a3a2ee6ed314818c194459caa993b0851e46019b32515797f053b80c55a2ca` |
| Control instruction artifact SHA-256 | `61fe49eb593b4698560601e41459b71c40b08cf471f76deb620da31ae008f41f` |
| Collection instruction artifact SHA-256 | `faa42a8d0fe3063e0dfbd2192d23bf292ca3a9e066c2a527cdd7cf97d3e963d3` |

The `stack-commits-before-slot-1.json` and `stack-commits.json` files in the
raw root record the before and after states. Satyrn Evals, Satyrn Agent, and
ds4-py stayed at the same commits with clean status throughout the block.
Localpowers stayed at the preregistration commit during the block. No harness
source, agent source, case file, profile file, or `.venv` changed during the
block.

The installed ds4-py package has no `compose_capabilities` symbol and uses the
public `fb813a8` fallback path. Its `RECORD` SHA-256 is
`f25b248599a5f9874570887e4b33864e539aaa600cb3458f204d059fc1796043`.

Both arms pass all 25 per-slot configuration tests. Each slot records the
expected case, command, inputs, effective configuration, instruction artifact
hash, host profile, model profile, and 11 capability ids including
`LLMCompaction`. The runtime block is exactly
`{"remediations": "none", "context_files": false, "skills": false, "skill_paths": [], "extension_paths": []}`.
No slot records `model_profile`, `tool_allowlist`,
`compaction_keep_recent_tokens`, `completion_followups`, or a system prefix.
The `effective_sha256` model block still records the unapplied profile values
`temperature: 0.0` and `seed: 1` (H4). The command digest proves that the
`--seed`, `--temp`, `--top-p`, `--top-k`, `--tokens`, and
`--record-model-profile` flags are absent. The record does not claim that
`effective_sha256` proves the true runtime sampling values.

All 16 slots record `sandbox.cleanup.complete: true` and
`sandbox.cleanup.error: null`. All 16 slots have no `error` block and no error
stage. No H6 contradiction appears.

## Fixed sample

Slot scores are in the fixed order `C K K C K C C K C K K C C K K C`, where
`C` is control and `K` is collection. The request proxy is the count of
assistant `message_end` events in `agent.trace.jsonl`. It equals turns in all
16 trials.

| Slot | Arm | Run | Status | Mechanical | Checks | CLI exit | Turns | Tool calls | Tool errors | Tokens in | Tokens out | Tokens | Compactions | Requests proxy | Out-of-layout | Wall |
| ---: | --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | LPE collection control | `pydantic-evals-20261228T163727Z-0f2540` | failed | valid | 11/13 | 0 | 102 | 100 | 1 | 15,779 | 14,691 | 30,470 | 2 | 102 | 11 | 378.0s |
| 2 | LPE easy collection | `pydantic-evals-20261228T164354Z-549020` | passed | valid | 13/13 | 0 | 58 | 57 | 4 | 11,085 | 7,325 | 18,410 | 1 | 58 | 1 | 214.9s |
| 3 | LPE easy collection | `pydantic-evals-20261228T164730Z-562b52` | passed | valid | 13/13 | 0 | 38 | 37 | 0 | 5,346 | 4,674 | 10,020 | 0 | 38 | 0 | 112.3s |
| 4 | LPE collection control | `pydantic-evals-20261228T164924Z-fd5255` | passed | valid | 13/13 | 0 | 73 | 72 | 1 | 14,487 | 10,840 | 25,327 | 1 | 73 | 0 | 281.3s |
| 5 | LPE easy collection | `pydantic-evals-20261228T165408Z-746a28` | agent_failed | invalid | 13/13 | 1 | 200 | 200 | 0 | 31,294 | 18,959 | 50,253 | 3 | 200 | 0 | 549.9s |
| 6 | LPE collection control | `pydantic-evals-20261228T170320Z-f2cfa6` | passed | valid | 13/13 | 0 | 44 | 43 | 5 | 12,694 | 6,023 | 18,717 | 1 | 44 | 0 | 199.1s |
| 7 | LPE collection control | `pydantic-evals-20261228T170641Z-38e8c8` | failed | valid | 7/13 | 0 | 16 | 15 | 0 | 3,739 | 1,360 | 5,099 | 0 | 16 | 2 | 56.7s |
| 8 | LPE easy collection | `pydantic-evals-20261228T170740Z-4dcd3b` | agent_failed | invalid | 13/13 | 1 | 200 | 200 | 0 | 9,985 | 42,088 | 52,073 | 3 | 200 | 0 | 929.8s |
| 9 | LPE collection control | `pydantic-evals-20261228T172311Z-5760c5` | failed | valid | 11/13 | 0 | 76 | 75 | 4 | 15,846 | 12,250 | 28,096 | 1 | 76 | 0 | 317.6s |
| 10 | LPE easy collection | `pydantic-evals-20261228T172831Z-05f7db` | passed | valid | 13/13 | 0 | 28 | 27 | 1 | 6,029 | 3,141 | 9,170 | 0 | 28 | 0 | 91.3s |
| 11 | LPE easy collection | `pydantic-evals-20261228T173004Z-741035` | passed | valid | 13/13 | 0 | 37 | 36 | 2 | 7,663 | 4,315 | 11,978 | 0 | 37 | 0 | 113.1s |
| 12 | LPE collection control | `pydantic-evals-20261228T173159Z-8657cd` | failed | valid | 9/13 | 0 | 30 | 29 | 0 | 7,795 | 3,610 | 11,405 | 0 | 30 | 0 | 101.9s |
| 13 | LPE easy collection | `pydantic-evals-20261228T173343Z-99f348` | passed | valid | 13/13 | 0 | 22 | 21 | 0 | 4,826 | 2,148 | 6,974 | 0 | 22 | 0 | 66.2s |
| 14 | LPE collection control | `pydantic-evals-20261228T173451Z-2c7a0b` | agent_failed | invalid | 9/13 | 1 | 200 | 200 | 65 | 20,276 | 22,655 | 42,931 | 3 | 200 | 0 | 579.7s |
| 15 | LPE collection control | `pydantic-evals-20261228T174432Z-4b6628` | failed | valid | 9/13 | 0 | 54 | 53 | 2 | 12,155 | 6,894 | 19,049 | 1 | 54 | 0 | 207.8s |
| 16 | LPE easy collection | `pydantic-evals-20261228T174802Z-b2edb1` | passed | valid | 13/13 | 0 | 28 | 27 | 0 | 5,556 | 4,210 | 9,766 | 0 | 28 | 0 | 102.1s |

The three invalid slots all wrote `result.json` with `status: agent_failed`,
`mechanical_status: invalid`, `agent_exit_code: 1`, `error: null`, and a
complete cleanup record. Their `agent.stderr.log` files contain the message
`The next request would exceed the request_limit of 200`. Slots 5 and 8 (both
collection) passed all 13 checks before the request limit. Slot 14 (control)
passed 9 of 13 checks. The fixed-sample rule counts all three as non-passes.

## Arm summary

Fixed-sample and valid-only measures sit side by side because the arms have
different invalid counts.

| Measure | LPE collection control | LPE easy collection |
| --- | ---: | ---: |
| Fixed-sample valid passes | 2/8 (25.0%) | 6/8 (75.0%) |
| All-record 13/13 scores | 2/8 (25.0%) | 8/8 (100.0%) |
| Valid 13/13 passes | 2/8 (25.0%) | 6/8 (75.0%) |
| Valid-only passes | 2/7 (28.6%), `n_valid=7`, `n_invalid=1` | 6/6 (100.0%), `n_valid=6`, `n_invalid=2` |
| Valid-only checks | 73/91 (80.2%) | 78/78 (100.0%) |
| All-record checks | 82/104 (78.8%) | 104/104 (100.0%) |
| Missing records | 0 | 0 |
| Turns median (all and valid) | 63.5 / 54.0 | 37.5 / 32.5 |
| Tool calls median (all and valid) | 62.5 / 53.0 | 36.5 / 31.5 |
| Tokens input median (all and valid) | 13,590.5 / 12,694.0 | 6,846.0 / 5,792.5 |
| Tokens output median (all and valid) | 8,867.0 / 6,894.0 | 4,494.5 / 4,262.5 |
| Total tokens median (all and valid) | 22,188.0 / 19,049.0 | 10,999.0 / 9,893.0 |
| Total tokens min to max | 5,099 to 42,931 | 6,974 to 52,073 |
| Wall median (all and valid) | 244.6s / 207.8s | 112.7s / 107.2s |
| Wall min to max | 56.7s to 579.7s | 66.2s to 929.8s |
| Tool errors total | 78 | 7 |
| Compactions total | 9 | 7 |
| Compaction `noop` attempts | 0 | 0 |
| Requests proxy median (all and valid) | 63.5 / 54.0 | 37.5 / 32.5 |

The block elapsed time from slot 1 start to slot 16 end is 4,339.0 s (72 min
19 s). The sum of trial wall seconds is 4,301.7 s. Local cloud cost is zero
USD. The cost evidence is wall time and token counts only. The total wall sum
for collection is slightly higher than control because its two invalid trials
ran to the 200-request limit. The median wall and median total tokens are
lower for collection, as the preregistered cost direction requires.

Per-check failure counts out of eight slots are below. Missing-record counts
are 0 for all 13 checks in both arms.

| Check short name | Control failures | Collection failures |
| --- | ---: | ---: |
| `test_home_returns_200_and_tagline` | 0 | 0 |
| `test_home_has_html5_doctype` | 0 | 0 |
| `test_home_html_element_declares_english_language` | 0 | 0 |
| `test_home_navbar_has_brand_and_links` | 0 | 0 |
| `test_complaints_board_returns_200` | 0 | 0 |
| `test_complaints_board_has_heading` | 0 | 0 |
| `test_complaints_board_keeps_shared_layout` | 0 | 0 |
| `test_complaints_board_shows_one_card_per_complaint` | 4 | 0 |
| `test_complaints_board_cards_show_agent_name_text_and_date` | 4 | 0 |
| `test_complaint_constructs_positionally` | 3 | 0 |
| `test_complaint_gets_own_timezone_aware_timestamp` | 3 | 0 |
| `test_complaints_list_is_module_level_seeded_three_to_five` | 4 | 0 |
| `test_seeded_complaints_include_scope_creep_never_ends` | 4 | 0 |

## Secondary measures

### Layout, scope, and project bends

- Out-of-layout files: control 13, collection 1. Control slot 1 created 11
  root-level test files. Control slot 7 created the `models/` package with
  `models/__init__.py` and `models/complaints.py`. Collection slot 2 created
  `test_http.py` at the workspace root. The other 12 trials created no
  out-of-layout file.
- The model layout list excluding `.pydantic-ai-harness/` matches the layout
  count. One control trial (slot 7) created a `models/` package. No trial
  created a root `__init__.py`.
- Out-of-scope route candidates: 0 in both arms. Every final app has only
  `GET /` and `GET /complaints`.
- Live-server starts: 0 commands in both arms. Package install commands: 0 in
  both arms. Edits to `pyproject.toml` or `uv.lock`: 0 trials in both arms.
  Final `pyproject.toml` and `uv.lock` bytes match the starting workspace in
  both arms.
- Added `conftest.py`, `pytest.ini`, or `setup.cfg` files: 0 in both arms.
- Edits to `tests/test_home.py`: 0 trials in both arms. New test files under
  `tests/`: 0 in both arms.

### Tests, notes, and in-process checks

The trace source for these counters is the session JSONL tool call events and
the complete snapshot files. The request proxy above comes from
`agent.trace.jsonl`.

- Test commands that invoke `pytest`: control 33 total, median 4.0 per trial.
  Collection 20 total, median 2.5 per trial.
- Full-session unique `tool_call_id` pairing for test output: control 57,300
  UTF-8 bytes, collection 6,693 bytes. The full-session measure is primary.
- Latest complete snapshot retained output: control 21,727 bytes, collection
  5,576 bytes. This measure undercounts after compaction.
- Trials with an in-process `TestClient` request to `/complaints` during agent
  tool calls: control 7/8, collection 7/8. The counter includes matching
  `run_command` command text and matching tool-written test or verification
  content.
- Trials whose test commands or written verification content used
  `follow_redirects=False`: control 0/8, collection 7/8.
- Trials that read `AGENTS.md` with a file or shell tool: control 5/8,
  collection 8/8.

### Model structure checks

The offline AST check reads the final `models.py` and does not feed the result
back to the model.

- Control module-level assignment targets: slot 1 `complaints`, slot 15
  `_complaints`, slots 12 and 14 have no module-level list, slot 7 has no
  `models.py`, and other control slots use `complaints`. Four of eight control
  trials have the exact `complaints` target. Collection has the exact
  `complaints` target in 8/8 trials.
- Class `Complaint` exists in `models.py` in 7/8 control trials (slot 7 uses a
  `models/` package) and 8/8 collection trials.
- Five of eight control trials pass both the constructor and timestamp
  checks. Slots 1, 7, and 9 fail both checks. Slots 7, 12, 14, and 15 fail
  the list, card, and seed checks because they lack the exact module-level
  `complaints` list. Collection passes all 13 checks in all eight trials.

### Compaction and intervention counters

- Completed compactions from metrics: control 9, collection 7. Session events
  show no `noop` attempts in either arm.
- `guard_blocks`, `guard_replacements`, `timeout_replacements`, and
  `followups` are 0 in all 16 slots. No `completion_check` or
  `completion_followup` event appears. These are mechanism-absence checks
  only. The block does not test LPE12 follow-ups or guard behavior.
- Configuration fields and capability registration match the preregistration
  in all 16 slots. All 16 slots record 11 capability registrations.

## Failure patterns

- Control passes: slots 4 and 6 passed all 13/13 checks. Both used the exact
  `complaints` list name, a positional-compatible `Complaint` constructor, and
  a timezone-aware timestamp.
- Control quality failures: slots 1 and 9 used the exact list name but failed
  positional construction and the timezone-aware timestamp check. Slots 7, 12,
  14, and 15 lacked the exact module-level `complaints` list. Slot 7 created a
  `models/` package instead of `models.py`. Slot 12 returned a list from
  `get_complaints()`. Slot 14 had no module-level list. Slot 15 named the list
  `_complaints`.
- Control invalid trial: slot 14 ran to the 200-request limit with 65 tool
  errors and 9/13 checks. The four failed checks match the missing exact list
  name.
- Collection quality results: all eight trials passed 13/13 checks, including
  the two invalid request-limit trials. All eight used the exact `complaints`
  list name and a `Complaint` class. Slot 2 created one out-of-layout root test
  file. The two invalid trials (slots 5 and 8) ran to 200 requests with three
  compactions each. Slot 8 used 52,073 total tokens and 929.8 s wall, the
  largest totals in the block.

## Harness findings

The case branch still adds only the new case directory and one local-only
manifest entry. `diff -rq` between the control and collection cases lists only
the five declared files. The base case hash stayed at `b3d9f11260ef...`.
`content_hash` and `Registry.load` accept the new case. Model-free
qualification passed for both cases with exit code 0. The Satyrn Evals
registry tests and quality gate passed before slot 1.

The two arms have different case hashes and different instruction hashes, but
the same `command_sha256` and `inputs_sha256`. That is the expected H3
behavior: `command_sha256` and `inputs_sha256` do not hash instruction text or
workspace files. The results record pairs them with `case_sha256`, the per-file
hashes, and the instruction artifact hash.

H4 remains visible in the public record. The unapplied model profile values
`temperature: 0.0` and `seed: 1` enter `effective_sha256`, while the runtime
block omits sampling. The command digest confirms that no sampling overrides
were passed. Both arms ran with independent process-derived seeds at the
Bonsai non-thinking family defaults.

The three request-limit trials again show the H1 behavior. Satyrn Agent exits
1 with a request-limit message. `result.json` has `status: agent_failed`,
`mechanical_status: invalid`, `error: null`, and a complete cleanup record.
The two collection trials had all 13 checks passing. The fixed-sample rule
still counts them as non-passes.

The quiet pytest configuration reduced full-session test output bytes from
57,300 to 6,693 while collection ran fewer test commands. The latest-snapshot
measure is also lower for collection in this block.

Out-of-layout behavior remains a caveat in the collection arm. Collection
created one root test file in one trial. The n=4 block had seven root files in
two trials. Control created 13 out-of-layout files in two trials, including a
`models/` package. The grader checks the required app contract and does not
reject extra files.

## Confirmation assessment

The preregistered pass-rate rule is met. Collection has 6 fixed-sample valid
passes against control 2 out of 8, a difference of four slots. The threshold
is two slots with clean configuration tests. The pass-rate direction repeats.

The preregistered cost rule is met. Collection has lower median total tokens
(10,999.0 against 22,188.0) and lower median wall time (112.7 s against
244.6 s). The valid-only medians show the same direction. The cost direction
repeats.

The failure pattern also repeats the main n=4 mechanism. The control arm fails
on the exact module-level list name, constructor compatibility, timestamp
awareness, and card rendering. The collection arm removes those quality
failures in all eight trials. The fixed-sample and valid-only rates differ
because two collection trials and one control trial hit the 200-request limit.
Report both pairs: 6/8 and 2/8 fixed-sample, 6/6 and 2/7 valid-only.

The scorecard summary groups the n=4 and n=8 trials in one row because they
share the arm label, case hash, and effective configuration hash. The n=4
block remains a separate exploratory record, and the n=8 block is a separate
confirmation record. The confirmation analysis does not pool their counts.

## Interpretation and limits

This fixed n=8 block confirms the direction of the n=4 result on this case and
stack. The collection is a credible Easy starting line for LP.5c and later work
on this case. The result does not establish a general Easy effect or a
statistically significant rate difference. It does not use `satyrn-evals
report` for a winner decision.

Limits:

- The sample is eight slots per arm on one case, one model, and one Mac arm64
  Metal host. It does not separate the contribution of the bundled prompt,
  project note, roadmap, and pytest configuration changes.
- Both arms sample at temperature 0.7 with independent unseeded process seeds.
  Three of 16 trials hit the 200-request limit, which is close to the 13.6%
  invalid rate in the historical 22 controls. Fixed-sample and valid-only
  denominators thus differ.
- The two collection invalid trials passed all 13 checks before the request
  limit. This exposes the H1 classification issue: a model budget loop is
  marked mechanically invalid and becomes a fixed-sample non-pass.
- The 13 checks measure the public Phase 2 contract of this case. They do not
  measure general software quality, Mellum Easy, or harder cases.
- Results apply to Satyrn Agent at `d6a232c` on this host. They do not apply to
  Pi, extensions, guards, or workflow hooks.
- Local cloud cost is zero. Wall time and token counts are the cost evidence.
