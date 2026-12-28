# LPE Easy collection n=4 comparison preregistration

- Date: 2026-12-28
- Status: preregistered before the first counted trial. No slot ran at the time
  of this commit.
- Related records: [Easy lessons deep analysis](2026-12-28-lpe-easy-deep-analysis.md),
  [Lessons](../lessons/README.md), and [Scorecard](../scorecard.md).
- Purpose: exploratory comparison at n=4 per arm between the combined Easy
  collection and a fresh matched plain control on AgentClinic Phase 2. The
  result declares no winner. It does not establish a pass rate.

## Claims boundary and arms

The block decides whether to propose a later higher-n confirmation run for the
combined collection. It shows which failure mechanisms the collection moves.
No extension, guard, acceptance gate, custom tool, or workflow hook loads in
either arm. No `system_prefix` input or completion follow-up rule loads.

| Field | Control arm | Collection arm |
| --- | --- | --- |
| Arm label | `LPE collection control` | `LPE easy collection` |
| Case id | `agentclinic-workshop-01-complaints-board` | `agentclinic-workshop-01-complaints-board-lpe-collection` |
| Case hash | `b3d9f11260efe1b354a1a327a6a46ba4d38b3eacc02b96e77bdb93c12cd76372` | `4ea3d37a724319a927794a8db995d89fd3293738f165a5e12c84ac3c44bd6595` |
| Suite | `agentclinic-workshop` (existing entry, unchanged) | `lpe-collection` (new local-only manifest entry) |
| Instruction bytes and SHA-256 | 2,640, `61fe49eb593b4698560601e41459b71c40b08cf471f76deb620da31ae008f41f` | 2,562, `faa42a8d0fe3063e0dfbd2192d23bf292ca3a9e066c2a527cdd7cf97d3e963d3` |
| `command_sha256` | `7b61b651efd7f1e6255429c731aa88c63f3cc89d8303c0a5589d7748b95d0c88` | `7b61b651efd7f1e6255429c731aa88c63f3cc89d8303c0a5589d7748b95d0c88` |
| `inputs_sha256` | `a435333852720e1d3de3f2b07ac491fdf14e23b9c0e6fa0204e375a8723543dc` | `a435333852720e1d3de3f2b07ac491fdf14e23b9c0e6fa0204e375a8723543dc` |
| Expected `effective_sha256` | `59ed48a9412a70a569b329ff9cc9b09ffb15e5294fe6e4e01248da54f893b896` | `27a3a2ee6ed314818c194459caa993b0851e46019b32515797f053b80c55a2ca` |

The collection case is an exact copy of the base case with changes to only
`case.yaml`, `instruction.md`, `workspace/AGENTS.md`, `workspace/pyproject.toml`,
and `workspace/specs/roadmap.md`. The exact file bodies are in the
[deep analysis record](2026-12-28-lpe-easy-deep-analysis.md). Every grader
file, baseline file, provenance file, workspace application file, template
file, and lockfile stays byte-identical to the base case. Both cases load 13
checks with the same check ids.

`effective_sha256` depends on the post-run `runtime` block and capability
list. The expected values assume `configuration.runtime` equal to
`{"remediations": "none", "context_files": false, "skills": false, "skill_paths": [], "extension_paths": []}`
and 11 capability ids: `local_workspace`, `DS4FileSystem`, `Shell`,
`DS4ShellJobs`, `tool_output_limits`, `ToolErrorRecovery`, `HarnessEventBridge`,
`DS4RunRecord`, `instrumentation`, `DS4SystemNotes`, and `LLMCompaction`. A
mismatch is a finding to report.

## Model, host, and stack

| Item | Value |
| --- | --- |
| Model | `satyrn-local/ternary-bonsai-2-9b` (profile model id `ternary-bonsai-2-9b`) |
| Weights SHA-256 | `7a89ab48f5038c704480f60781f9b8d4035351f5f6beb7d11fad80001fde23f9` |
| Model profile file SHA-256 | `dbd52e6e4bdad767caa4ed56f5ace629c3f12b6488c13b6ee352fc1ea93957c5` (file is not applied) |
| Actual runtime sampling on both arms | `temperature 0.7`, `top_p 0.8`, `top_k 20`, `min_p 0.0`, `presence_penalty 1.5`, thinking `off`, per-process RNG seed from time and PID (`seed=None` path) |
| Host profile SHA-256 | `656b661bdcc38ecd35f992c421f525441600128b733ea1da933ebca4bde0345a` |
| Provider and inference package | `nono` `0.16.0`, `inference_package_revision` `prism-b12335-2a9effa+2a9effa08`, Satyrn Agent runs its own Metal process |
| Platform | Local Mac arm64 Darwin host |
| Satyrn Evals harness | Branch `experiment/lpe-easy-collection` at `79a6155a9d056ba4fb2c81fb751d36d63b553ada` from `4b8d012b61f9f7049c18204879876be83eab10b6` |
| Satyrn Agent | `d6a232c28d59459af926e81587d54fe96bb44e5b` |
| ds4-py worktree | `45170e2523988d61b88c4677aa1aea5a7a21c702` |
| Installed ds4-py in Satyrn Agent `.venv` | `0.1.0` from public pin `fb813a8eef1d5f2c444bedc84b5bc289e81eb7be`, without `compose_capabilities`; `RECORD` SHA-256 `f25b248599a5f9874570887e4b33864e539aaa600cb3458f204d059fc1796043` |
| Agent workspace policy | `--no-context-files --no-skills`, `--remediations none`, default tool set, default `LLMCompaction`, no extensions, no skills, no `system_prefix` |

Both arms call `satyrn-evals run` without `--tool-allowlist`,
`--compaction-keep-recent-tokens`, `--apply-model-profile`, and
`--completion-followups`. Both arms keep `--apply-model-profile` off. This
choice gives each trial an independent process-derived sampling seed and keeps
`command_sha256` at the plain-control value. The `effective_sha256` model
block still records the unapplied profile values `temperature 0.0` and `seed 1`.
That value is a known harness mislabel (H4 in the analysis record) and is not
runtime sampling evidence.

## Fixed sample, order, and root

The counted sample has eight fresh trials: four control slots and four
collection slots. No historical, shared, or reused trial enters the sample. No
LPE1 to LPE12 trial enters the sample.

The preregistered order is fixed as follows:

| Slot | Arm label | Case id |
| ---: | --- | --- |
| 1 | `LPE collection control` | `agentclinic-workshop-01-complaints-board` |
| 2 | `LPE easy collection` | `agentclinic-workshop-01-complaints-board-lpe-collection` |
| 3 | `LPE easy collection` | `agentclinic-workshop-01-complaints-board-lpe-collection` |
| 4 | `LPE collection control` | `agentclinic-workshop-01-complaints-board` |
| 5 | `LPE collection control` | `agentclinic-workshop-01-complaints-board` |
| 6 | `LPE easy collection` | `agentclinic-workshop-01-complaints-board-lpe-collection` |
| 7 | `LPE easy collection` | `agentclinic-workshop-01-complaints-board-lpe-collection` |
| 8 | `LPE collection control` | `agentclinic-workshop-01-complaints-board` |

Each slot runs one at a time with `--runs 1` into one new raw root:
`localpowers-evidence/lpe-easy-collection-n4` from `~/projects/satyrn`. The root
does not exist before slot 1. The operator writes `slot-logs/slot-N.command`,
`slot-N.stdout`, `slot-N.stderr`, and `slot-N.exit-code` for each slot before
slot N+1. The operator never uses shell `set -e` or `&&` between slots. A CLI
exit code of 1 with a written `result.json` is a completed slot. After each
slot, the operator makes sure that exactly one new `runs/<run_id>/result.json`
appeared and records its `run_id`.

The model-free profiles in
`localpowers-evidence/lpe12-completion-followups-n2-2026-12-28/` supply the
host and model profile files. Their hashes match the values above.

## Halt and missing-record rules

- Mechanically valid trials count by their outcome.
- Mechanically invalid trials with `result.json` stay in their slot and count
  as non-passes in the fixed denominator of 4. They are never replaced or
  re-run.
- A missing `result.json` is a `missing_record`. The operator keeps the partial
  directory, writes `slot-N.missing`, and counts the slot as a non-pass in the
  fixed denominator of 4. The operator does not re-run the slot.
- A configuration mismatch on `case_sha256`, `command_sha256`, or arm settings
  stops the block immediately. The result reports all slots that ran and
  declares no winner.
- A host-wide event that prevents safe operation stops further slots. A slow
  trial, a loop, a failed check, or an arm lead never stops a slot or the block.
  The block sends no signal to end a running slot early for an outcome.
- No source, `.venv`, case, or profile edit occurs while slots remain.

## Measures

A deterministic Python script computes the measures over the eight slot
directories from the `slot-logs` mapping. It does not use `satyrn-evals report`
`decision` or `ranking`.

Primary measures for each arm:

1. Fixed-sample valid-pass fraction: count of slots with `status == "passed"`
   and `mechanical_status == "valid"`, divided by 4.
2. All-slots graded 13/13 count: count of produced records with all 13 checks
   passed, ignoring `mechanical_status`. Report the raw count out of 4 and the
   count of valid 13/13 passes.
3. Valid-only pass fraction: valid passes divided by `n_valid`, with `n_valid`
   and `n_invalid` beside it.

Secondary measures:

- Check coverage: valid-only and all-record check fractions, slot check scores,
  and per-check failure counts out of four slots.
- Per-trial state and cost: status, mechanical status, error stage, agent exit
  code, CLI exit code, turns, tool calls, tool errors, input tokens, output
  tokens, total tokens, compactions, and wall seconds. Report medians over all
  produced records and over valid records, plus min and max wall and total
  tokens, total block wall elapsed, and total trial wall sum.
- Request proxy: assistant `message_end` count in `agent.trace.jsonl`.
- Layout and scope: `layout.out_of_layout`, model layout list without
  `.pydantic-ai-harness/`, `models/` package and root `__init__.py` creation,
  and out-of-scope route candidates from final source text.
- Project-bend measures: live-server start commands, package install commands,
  edits to `pyproject.toml` or `uv.lock`, added test configuration files, edits
  to `tests/test_home.py`, and new test files under `tests/`.
- Test and notes measures: pytest command count and median per arm, trials with
  an in-process `TestClient` request to `/complaints`, trials whose test
  commands used `follow_redirects=False`, and trials that read `AGENTS.md`.
  State the trace source for each counter.
- Offline AST checks on final `models.py`: existence, module-level assignment
  targets, `complaints` and `Complaint` presence, and list literal count.
- Compaction: completed compactions from metrics, `noop` attempts from session
  compaction events, and token spend beside compaction count.
- Quiet-output measure: full-session unique `tool_call_id` pairing for shell
  `pytest` calls as the primary output-bytes measure, with latest-snapshot
  retained output as secondary.
- Intervention and follow-up counters: `guard_blocks`, `guard_replacements`,
  `timeout_replacements`, and `followups` from metrics. Expected value in both
  arms is zero. Report them as mechanism-absence checks only.
- Per-slot configuration checks: compare `case_sha256`, `command_sha256`,
  `inputs_sha256`, `effective_sha256`, and instruction SHA-256. Check that the
  runtime block has no `model_profile`, `tool_allowlist`,
  `compaction_keep_recent_tokens`, or `completion_followups` field. Check 11
  capability ids with `LLMCompaction`, both profile hashes, and the cleanup
  fields beside `mechanical_status`.

## Decision rule and reporting

No optional stopping occurs. All eight slots run unless a halt rule above
triggers. Interim counts never stop the block, add slots, swap order, or
replace a slot.

This n=4 block declares no winner under all outcomes. It does not use
`report.py` `_decision`. Result wording has the form: "In this fixed n=4 block,
collection had X valid passes and Y all-record 13/13 scores out of 4 slots
against control Z and W, this is descriptive evidence at n=4." No rate claim,
significance claim, or pooling with historical controls is allowed. The 22
historical fresh controls appear as background context only.

After the block, a results record and a collection lesson writeup are written.
A fixed-sample lead of two or more slots with clean configuration checks makes
a higher-n confirmation proposal worth bringing to the parent thread. A null or
worse result closes this composition as a lead. No follow-up run starts without
user or parent-thread approval.

## Pre-run checklist results

All items below completed before slot 1.

1. Repository pins: Satyrn Evals branch `experiment/lpe-easy-collection` starts
   at `4b8d012`. `git diff --stat 4b8d012` touches only the new case directory
   and `cases/manifest.json`, with zero changes under `src/` or grader code.
   Satyrn Agent is clean at `d6a232c`. ds4-py is clean at `45170e2`. The
   installed ds4-py in the Satyrn Agent `.venv` is the public `fb813a8` build
   without `compose_capabilities`. The case branch commit is `79a6155`.
2. Case content and manifest: the new case copies the base case. Only the five
   declared files differ. `content_hash` matches `4ea3d37a...` and the base
   case hash matches `b3d9f112...`. The manifest entry has `id`, `sha256`,
   `approved_by` `pauleveritt`, `publication` `local-only`, and `suite`
   `lpe-collection`, with no `requires`. `Registry.load` succeeds with 17
   entries. `load_case` succeeds for both cases. Both have
   `inputs.system_prefix` `None`, 13 checks, and the same check ids. No
   `__pycache__` or extra file exists in the new case directory.
3. Qualification and tests: `satyrn-evals qualify` exits 0 for both cases with
   the fresh host profile. `pytest tests/cases/test_registry.py` passes 9
   tests. The Satyrn Evals `prek run --all-files` gate passes all hooks.
4. Model, host, weights, and environment: the host profile, model profile, and
   weights SHA-256 values match the table. The shell has no `DS4_`, `SATYRN_`,
   `NONO_`, `PYDANTIC_`, or `TERNARY` overrides. No leftover model or agent
   process holds Metal memory. Free disk is about 985 GiB.
5. Command shape and digests: the model-free check gives
   `command_sha256` `7b61b651...`, `inputs_sha256` `a4353338...`, control
   `effective_sha256` `59ed48a9...`, and collection `effective_sha256`
   `27a3a2ee...`. The command shape is
   `satyrn-agent --non-interactive --prompt <instruction> --nothink --request-limit 200 --no-context-files --no-skills`
   plus `--model <model-profile> --ctx 20480`. The `--seed`, `--temp`,
   `--top-p`, `--top-k`, `--tokens`, `--record-model-profile`,
   `--tool-allowlist`, `--compaction-keep-recent-tokens`, `--system-prefix`,
   and `--completion-followups` flags are absent.
6. Prompt and system prefix: the instruction bytes and SHA-256 values match
   the table. Both cases have no `system_prefix` input and no `.lpe3` file. No
   role sentence is prepended to the system prompt. After each slot, the
   operator checks the `instruction.md` artifact hash against the arm value.
7. Follow-up availability: `--completion-followups` is off and the
   `completion_followups` field is absent from `agent-config.json` and the
   runtime block. Zero `completion_check` and `completion_followup` events are
   expected. The collection does not test LPE12. On plain policy the
   `refused_finish` branch also has no finish check. Zero follow-up metrics in
   the results give no evidence about LPE12 efficacy.
8. Compaction: `--compaction-keep-recent-tokens` is absent and the
   `compaction_keep_recent_tokens` field is absent from configuration.
   `LLMCompaction` is expected in the capability list and
   `recent_context_compaction` is absent. The ds4-py `compaction_tail.py`
   budget formula gives a 2,048-token target at context 20,480.
9. Canary review: the operator reviews slot 1 immediately after it finishes
   against the expected configuration fields. A mismatch that changes an arm
   setting triggers the configuration-mismatch halt before slot 2.
10. Evidence retention: the raw root is new and has no `runs/` before slot 1.
    The operator saves per-slot logs, runs `satyrn-evals evidence-index` after
    slot 8, records its manifest SHA-256 and file count, and keeps raw evidence
    outside Git. The preflight logs and `stack-commits.json` are in the raw
    root and the preflight directory outside Git.

## Expected limits

- n=4 per arm on one case, one model, and one host gives descriptive deltas
  only. Both arms sample at temperature 0.7 with independent unseeded process
  seeds.
- The historical 22 plain controls had 13.6% invalid trials. One or two invalid
  slots per arm are plausible and change valid-only denominators.
- The 13 checks measure the public Phase 2 contract of this case. They do not
  measure general software quality or Mellum Easy.
- Results apply to Satyrn Agent at `d6a232c` on this Mac Metal host. They do
  not apply to Pi or to extensions and guards.
- Local cloud cost is zero. Wall time and token counts are the cost evidence.
