# LP.5c acceptance verification and completion enforcement results

- Date: 2026-12-28
- Status: preregistered n=8 block completed. All 24 slots wrote
  `result.json`; no missing record; no configuration mismatch at the end.
- Related records: [LP.5c spec](../specs/2026-12-28-lp5c-acceptance-verification-design.md),
  [LP.5c plan](../plans/archive/2026-12-28-lp5c-acceptance-verification.md),
  [LP.5c preregistration](2026-12-28-lp5c-acceptance-verification-preregistration.md),
  [Acceptance verification](../acceptance-verification.md),
  [LPE Easy collection lesson](../lessons/easy/lpe-easy-collection.md), and
  [Scorecard](../scorecard.md).
- Fresh raw root: `localpowers-evidence/lp5c-acceptance-n8` from
  `~/projects/satyrn`, outside Git
- Raw manifest: `localpowers-evidence/lp5c-acceptance-n8.manifest.jsonl`,
  SHA-256
  `5a850e44130420c7f83856bb04b60820319e2863f1baffd4ad29f0cd6529d576`,
  76,440 files
- Analysis script and logs:
  `localpowers-evidence/lp5c-acceptance-n8-preflight/`, outside Git

The fixed sample has 24 fresh trials: 8 slots per arm in the fixed order
`ABC BCA CAB CBA ACB BAC ABC CBA`. Each slot ran one at a time with
`--runs 1` into the one fresh root. No slot is missing. Six slots are
mechanically invalid and stay in the fixed denominator of 8; none is
replaced. All 24 per-slot configuration checks pass. Local cloud cost is
zero; wall time and token counts are the cost evidence.

## Configuration identities

All arms use the base Phase 2 instruction (artifact SHA-256
`61fe49eb593b4698560601e41459b71c40b08cf471f76deb620da31ae008f41f`),
`--no-context-files --no-skills`, `--remediations none`, the default tool set,
default `LLMCompaction`, and no extension, skill, guard, completion follow-up,
tool allowlist, compaction override, or applied model profile. All arms leave
`--apply-model-profile`, `--tool-allowlist`,
`--compaction-keep-recent-tokens`, and `--completion-followups` off.

| Item | Arm A: base control | Arm B: acceptance control | Arm C: acceptance gate |
| --- | --- | --- | --- |
| Arm label | `LP5c base control` | `LP5c acceptance control` | `LP5c acceptance gate` |
| Case id | `agentclinic-workshop-01-complaints-board` | `agentclinic-workshop-01-complaints-board-lp5c-acceptance` | `agentclinic-workshop-01-complaints-board-lp5c-acceptance` |
| Case hash | `b3d9f11260ef` | `b742a6974dbf` | `b742a6974dbf` |
| Acceptance file digest | none | `d9e24ad5e005` | `d9e24ad5e005` |
| Acceptance command digest | none | `88736811bf29` | `88736811bf29` |
| `inputs_sha256` | `a43533385272` | `c37b80a6c493` | `c37b80a6c493` |
| `command_sha256` | `7b61b651efd7` | `019c6719dcf5` | `aefae2c506d1` |
| Effective `effective_sha256` prefix | `957eea44dda7` | `b70b53404319` | `7f424c4e764c` |
| Gate flags | none | none | `--require-verification --acceptance-goal` |
| Runtime policy block | absent | absent | `acceptance_verification` |
| Gate capabilities | absent | absent | `acceptance_verification_hooks`, `require_verification`, `acceptance_goal` |

The model is `satyrn-local/ternary-bonsai-2-9b`, weights SHA-256
`7a89ab48f5038c704480f60781f9b8d4035351f5f6beb7d11fad80001fde23f9`, model
profile SHA-256
`dbd52e6e4bdad767caa4ed56f5ace629c3f12b6488c13b6ee352fc1ea93957c5`, host
profile SHA-256
`656b661bdcc38ecd35f992c421f525441600128b733ea1da933ebca4bde0345a`.
Runtime sampling is `temperature 0.7`, `top_p 0.8`, `top_k 20`, `min_p 0.0`,
`presence_penalty 1.5`, thinking `off`, with independent per-process seeds.

The stack stays fixed during the slots: Satyrn Evals integration
`599f145d802a` (support `82db4d9` and case `599f145`), Satyrn Agent
`63427f70a3f5`, ds4-py `45170e252398`, and installed public ds4-py `fb813a8`.
All three worktrees stayed clean. The Localpowers commit changed only by the
documented pre-slot-2 erratum below.

## Fixed sample

The gate column shows `redirect N, goal A N, R N, E N` for
`verification_redirects`, `goal_accepts`, `goal_rejections`, and
`goal_exhaustions`.

| Slot | Arm | Run | Status | Mechanical | Checks | False completion | Gate | Turns | Tokens | Wall |
| ---: | --- | --- | --- | --- | ---: | --- | --- | ---: | ---: | ---: |
| 1 | A | `pydantic-evals-20261228T185126Z-d4b547` | failed | valid | 7/13 | yes | redirect 0, goal A 0, R 0, E 0 | 63 | 27,401 | 288.0s |
| 2 | B | `pydantic-evals-20261228T190204Z-9ebc27` | failed | valid | 7/13 | yes | redirect 0, goal A 0, R 0, E 0 | 53 | 20,865 | 150.7s |
| 3 | C | `pydantic-evals-20261228T190437Z-8422f8` | passed | valid | 13/13 | no | redirect 0, goal A 1, R 0, E 0 | 139 | 74,795 | 612.3s |
| 4 | B | `pydantic-evals-20261228T191453Z-bfb501` | failed | valid | 7/13 | yes | redirect 0, goal A 0, R 0, E 0 | 86 | 36,633 | 332.4s |
| 5 | C | `pydantic-evals-20261228T192029Z-409967` | failed | valid | 8/13 | yes | redirect 0, goal A 1, R 0, E 0 | 81 | 40,782 | 358.1s |
| 6 | A | `pydantic-evals-20261228T192630Z-3d4280` | failed | valid | 11/13 | yes | redirect 0, goal A 0, R 0, E 0 | 88 | 36,902 | 325.7s |
| 7 | C | `pydantic-evals-20261228T193158Z-6ec45c` | passed | valid | 13/13 | no | redirect 0, goal A 1, R 0, E 0 | 56 | 26,264 | 196.5s |
| 8 | A | `pydantic-evals-20261228T193518Z-f3ee7c` | failed | valid | 7/13 | yes | redirect 0, goal A 0, R 0, E 0 | 47 | 18,472 | 196.8s |
| 9 | B | `pydantic-evals-20261228T193838Z-5fb655` | failed | valid | 8/13 | yes | redirect 0, goal A 0, R 0, E 0 | 90 | 43,723 | 553.2s |
| 10 | C | `pydantic-evals-20261228T194754Z-4b40fb` | stopped | invalid | 8/13 | no | redirect 0, goal A 0, R 0, E 0 | 197 | 118,750 | 1,213.1s |
| 11 | B | `pydantic-evals-20261228T200810Z-dfcf6f` | agent_failed | invalid | 8/13 | no | redirect 0, goal A 0, R 0, E 0 | 93 | 49,721 | 411.2s |
| 12 | A | `pydantic-evals-20261228T201504Z-51fad8` | agent_failed | invalid | 0/13 | no | redirect 0, goal A 0, R 0, E 0 | 200 | 58,751 | 821.7s |
| 13 | A | `pydantic-evals-20261228T202849Z-b48a9b` | passed | valid | 13/13 | no | redirect 0, goal A 0, R 0, E 0 | 37 | 14,310 | 88.3s |
| 14 | C | `pydantic-evals-20261228T203020Z-be6afe` | passed | valid | 13/13 | no | redirect 0, goal A 1, R 0, E 0 | 71 | 39,036 | 256.2s |
| 15 | B | `pydantic-evals-20261228T203439Z-72d8e6` | passed | valid | 13/13 | no | redirect 0, goal A 0, R 0, E 0 | 40 | 17,280 | 140.4s |
| 16 | B | `pydantic-evals-20261228T203703Z-6dd9bf` | passed | valid | 13/13 | no | redirect 0, goal A 0, R 0, E 0 | 54 | 18,550 | 179.0s |
| 17 | A | `pydantic-evals-20261228T204005Z-5c73fe` | failed | valid | 9/13 | yes | redirect 0, goal A 0, R 0, E 0 | 49 | 18,002 | 162.4s |
| 18 | C | `pydantic-evals-20261228T204250Z-09baaa` | passed | valid | 13/13 | no | redirect 1, goal A 2, R 0, E 0 | 75 | 24,777 | 218.2s |
| 19 | A | `pydantic-evals-20261228T204632Z-6afcdf` | failed | valid | 11/13 | yes | redirect 0, goal A 0, R 0, E 0 | 69 | 28,646 | 213.5s |
| 20 | B | `pydantic-evals-20261228T205008Z-27a717` | agent_failed | invalid | 6/13 | no | redirect 0, goal A 0, R 0, E 0 | 200 | 47,424 | 501.3s |
| 21 | C | `pydantic-evals-20261228T205833Z-d9b53a` | agent_failed | invalid | 9/13 | no | redirect 0, goal A 0, R 0, E 0 | 200 | 51,673 | 585.9s |
| 22 | C | `pydantic-evals-20261228T210822Z-dc64c2` | passed | valid | 13/13 | no | redirect 0, goal A 1, R 0, E 0 | 51 | 22,888 | 163.0s |
| 23 | B | `pydantic-evals-20261228T211108Z-a65451` | agent_failed | invalid | 8/13 | no | redirect 0, goal A 0, R 0, E 0 | 200 | 79,473 | 929.9s |
| 24 | A | `pydantic-evals-20261228T212642Z-e42be6` | passed | valid | 13/13 | no | redirect 0, goal A 0, R 0, E 0 | 108 | 49,073 | 483.2s |

## Arm summary

| Measure | Arm A: base control | Arm B: acceptance control | Arm C: acceptance gate |
| --- | ---: | ---: | ---: |
| Fixed-sample valid passes | 2/8 (25.0%) | 2/8 (25.0%) | 5/8 (62.5%) |
| Valid-only passes | 2/7 (28.6%), `n_valid=7`, `n_invalid=1` | 2/5 (40.0%), `n_valid=5`, `n_invalid=3` | 5/6 (83.3%), `n_valid=6`, `n_invalid=2` |
| All-record 13/13 scores | 2/8 | 2/8 | 5/8 |
| All-record checks | 71/104 (68.3%) | 70/104 (67.3%) | 90/104 (86.5%) |
| Valid-only checks | 71/91 (78.0%) | 48/65 (73.8%) | 73/78 (93.6%) |
| False completions | 5 (slots 1, 6, 8, 17, 19) | 3 (slots 2, 4, 9) | 1 (slot 5) |
| Gate false accepts | 0 | 0 | 1 (slot 5) |
| Missing records | 0 | 0 | 0 |
| Invalid records | 1 | 3 | 2 |
| Turns median (all / valid) | 66.0 / 63 | 88.0 / 54 | 78.0 / 73.0 |
| Tool calls median (all / valid) | 65.0 / 62 | 87.0 / 53 | 76.5 / 71.5 |
| Tokens input median (all / valid) | 16,046.5 / 15,521 | 19,766.0 / 14,379 | 27,540.5 / 24,934.0 |
| Tokens output median (all / valid) | 10,165.5 / 8,451 | 15,427.5 / 7,678 | 9,875.0 / 9,411.5 |
| Total tokens median (all / valid) | 28,023.5 / 27,401 | 40,178.0 / 20,865 | 39,909.0 / 32,650.0 |
| Total tokens min to max | 14,310 to 58,751 | 17,280 to 79,473 | 22,888 to 118,750 |
| Wall median (all / valid) | 250.8s / 213.5s | 371.8s / 179.0s | 307.1s / 237.2s |
| Wall min to max | 88.3s to 821.7s | 140.4s to 929.9s | 163.0s to 1,213.1s |
| Tool errors total | 15 | 21 | 26 |
| Compactions total | 14 | 20 | 26 |
| Out-of-layout files | 1 | 5 | 9 |
| Pytest commands total | 67 | 64 | 100 |
| Trials with in-process `TestClient` | 8/8 | 8/8 | 8/8 |
| Trials with `follow_redirects=False` | 0/8 | 0/8 | 0/8 |
| Trials with out-of-scope routes | 0/8 | 0/8 | 0/8 |

The block elapsed time from slot 1 start to slot 24 end is 9,800.0 s (2 h
43 min 20 s). The sum of trial wall seconds is 2,579.6 s for A, 3,198.0 s
for B, and 3,603.3 s for C (total 9,380.9 s). Local cloud cost is zero.

## Gate and acceptance evidence

Arm C has 7 `acceptance_check` events across 6 valid slots: 7 passed, 0
failed, 0 timed out, 0 digest failures. Check durations are 0.429 s to
0.509 s. Arm C has 1 `verification_redirect` (slot 18), 0
`completion_unverified`, 7 `goal_accepts`, 0 `goal_rejections`, and 0
`goal_exhaustions`. In slot 18, the first public acceptance check passed and
Goal accepted at event 305. The only `verification_redirect` followed at event
306. A second acceptance check passed and Goal accepted after that redirect.
The redirect did not repair a failed public check or a defect. Slot 5 has 1
accepted completion check but failed 5 hidden grader checks, so it is a gate
false accept. All 24 configuration checks pass;
arm C records the acceptance policy block and the three gate capability ids.
Arms A and B record no gate flags, no gate capability ids, and zero gate
events.

The Goal rejection, exhaustion, timeout, and digest-change paths are covered
by model-free and scripted tests, but no counted trial triggered them. The
positive gate-event condition rests on the one verification redirect. Goal
never rejected an output in the counted block.

Slot 5 shows the public-check trust limit: the workspace contained both a
`models.py` module and a `models/` package. The public acceptance check
imported `models` by module name and read the package, while the hidden grader
loaded `models.py` by path. The public check passed and the hidden grader
failed five checks. The gate cannot see hidden grader files.

## Failures, quality, and invalids

Invalid slots and causes:

- Slot 10, arm C: `stopped`, exit 124 at the 1,200-second agent wall limit,
  8/13 checks. It stays in the fixed denominator.
- Slot 11, arm B: `agent_failed`, exit 1, parser error, 8/13 checks.
- Slot 12, arm A: `agent_failed`, exit 1, 200-request limit, 0/13 checks.
- Slot 20, arm B: `agent_failed`, exit 1, 200-request limit, 6/13 checks.
- Slot 21, arm C: `agent_failed`, exit 1, 200-request limit, 9/13 checks.
- Slot 23, arm B: `agent_failed`, exit 1, 200-request limit, 8/13 checks.

No slot has a cleanup, proxy, hardware, verifier, or engine fault. Cleanup is
complete in every slot. Per-check failure counts out of 8 slots:

| Check short name | A failures | B failures | C failures |
| --- | ---: | ---: | ---: |
| `test_home_has_html5_doctype` | 1 | 0 | 0 |
| `test_home_html_element_declares_english_language` | 1 | 0 | 0 |
| `test_home_navbar_has_brand_and_links` | 1 | 0 | 0 |
| `test_home_returns_200_and_tagline` | 1 | 0 | 0 |
| `test_complaint_constructs_positionally` | 5 | 3 | 0 |
| `test_complaint_gets_own_timezone_aware_timestamp` | 5 | 3 | 1 |
| `test_complaints_board_cards_show_agent_name_text_and_date` | 4 | 6 | 3 |
| `test_complaints_board_has_heading` | 1 | 3 | 1 |
| `test_complaints_board_keeps_shared_layout` | 1 | 3 | 1 |
| `test_complaints_board_returns_200` | 1 | 3 | 1 |
| `test_complaints_board_shows_one_card_per_complaint` | 4 | 6 | 3 |
| `test_complaints_list_is_module_level_seeded_three_to_five` | 4 | 3 | 2 |
| `test_seeded_complaints_include_scope_creep_never_ends` | 4 | 4 | 2 |

## Decision rule

- All 24 configuration tests pass.
- Arm C has 5 fixed-sample valid passes against arm B 2: +3, which is at
  least the preregistered +2 threshold.
- Arm C has 1 false completion against arm B 3: fewer, as required.
- A gate event exists: arm C has 1 `verification_redirects` and the gate
  capability is registered.

The preregistered decision rule returns a **positive** result. The result
also states its limit: the single redirect is the only gate event, Goal had
no rejections or exhaustions, and slot 5 is a gate false accept. There is no
significance claim, rate estimate, or general Easy claim. The block does not
pool with any earlier block.

Arm A compared with arm B is descriptive for the public acceptance case
change: A fixed passes 2/8 and B 2/8; A false completions 5 and B 3; A valid
checks 71/91 and B 48/65. The matched gate comparison is C against B.

## Preflight erratum and follow-up

Slot 1 ran and wrote a complete record. The per-slot checker then halted the
block because a mistranscribed instruction artifact digest in the preflight
identity file expected `3161711a...`. The committed instructions and the slot
1 artifact hash to `61fe49eb...`, which matches the LPE n8 record. No halt
field mismatched. The checker expected value was corrected before slot 2; the
original false-halt logs remain in the preflight directory as
`slot-1-false-halt-*` and `slot-1.config-check.false-halt.json`. Slot 1 stays
in the fixed sample; no slot was replaced or repeated.

Follow-up for future cycles: generate preflight identity files automatically
from the qualified case manifests and loaded case data. Do not hand-enter
expected digests, so they cannot be mistranscribed. Also make the public
acceptance check load `models.py` by path, or fail on a module/package layout
conflict, so a shadowing `models/` package cannot pass the public check while
the hidden grader reads `models.py`.

## Limits

- n=8 per arm on one case, one model, and one host gives descriptive deltas
  only. Both control arms sample at temperature 0.7 with independent
  unseeded seeds.
- Six slots are invalid (A 1, B 3, C 2) and stay in the fixed denominator.
  Valid-only and fixed-sample rates differ, so report both.
- The public acceptance check is visible and changes the task materials. Arm A
  and arm B measure that change separately.
- The gate checks public contract behavior and cannot examine hidden grader
  files. Slot 5 is a gate false accept.
- Results apply only to the recorded Satyrn Agent and Satyrn Evals commits on
  this Mac Metal host. They do not apply to Pi or other cases.
- The next roadmap cycle is LP.5d loop recovery and budget management. The
  gate arm still has a wall-limit invalid and a request-limit invalid, and a
  later gate experiment should exercise the Goal rejection and exhaustion
  path and repair the public check module-path gap.

## Post-results corrections (2026-12-29)

Five review corrections are closed in [E-03 LP5c corrections](2026-12-29-e03-lp5c-corrections.md).
They fix Goal exhaustion classification, the slot 18 narrative, digest
separation and preflight identity generation, the public-check `models.py`
contract, and the public preregistration account identifier. The fixed sample,
slot 1 erratum, original result files, decision rule, and positive verdict did
not change.

## Dated correction (2026-12-29)

The paragraph above says that five corrections closed. A later review reopened
only the Goal exhaustion classification part of E-03. Items 2 through 5 stay
closed. The original sample, public records, validity, costs, decision rule,
and positive verdict do not change. Read the dated correction in
[E-03 LP5c corrections](2026-12-29-e03-lp5c-corrections.md#dated-correction-2026-12-29).
Regrades stay separate from original scores and keep original validity and
costs.
