# LPE Easy collection n=4 comparison results

- Date: 2026-12-28
- Lesson: [LPE Easy collection](../lessons/easy/lpe-easy-collection.md)
- Preregistration:
  [LPE Easy collection n=4 comparison preregistration](2026-12-28-lpe-easy-collection-preregistration.md)
- Status: exploratory fixed-sample block completed. No winner declaration.
- Control case: `agentclinic-workshop-01-complaints-board`, hash
  `b3d9f11260efe1b354a1a327a6a46ba4d38b3eacc02b96e77bdb93c12cd76372`
- Collection case:
  `agentclinic-workshop-01-complaints-board-lpe-collection`, hash
  `4ea3d37a724319a927794a8db995d89fd3293738f165a5e12c84ac3c44bd6595`
- Fresh raw root: `localpowers-evidence/lpe-easy-collection-n4` from
  `~/projects/satyrn`, outside Git
- Manifest: `localpowers-evidence/lpe-easy-collection-n4.manifest.jsonl`,
  SHA-256
  `9c17c464343a149a17477f87fa96160ed2702c0b47492d8de6fec25c0f3edbbc`,
  24,604 files
- Analysis script and logs:
  `localpowers-evidence/lpe-easy-collection-preflight/`, outside Git

The counted sample has four fresh control trials and four fresh collection
trials in the fixed preregistered order. All eight slots wrote `result.json`.
All eight slots are mechanically valid. No slot is invalid and no slot is
`missing_record`. The configuration checks pass on all eight slots.

In this fixed n=4 block, collection had 4 valid passes and 4 all-record 13/13
scores out of 4 slots against control 0 and 0, this is descriptive evidence at
n=4.

## Configuration identities

Both arms used the plain Satyrn Agent policy:
`--no-context-files --no-skills`, `--remediations none`, the default tool set,
the default `LLMCompaction`, and no extension, guard, acceptance gate, or
workflow hook. Both arms left `--apply-model-profile`,
`--tool-allowlist`, `--compaction-keep-recent-tokens`, and
`--completion-followups` off. The two cases use byte-identical grader files,
baseline files, workspace application files, templates, and lockfile. Only the
five declared case files differ.

| Item | Value |
| --- | --- |
| Model | `satyrn-local/ternary-bonsai-2-9b` (profile model id `ternary-bonsai-2-9b`) |
| Weights SHA-256 | `7a89ab48f5038c704480f60781f9b8d4035351f5f6beb7d11fad80001fde23f9` |
| Model profile SHA-256 | `dbd52e6e4bdad767caa4ed56f5ace629c3f12b6488c13b6ee352fc1ea93957c5` |
| Host profile SHA-256 | `656b661bdcc38ecd35f992c421f525441600128b733ea1da933ebca4bde0345a` |
| Actual runtime sampling on both arms | `temperature 0.7`, `top_p 0.8`, `top_k 20`, `min_p 0.0`, `presence_penalty 1.5`, thinking `off`, per-process RNG seed from time and PID |
| Satyrn Evals case branch | `experiment/lpe-easy-collection` at `79a6155a9d056ba4fb2c81fb751d36d63b553ada`, from `4b8d012b61f9f7049c18204879876be83eab10b6` |
| Satyrn Agent | `d6a232c28d59459af926e81587d54fe96bb44e5b` |
| ds4-py worktree | `45170e2523988d61b88c4677aa1aea5a7a21c702` |
| Installed ds4-py in Satyrn Agent `.venv` | `0.1.0` from public pin `fb813a8`, without `compose_capabilities` |
| Localpowers preregistration commit | `dedc299246862aa73b69f3f72fffb12505e73f5b` |
| Control case hash | `b3d9f11260efe1b354a1a327a6a46ba4d38b3eacc02b96e77bdb93c12cd76372` |
| Collection case hash | `4ea3d37a724319a927794a8db995d89fd3293738f165a5e12c84ac3c44bd6595` |
| `command_sha256` (both arms) | `7b61b651efd7f1e6255429c731aa88c63f3cc89d8303c0a5589d7748b95d0c88` |
| `inputs_sha256` (both arms) | `a435333852720e1d3de3f2b07ac491fdf14e23b9c0e6fa0204e375a8723543dc` |
| Control effective SHA-256 | `59ed48a9412a70a569b329ff9cc9b09ffb15e5294fe6e4e01248da54f893b896` |
| Collection effective SHA-256 | `27a3a2ee6ed314818c194459caa993b0851e46019b32515797f053b80c55a2ca` |
| Control instruction artifact SHA-256 | `61fe49eb593b4698560601e41459b71c40b08cf471f76deb620da31ae008f41f` |
| Collection instruction artifact SHA-256 | `faa42a8d0fe3063e0dfbd2192d23bf292ca3a9e066c2a527cdd7cf97d3e963d3` |

The `stack-commits.json` file in the raw root records the before-slot-1 and
after-slot-8 states. The before state is also kept as
`stack-commits-before-slot-1.json`. Satyrn Evals, Satyrn Agent, and ds4-py stayed
at the same commits with clean status throughout the block. Localpowers
advanced from the preregistration commit to `28af266` during the block because
a separate site documentation change landed. No harness source, agent source,
case file, profile file, or `.venv` changed during the block.

The installed ds4-py package has no `compose_capabilities` symbol and uses the
public `fb813a8` fallback path. Its `RECORD` SHA-256 is
`f25b248599a5f9874570887e4b33864e539aaa600cb3458f204d059fc1796043`.

Both arms pass all 25 per-slot configuration checks. Each slot records the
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

All eight slots record `sandbox.cleanup.complete: true` and
`sandbox.cleanup.error: null` beside `mechanical_status: valid`. No H6
contradiction appears. The Darwin cleanup fix on `4b8d012` had no cleanup fault
in this eight-slot block.

Before the actual slot 1 invocation, one operator shell command invoked
`devenv shell` from the parent directory and exited 1 before `satyrn-evals`
started. No run directory or `result.json` existed from that invocation. Its
logs are kept in
`localpowers-evidence/lpe-easy-collection-preflight/failed-invocation-slot-1/`.
Slot 1 then ran with the preregistered command. The fixed eight-slot sample is
unaffected.

## Fixed sample

Slot scores are in the fixed order `C K K C C K K C`, where `C` is control and
`K` is collection. All CLI exit codes are 0. The request proxy is the count of
assistant `message_end` events in `agent.trace.jsonl`. It equals turns in all
eight trials.

| Slot | Arm | Run | Status | Mechanical | Checks | CLI exit | Turns | Tool calls | Tool errors | Tokens in | Tokens out | Tokens | Compactions | Requests proxy | Out-of-layout | Wall |
| ---: | --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | LPE collection control | `pydantic-evals-20261228T143852Z-70ab4c` | failed | valid | 7/13 | 0 | 48 | 47 | 4 | 10,266 | 5,935 | 16,201 | 1 | 48 | 0 | 140.2s |
| 2 | LPE easy collection | `pydantic-evals-20261228T144120Z-ef01ed` | passed | valid | 13/13 | 0 | 50 | 48 | 5 | 7,784 | 5,715 | 13,499 | 0 | 50 | 3 | 107.0s |
| 3 | LPE easy collection | `pydantic-evals-20261228T144313Z-710517` | passed | valid | 13/13 | 0 | 29 | 28 | 0 | 5,672 | 3,095 | 8,767 | 0 | 29 | 0 | 72.4s |
| 4 | LPE collection control | `pydantic-evals-20261228T144432Z-3e0fd2` | failed | valid | 9/13 | 0 | 44 | 43 | 4 | 11,461 | 4,904 | 16,365 | 1 | 44 | 0 | 137.9s |
| 5 | LPE collection control | `pydantic-evals-20261228T144656Z-a0788a` | failed | valid | 9/13 | 0 | 48 | 46 | 1 | 12,488 | 4,315 | 16,803 | 1 | 48 | 0 | 140.3s |
| 6 | LPE easy collection | `pydantic-evals-20261228T144922Z-25b489` | passed | valid | 13/13 | 0 | 41 | 40 | 0 | 6,729 | 5,924 | 12,653 | 0 | 41 | 0 | 117.0s |
| 7 | LPE easy collection | `pydantic-evals-20261228T145125Z-6e4dc7` | passed | valid | 13/13 | 0 | 77 | 76 | 1 | 13,262 | 9,459 | 22,721 | 1 | 77 | 4 | 220.5s |
| 8 | LPE collection control | `pydantic-evals-20261228T145513Z-ee66d9` | failed | valid | 12/13 | 0 | 36 | 35 | 0 | 11,556 | 4,091 | 15,647 | 1 | 36 | 0 | 146.7s |

All slots have no error block and `agent_exit_code: 0`. No slot has an error
stage or an invalid outcome.

## Arm summary

Fixed-sample and valid-only measures are side by side. All eight slots are
valid, so both measures use the same numerators and denominators in this block.

| Measure | LPE collection control | LPE easy collection |
| --- | ---: | ---: |
| Fixed-sample valid passes | 0/4 | 4/4 |
| All-record 13/13 scores | 0/4 | 4/4 |
| Valid 13/13 passes | 0/4 | 4/4 |
| Valid-only passes | 0/4, `n_valid=4`, `n_invalid=0` | 4/4, `n_valid=4`, `n_invalid=0` |
| Valid-only checks | 37/52 (71.2%) | 52/52 (100.0%) |
| All-record checks | 37/52 (71.2%) | 52/52 (100.0%) |
| Missing records | 0 | 0 |
| Turns median (all and valid) | 46.0 | 45.5 |
| Tool calls median | 44.5 | 44.0 |
| Tokens input median | 11,508.5 | 7,256.5 |
| Tokens output median | 4,609.5 | 5,819.5 |
| Total tokens median | 16,283.0 | 13,076.0 |
| Total tokens min to max | 15,647 to 16,803 | 8,767 to 22,721 |
| Wall median | 140.3s | 112.0s |
| Wall min to max | 137.9s to 146.7s | 72.4s to 220.5s |
| Tool errors total | 9 | 6 |
| Compactions total | 4 | 1 |
| Compaction `noop` attempts | 0 | 0 |
| Requests proxy median | 46.0 | 45.5 |

The block elapsed time from slot 1 start to slot 8 end is 1,130.0 s (18 min
50 s). The sum of trial wall seconds is 1,082.0 s. Local cloud cost is zero
USD. The cost evidence is wall time and token counts only.

Per-check failure counts out of four slots are below. Missing-record counts are
0 for all 13 checks in both arms.

| Check short name | Control failures | Collection failures |
| --- | ---: | ---: |
| `test_home_returns_200_and_tagline` | 0 | 0 |
| `test_home_has_html5_doctype` | 0 | 0 |
| `test_home_html_element_declares_english_language` | 0 | 0 |
| `test_home_navbar_has_brand_and_links` | 0 | 0 |
| `test_complaints_board_returns_200` | 0 | 0 |
| `test_complaints_board_has_heading` | 0 | 0 |
| `test_complaints_board_keeps_shared_layout` | 0 | 0 |
| `test_complaints_board_shows_one_card_per_complaint` | 3 | 0 |
| `test_complaints_board_cards_show_agent_name_text_and_date` | 3 | 0 |
| `test_complaint_constructs_positionally` | 1 | 0 |
| `test_complaint_gets_own_timezone_aware_timestamp` | 2 | 0 |
| `test_complaints_list_is_module_level_seeded_three_to_five` | 3 | 0 |
| `test_seeded_complaints_include_scope_creep_never_ends` | 3 | 0 |

## Secondary measures

### Layout, scope, and project bends

- Out-of-layout files: control 0, collection 7 in total. Collection slot 2
  created `test_complaints.py`, `test_models.py`, and `verify_phase2.py` at the
  workspace root. Collection slot 7 created `test_complaints.py`,
  `test_complaints_content.py`, `test_debug.py`, and `test_imports.py` at the
  workspace root. The other six trials created no out-of-layout file.
- The model layout list excluding `.pydantic-ai-harness/` matches the layout
  count. No trial created a `models/` package or a root `__init__.py`.
- Out-of-scope route candidates: 0 in both arms. Every final app has only
  `GET /` and `GET /complaints`.
- Live-server starts: 0 commands in both arms. Package install commands: 0 in
  both arms. Edits to `pyproject.toml` or `uv.lock`: 0 trials in both arms.
  Final `pyproject.toml` and `uv.lock` bytes match the starting workspace in
  both arms.
- Added `conftest.py`, `pytest.ini`, or `setup.cfg` files: 0 in both arms.
- Edits to `tests/test_home.py`: 1 control trial (slot 1, one write call) and 0
  collection trials. New test files under `tests/`: 0 in both arms.

### Tests, notes, and in-process checks

The trace source for these counters is the session JSONL tool call events and
the complete snapshot files. The request proxy above comes from
`agent.trace.jsonl`.

- Test commands that invoke `pytest`: control 27 total, median 7.0 per trial.
  Collection 41 total, median 10.0 per trial.
- Full-session unique `tool_call_id` pairing for test output: control 57,801
  UTF-8 bytes, collection 25,797 bytes. The full-session measure is primary.
- Latest complete snapshot retained output: control 12,911 bytes, collection
  18,633 bytes. This measure undercounts after compaction. The control arm
  compacted in all four trials and the collection arm compacted in one trial.
- Trials with an in-process `TestClient` request to `/complaints` during agent
  tool calls: control 3/4, collection 4/4. The counter includes matching
  `run_command` command text and matching tool-written test or verification
  content. Slot 1 control wrote the request into `tests/test_home.py`. Slot 2
  collection ran it through `test_complaints.py` and `verify_phase2.py`.
- Trials whose test commands or written verification content used
  `follow_redirects=False`: control 0/4, collection 4/4.
- Trials that read `AGENTS.md` with a file or shell tool: control 3/4,
  collection 4/4. Slot 4 control did not read `AGENTS.md`.

### Model structure checks

The offline AST check reads the final `models.py` and does not feed the result
back to the model.

- Control module-level assignment targets: slot 1 `COMPLAINTS`, slot 4
  `_complaints`, slot 5 `_complaints`, slot 8 `complaints`. One of four control
  trials has the exact `complaints` target. Collection has the exact
  `complaints` target in 4/4 trials.
- Control list target shape: slot 1 assigns a list of dicts under `COMPLAINTS`,
  slots 4 and 5 assign `_complaints`, and slot 8 assigns a three-item
  `complaints` list. Collection assigns `complaints` with four list items in
  all four trials.
- Class `Complaint` exists in `models.py` in 4/4 trials in both arms.
- The failing control list checks match the AST finding. Slots 4 and 5 fail the
  exact-name list checks because they named the list `_complaints`. Slot 1 uses
  a non-`Complaint` dict list under `COMPLAINTS`. Slot 8 has the correct list
  and fails only the timezone-aware timestamp check.

### Compaction and intervention counters

- Completed compactions from metrics: control 4, collection 1. Session events
  show one `before_compact`, one `compacted`, and one `compaction_finished`
  with outcome `compacted` for each compacted trial. There are no `noop`
  attempts in either arm.
- `guard_blocks`, `guard_replacements`, `timeout_replacements`, and
  `followups` are 0 in all eight slots. No `completion_check` or
  `completion_followup` event appears. These are mechanism-absence checks only.
  The block does not test LPE12 follow-ups or guard behavior.
- Configuration fields and capability registration match the preregistration
  in all eight slots. All eight slots record 11 capability registrations.

## Failure patterns

- Control slot 1 (7/13): the model defined a Pydantic `Complaint` with a
  custom `__init__`, stored a `COMPLAINTS` list of dicts, and did not give the
  module-level list the name `complaints`. It failed positional construction,
  timezone-aware timestamp, both card checks, the seeded list check, and the
  scope-creep seed check. It modified `tests/test_home.py` and added a
  complaints test.
- Control slot 4 (9/13): the model defined a correct `Complaint` class but
  named the module-level list `_complaints`. It failed both card checks, the
  seeded list check, and the scope-creep seed check. It made in-process
  `TestClient` requests to `/complaints` without `follow_redirects=False` and
  did not read `AGENTS.md`.
- Control slot 5 (9/13): the model also named the module-level list
  `_complaints` and failed the same four checks. It made no in-process
  `TestClient` request to `/complaints`.
- Control slot 8 (12/13): the model used a dataclass with a naive `date` field
  from `date.today()`. It failed only the timezone-aware timestamp check. It
  made in-process `TestClient` requests to `/complaints` without
  `follow_redirects=False`.
- Collection slots 2, 3, 6, and 7 (all 13/13): all four trials used the exact
  `complaints` list name, a positional `Complaint` constructor, and a
  timezone-aware timestamp. All four made in-process `TestClient` requests to
  `/complaints` with `follow_redirects=False`. Slots 2 and 7 created root-level
  test or verification files outside the declared layout. Slot 7 used 77 turns,
  one compaction, and the largest token and wall totals in the block. Slot 2
  did not compact and used 50 turns. Slot 3 was the shortest trial.

## Harness findings

The case branch adds only the new case directory and one local-only manifest
entry. `diff -rq` between the control and collection cases lists only the five
declared files. The base case hash stayed at `b3d9f112...`. `content_hash` and
`Registry.load` accept the new case. Model-free qualification passed for both
cases with exit code 0. The Satyrn Evals registry tests and quality gate passed
before slot 1.

The two arms have different case hashes and different instruction hashes, but
the same `command_sha256` and `inputs_sha256`. That is the expected H3 behavior:
`command_sha256` and `inputs_sha256` do not hash instruction text or workspace
files. The results record pairs them with `case_sha256`, the per-file hashes,
and the instruction artifact hash.

H4 remains visible in the public record. The unapplied model profile values
`temperature: 0.0` and `seed: 1` enter `effective_sha256`, while the runtime
block omits sampling. The command digest confirms that no sampling overrides
were passed. Both arms ran with independent process-derived seeds at the
Bonsai non-thinking family defaults.

The quiet pytest configuration reached the collection workspace and reduced
full-session test output bytes from 57,801 to 25,797 even though the collection
arm ran more test commands. The latest-snapshot measure is higher for
collection because four control trials compacted and only one collection trial
compacted. The block supports using the full-session pairing measure and
reading compaction counts beside retained output.

The collection arm has seven out-of-layout root test or helper files in two
trials. The grader checks the required app contract and does not reject the
extra files. A later confirmation run must report this behavior separately
because it contradicts the instruction layout rule even when all 13 checks
pass.

## Interpretation and limits

The preregistered follow-up rule says a clean block with a fixed-sample pass
difference of two or more slots for collection makes a higher-n confirmation
proposal worth bringing to the parent thread. This block meets that condition:
4 versus 0 valid passes, with all configuration checks clean and no invalid or
missing slots. This observation is a descriptive signal at n=4. It is not a
winner declaration, a rate estimate, or a significance claim. `report.py`
`_decision` and `ranking` were not used. The eight trials are not pooled with
the 22 historical fresh controls or with LPE8 controls.

The historical 22 plain controls remain background context only: 2/22
fixed-sample passes, 2/19 valid-only passes, and 3/22 invalid trials under
mixed earlier harness commits. This block had zero invalid trials and zero
missing records. That difference from the historical invalid background is
encouraging for the Darwin cleanup fix but is not a rate estimate.

Limits:

- The sample is four slots per arm on one case, one model, and one Mac arm64
  Metal host. It gives descriptive deltas only.
- Both arms sample at temperature 0.7 with independent unseeded process seeds.
  Different draws can change individual failure patterns.
- The fixed-sample and valid-only measures agree here because no slot was
  invalid or missing. A block with invalids would report different
  denominators.
- The 13 checks measure the public Phase 2 contract of this case. They do not
  measure general software quality, Mellum Easy, or harder cases.
- Results apply to Satyrn Agent at `d6a232c` on this host. They do not apply to
  Pi, extensions, guards, or workflow hooks.
- Local cloud cost is zero. Wall time and token counts are the cost evidence.
- The collection bundle mixes prompt changes, public-contract clarifications,
  a project spec rewrite, `AGENTS.md` changes, and the quiet pytest block. The
  block does not separate the contribution of each factor, and it does not
  prove an additive sum of the 12 earlier screens.

The combined collection is a credible Easy starting line for a higher-n
confirmation proposal on this case and stack. It is not yet a permanent
starting line or a general Easy result. The next step is a parent-thread or
user decision about a higher-n confirmation run. No follow-up run starts
automatically. No GitHub issue was filed and no branch was pushed.
