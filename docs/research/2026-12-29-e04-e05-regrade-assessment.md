# E-04 and E-05 paired regrade assessment

- Date: 2026-12-29
- Status: completed paired offline regrade. The first review stopped before
  execution at `a515d85` because of contract false negatives. The repair is
  integrated at `7e90951`, and the paired regrade completed over 271 retained
  submissions. No original public record, validity label, or cost changed.
- Related records: [E-04 CUDA controls results](2026-12-29-e04-cuda-controls-results.md),
  [E-05 Easy lesson repeats results](2026-12-29-e05-easy-lesson-repeats-results.md),
  [E-04 preregistration](2026-12-28-e04-cuda-controls-preregistration.md),
  [E-05 preregistration](2026-12-29-e05-easy-lesson-repeats-preregistration.md),
  [reporting CLI](../reporting-cli.md), and the
  [local integration fixes continuation](2026-12-29-satyrn-local-integration-fixes-continuation.md).
- Satyrn Evals review target: integration worktree at `a515d85`.
- Satyrn Evals completed regrade target: integration worktree at `7e90951`.
- Local evidence root: `localpowers-evidence/regrade-2026-12-29`
- Evidence manifest: `localpowers-evidence/regrade-2026-12-29.manifest.jsonl`,
  SHA-256 `80ce265ef0983e8656e0014e69ad9e72c5823652731bb7c19bf8ef83f99d95bc`,
  15,053 files.

## Completed paired regrade

After the Easy contract repair integrated at `168c304` and `7e90951`, the
regrade ran offline over the retained workspaces in
`localpowers-evidence/regrade-2026-12-29/regrade/`.

- Completed: 271 of 272 retained submissions.
- Missing: E-05 slot 111 (`pydantic-evals-20261229T063251Z-cbb73d`) has a
  partial verifier workspace.
- Counted E-04/E-05 coverage: 223 of 224 submissions. E-04 completed 32, and
  E-05 completed 191.
- Original validity labels, costs, denominators, case IDs, and hashes stay
  unchanged. Regrades remain separate.
- Valid original pass counts: E-04 13 unchanged, E-05 33 changes to 32, Mac n=4
  4 unchanged, Mac n=8 8 unchanged, and LP.5c 9 unchanged.
- One valid original pass changes to failed:
  `pydantic-evals-20261229T054519Z-f03679` (E-05 LPE8 control). It uses a fixed
  epoch timestamp, so the timezone check now fails.
- Original invalid submissions stay invalid. Two Mac n=8 invalid trials
  (`pydantic-evals-20261228T165408Z-746a28` and
  `pydantic-evals-20261228T170740Z-4dcd3b`) have all 13 checks passed on
  regrade, but they earn no valid pass.
- Of the 29 static-review flags, 25 resolve. Four remain genuine failures:
  `9842f0` seed count, `f7b04c` timestamp, `b9efec` seed count, and `f03679`
  timestamp. All 5 LP.5c flags and both Mac n=4 flags resolve.
- 48 retained submissions have changed check statuses. The static AST checks
  can pass checks when a runtime import error originally failed them, and some
  invalid or failed trials gain passing seed or scope checks while still failing
  overall.

## Grader isolation review

The review covered the complaints-board grader in
`cases/agentclinic-workshop-01-complaints-board/grader/`, its derived
complaints-board copies, and the `agentclinic-medium-r2` grader at `a515d85`.

The isolation properties hold:

- Trusted pytest reads `models.py` with `ast` and `Path.read_text`. It does not
  import or execute workspace modules. It does not add the workspace to
  `sys.path`.
- Page, form, redirect, status, and identity observations use the HTTP
  interface through `httpx`. The application runs in a separate application
  workspace copy. The verifier reads a separate verifier workspace copy.
- `verifier_paths` builds the shared verifier tree for fixture proof and
  trials. The application and verifier copies stay isolated from the source
  workspace and from each other.
- The focused Satyrn Evals isolation tests passed at `a515d85`. The tests
  cover the hostile `models.py` marker and the early application exit. The
  reproduction files are in the local evidence root.

## Correctness gap in the Easy static contract

The Easy instruction requires `Complaint(agent_name, text)` positional
construction and one fresh timezone-aware `timestamp` per instance. It does
not require dataclass syntax. The corrected complaints-board grader replaces
runtime behavior checks with static `ast` checks. The static checks reject
valid retained implementations that the original grader accepted.

The review reproduced four false negatives against isolated copies with the
corrected grader. No source workspace changed.

| Run | Original result | Corrected grader changed check | Valid behavior that the static helper misses |
| --- | --- | --- | --- |
| `pydantic-evals-20261228T190437Z-8422f8` | passed, valid, 13/13 | `test_complaint_constructs_positionally`, `test_complaint_gets_own_timezone_aware_timestamp` | A Pydantic `Complaint` class uses `Field(default_factory=now_utc)` and an `__init__(*args, **kwargs)` wrapper that accepts the two positional arguments. |
| `pydantic-evals-20261228T144922Z-25b489` | passed, valid, 13/13 | `test_complaint_gets_own_timezone_aware_timestamp` | A plain class sets a fresh aware timestamp with `date.today()`, `datetime.combine(...)`, and `.astimezone(timezone.utc)`. The helper accepts only a `.now(...)` call. |
| `pydantic-evals-20261228T144656Z-a0788a` | failed, valid, 9/13 | `test_complaint_gets_own_timezone_aware_timestamp` | A plain class stores `now = datetime.now(timezone.utc)` in a local variable and assigns `self.timestamp = now`. The helper does not resolve the local alias. |
| `pydantic-evals-20261229T033320Z-80b3d6` | passed, valid, 13/13 | `test_complaint_gets_own_timezone_aware_timestamp` | A Pydantic class sets `timestamp` with `object.__setattr__(self, "timestamp", datetime.now(timezone.utc))`. The helper does not recognize this assignment form. |

The static screen over the retained submissions finds more equivalent forms,
including `__new__` construction, a `timestamp` property, `setattr` module
seeding, `_complaints.copy()` aliases, and helper functions for seeds. The
The screen flags 29 submissions where the new static helper rejects at least
one original passed check. The counted E-04 and E-05 blocks contain 22 of
these submissions. The Mac n=4 block contains 2. The LP5c block contains 5.
The screen does not decide whether every flag is a false negative. The four
reproduced cases above are confirmed false negatives. The LP5c false negative
changes a recorded 13/13 passing trial in the original positive verdict.

## Decision

Stop the paired regrade before it runs. A full regrade with these static
helpers can replace original passes with false failures. It cannot give a
trustworthy paired assessment. Do not revert the isolation integration
silently. The repair belongs in Satyrn Evals. The Easy contract needs a safe
behavioral check in an isolated environment, or a static check that covers
these equivalent implementations without executing workspace code in trusted
pytest. Add retained-form regressions and run the full regrade after the
repair.

No completed regrade grade changed. The table below records the static review
flags for the counted blocks. These are review findings, not new grades.

| Run | Arm | Check that passed and the static helper rejects |
| --- | --- | --- |
| `pydantic-evals-20261229T033050Z-9842f0` | E-04 C pax plain | `test_complaints_list_is_module_level_seeded_three_to_five` |
| `pydantic-evals-20261229T033320Z-80b3d6` | E-04 D pax collection | `test_complaint_gets_own_timezone_aware_timestamp` |
| `pydantic-evals-20261229T033817Z-c5570d` | E-04 A stock plain | `test_complaints_list_is_module_level_seeded_three_to_five` |
| `pydantic-evals-20261229T034401Z-f7b04c` | E-04 A stock plain | `test_complaint_gets_own_timezone_aware_timestamp` |
| `pydantic-evals-20261229T034551Z-b1693d` | E-04 B stock collection | `test_complaints_list_is_module_level_seeded_three_to_five` |
| `pydantic-evals-20261229T034953Z-6bf487` | E-04 D pax collection | `test_complaint_gets_own_timezone_aware_timestamp` |
| `pydantic-evals-20261229T040624Z-7591dc` | E-04 D pax collection | `test_complaint_gets_own_timezone_aware_timestamp` |
| `pydantic-evals-20261229T040757Z-3ab871` | E-04 A stock plain | `test_complaint_gets_own_timezone_aware_timestamp` |
| `pydantic-evals-20261229T045024Z-ae650c` | E-05 LPE2 control | `test_complaint_gets_own_timezone_aware_timestamp` |
| `pydantic-evals-20261229T051312Z-816b23` | E-05 LPE5 control | `test_complaint_gets_own_timezone_aware_timestamp` |
| `pydantic-evals-20261229T051503Z-610a02` | E-05 LPE12 follow-ups | `test_complaint_gets_own_timezone_aware_timestamp` |
| `pydantic-evals-20261229T051647Z-ae4cff` | E-05 LPE2 layout | `test_complaint_gets_own_timezone_aware_timestamp` |
| `pydantic-evals-20261229T051801Z-b9efec` | E-05 LPE9 no-bend | `test_complaints_list_is_module_level_seeded_three_to_five` |
| `pydantic-evals-20261229T053354Z-2973f9` | E-05 LPE5 control | `test_complaint_gets_own_timezone_aware_timestamp` |
| `pydantic-evals-20261229T053800Z-dede99` | E-05 LPE1 facts | `test_complaint_gets_own_timezone_aware_timestamp` |
| `pydantic-evals-20261229T054519Z-f03679` | E-05 LPE8 control | `test_complaint_gets_own_timezone_aware_timestamp` |
| `pydantic-evals-20261229T054548Z-3e728c` | E-05 LPE6 control | `test_complaint_gets_own_timezone_aware_timestamp` |
| `pydantic-evals-20261229T060054Z-d2204c` | E-05 LPE2 control | `test_complaint_gets_own_timezone_aware_timestamp` |
| `pydantic-evals-20261229T060347Z-7f3e58` | E-05 LPE1 control | `test_complaints_list_is_module_level_seeded_three_to_five`, `test_seeded_complaints_include_scope_creep_never_ends` |
| `pydantic-evals-20261229T062139Z-779a7c` | E-05 LPE5 control | `test_complaint_gets_own_timezone_aware_timestamp` |
| `pydantic-evals-20261229T063055Z-e1d783` | E-05 LPE3 developer frame | `test_complaint_gets_own_timezone_aware_timestamp` |
| `pydantic-evals-20261229T064500Z-9d428e` | E-05 LPE8 scope in-process | `test_complaints_board_shows_one_card_per_complaint`, `test_complaints_board_cards_show_agent_name_text_and_date`, `test_complaints_list_is_module_level_seeded_three_to_five`, `test_seeded_complaints_include_scope_creep_never_ends` |

## Retained evidence and coverage

The review extracted retained workspaces, public records, and worker plans into
the new local evidence root. The root stays outside Git.

| Block | Public records | Extracted workspaces | Workspace digest evidence | Completed regrades |
| --- | ---: | ---: | --- | ---: |
| E-04 CUDA counted | 32 | 32 | No launch or final digest files. Identity uses the archive run path and summary link. | 32 of 32 |
| E-05 Easy repeats | 192 | 192 | 191 final workspace digests match. Slot 111 has a partial verifier snapshot and a digest mismatch. | 191 of 192 |
| Mac `lpe-easy-collection-n4` | 8 | 8 | No launch or final digest files. | 8 of 8 |
| Mac `lpe-easy-collection-n8` | 16 | 16 | No launch or final digest files. | 16 of 16 |
| LP.5c `lp5c-acceptance-n8` | 24 | 24 | No launch or final digest files. | 24 of 24 |

The review inventoried 272 retained submissions. The extracted set holds 224
counted E-04 and E-05 submissions. It also holds 48 Mac collection and LP.5c
submissions for review only. Four exploratory roots have a run directory but
no top-level public record. `satyrn-agent-workshop-n6-2026-12-27` has 13 public
records for 14 runs. These roots stay classified separately and out of the
counted coverage claim.

E-05 slot 111 (`pydantic-evals-20261229T063251Z-cbb73d`) has no complete final
workspace snapshot. The archive holds only a partial `verifier-workspace` that
stops inside `.venv`. Its original grade failed at verifier transfer and has
no check observations. It cannot enter a full regrade without a complete
workspace. All other counted E-04 and E-05 submissions have a public record and
a retained workspace.

The completed regrade does not change the original validity labels or costs.
E-04 still has 30 valid and 2 invalid trials. E-05 still has 160 valid and 32
invalid trials. E-04 sampling and seed evidence stays missing. The E-04
approval timing gap stays disclosed. E-05 slot 111 keeps no check observations.

## Scorecards

The original E-04 and E-05 public records now have sanitized scorecard entries
under `scorecards/entries/`. The entries keep the original validity, checks,
and costs. They do not contain regrade grades.

The current scorecard entry schema has no `block_id` grouping key. The entries
keep the block in the arm label. A block-aware summary needs a schema change
and a separate cycle. Keep any future regrade entries separate from these
original entries.

## Evidence layout

- `retained/`: extracted workspaces, public records, worker plans, and worker
  summaries.
- `review/inventory.json`: per-submission identity, digest, original record,
  and static review screen.
- `review/static-discrepancies.json`: static review flags.
- `review/repro-*.json` and `review/logs/`: four isolated corrected-grader
  reproductions that show the false negatives.
- `review/e04-corrected-report.json` and `review/e05-corrected-report.json`:
  corrected measures from the original public records.
- `regrade/results/<run-id>.json`: isolated regrade result for each submission.
- `regrade/results-all.json`, `regrade/summary.json`, and
  `regrade/summary-assessment.json`: regrade outputs and summary.
- `regrade/logs/`: failed check logs from the regrade.
- `regrade_full.py`: local offline regrade script.
- `README.md`: local procedure and review record.
- `continuation-notes.md`: exact notes for the continuation record.

## Remaining work

1. Classify the exploratory roots and the `satyrn-agent-workshop-n6` shortfall
   before any broader historical coverage claim.
2. Add block-aware scorecard support in a separate Localpowers cycle if the
   project needs it.
3. Keep the E-04 sampling, seed, approval timing, and billing gaps and the
   E-05 slot 111 gap visible.
4. Keep the static contract limits visible: a runtime import error can pass a
   static check, and check-level regrades do not replace original validity.
