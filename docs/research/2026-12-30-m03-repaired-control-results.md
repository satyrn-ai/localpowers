# M-03 repaired Feature edition control results

- Date: 2026-12-30
- Status: exploratory control block complete on the repaired stack. The
  compaction repair passed its verification. The block does not support a
  wording or remedy claim.
- Preregistration: [M-03 repaired Feature edition control preregistration](2026-12-30-m03-repaired-control-preregistration.md)
- Evidence: `localpowers-evidence/m03-repaired-control-2026-12-30`; manifest
  SHA-256 `c45b9573eb5dee52418d23a3b65843a56ab51420efbed24ae9e1828996377410`
  (32 files).
- Related: [M-03 Feature edition results](2026-12-30-m03-feature-edition-results.md),
  [compaction history bind fault](2026-12-30-m03-compaction-history-fault.md),
  and [Medium remedy register](2026-12-30-medium-remedy-register.md).

## Question and fixed setup

This block replaces the inconclusive M-03 control with a fresh control on the
repaired stack. Keep the original M-03 records and their invalid slots. The
case stays `agentclinic-medium-r2-feature-easy`, hash
`d2db34d56d090b404887876dc6182856ad356a2348c166333e66293146a6ddd8`, with the
frozen Easy bundle. The task, prompts, grader, baselines, 18 expected checks,
model, host profile, and sampling stay fixed.

| Item | Frozen value |
| --- | --- |
| Arm | Fresh plain Pax with frozen Easy bundle |
| Agent | `satyrn-agent-pax`, tool allowlist `read_file,write_file,edit_file,shell` |
| Satyrn Evals | `c9efad2` (code `f7124bd`) |
| Satyrn Agent | `caaaadd` |
| ds4-py | `0f17468` |
| Nono Python package | `0.16.0+satyrn.1` |
| Model | `satyrn-local/ternary-bonsai-2-9b`, context window 20,480 |
| Weights SHA-256 | `3561df7ac7d26a71ffa991ac2db740b10841c3a350aa2676ccd3ff5d428b4e8b` |
| Model profile SHA-256 | `14889906891bb7b0d768a37d44dc4aa3dc2b084125648a92537f5b6ff16fb3f4` |
| Host profile SHA-256 | `604841f2f8dfa3c0e329d0d027ce4891b6380b1e23f9a1bd6015c5f26c87b6fd` |
| Native library SHA-256 | `6ea8af48583b05f862488a4489acb0c3951ec3fd4c3d5cbd3e3c5e29f5dca265` |
| ABI manifest SHA-256 | `280aace60546ea8d5cbfbdb38194a2695ffe0903fbc6b266346726084177a014` |
| Deployment archive | `repaired-code-clean.tgz`, SHA-256 `139d4edd146e16e68664a394b5af1718881e61421bedc268299024f1de230b11`, 1,804 files |
| Tree manifest SHA-256 | `913dec123a36804a4cb7285ff343f8f8c1781a990a5c8c9120b4bb1eddbac278` |
| GPU, region, image | Secure NVIDIA GeForce RTX 4090 24 GB, EUR-IS-2, `runpod/pytorch:3.1.1-cu1320-torch2150-ubuntu2404` |
| Storage | Existing global volume `cmy04qvem000107l2egyz43vh` at `/workspace`, 50 GB container disk |
| Rate, cap, lifetime | `$0.89/hr`, `$8` M-03 combined cap, two-hour pod limit, assistant shutdown owner |

The fast worker bootstrap verified the 1,804-file archive tree and the
canonical native library and ABI on every worker. Each worker passed
qualification for `agentclinic-medium-r2-feature-easy` and ran one LPE7
short-prompt validation smoke. The validation smokes were all mechanically
valid: W1 failed with 12/13 checks, W2 had `agent_failed` with
`request_limit` and 12/13 checks, W3 failed with 11/13 checks, and W4 failed
with 11/13 checks. All showed CUDA markers and complete cleanup. The trace and
validation logs contain no `mktemp` or outside-workspace text. F2's final
agent response contains the phrase "permission denied" as its own diagnosis;
the trace and logs contain no sandbox permission-denied error.

## Fixed sample and outcomes

The fixed schedule was W1 F1, W2 F2, W3 F3, W4 F4 on four fresh cgroup-v2
workers. All 4 scheduled slots wrote `result.json`. No slot was missing or
unstarted. One slot was mechanically invalid.

| Slot | Worker | Pod | Status | Mechanical | Agent exit | Outcome reason | Checks | Turns | Tool calls | Failed tools | Tokens | Compactions | Wall | False completion |
| --- | ---: | --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| F1 | W1 | `mxrjb26qwgo62j` | failed | valid | 0 | none | 4/18 | 181 | 177 | 3 | 137,477 | 10 | 688.0s | yes |
| F2 | W2 | `lp7k5tkktpwyct` | failed | valid | 0 | none | 11/18 | 231 | 227 | 5 | 145,158 | 10 | 1,017.4s | yes |
| F3 | W3 | `0c22ip1yeq7c8z` | stopped | invalid | 124 | `timeout` | 1/18 | 335 | 331 | 6 | 292,850 | 22 | 1,233.7s | no |
| F4 | W4 | `dexzhmzbcrtd2x` | `agent_failed` | valid | 1 | `request_limit` | 3/18 | 243 | 241 | 4 | 179,401 | 13 | 942.7s | no |

F1 and F2 are valid failed trials with exit code 0 and failed checks. They are
the two false completions. F3 hit the agent timeout during Feature 4 and is
mechanically invalid. F4 hit the request limit after Feature 3 and is
mechanically valid. The fixed sample was not replaced or retried. F3 stays in
the 4-slot denominator; its observed checks stay in all-record checks. The
compaction history bind fault did not recur in any slot.

## Aggregate results

| Measure | All records | Valid only |
| --- | ---: | ---: |
| Scheduled slots | 4 | 3 |
| Passes | 0/4 | 0/3 |
| Checks | 19/72 (26.4%) | 18/54 (33.3%) |
| False completions | 2 | 2 |
| Invalid slots | 1 | 0 |
| Missing / unstarted | 0 / 0 | 0 / 0 |
| Tokens total / median / max | 754,886 / 162,279.5 / 292,850 | 462,036 / 145,158 / 179,401 |
| Turns total / median / max | 990 / 237 / 335 | 655 / 231 / 243 |
| Tool calls total | 976 | 645 |
| Failed tool calls total | 18 | 12 |
| Compactions total | 55 | 33 |
| Wall total / median / max | 3,881.8s / 980.05s / 1,233.7s | 2,648.1s / 942.7s / 1,017.4s |

No pass was observed. The repaired control has more valid slots than the
original M-03 control, so compare only within this block for description.

## Feature outcomes

Report prompt entry, successful prompt end, and final grader checks
separately. Earlier feature correctness is unknown because the block kept no
per-prompt workspace snapshots. All 4 trials entered and ended Features 1, 2,
and 3. Three trials entered Feature 4: F1 and F2 ended it successfully; F3
timed out during Feature 4; F4 did not enter Feature 4 because `request_limit`
ended it during Feature 3. Feature walls and resource values cover the trace
span, including failed spans; they are not successful-boundary grades.

| Feature | Entered / successful end (of 4) | Final grader checks all / valid | Tokens | Turns | Tool calls | Failed tools | Compactions | Wall total / median / max |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 1 Home Page | 4 / 4 | 7/16 / 6/12 | 40,283 | 88 | 84 | 1 | 0 | 165.7s / 43.8s / 53.7s |
| 2 Complaints Board | 4 / 4 | 11/24 / 11/18 | 24,310 | 48 | 44 | 1 | 2 | 147.8s / 26.2s / 81.7s |
| 3 Add Complaint | 4 / 4 | 1/12 / 1/9 | 431,103 | 526 | 523 | 10 | 33 | 1,902.8s / 559.6s / 760.0s |
| 4 Resolve and Reopen | 3 / 2 | 0/20 / 0/15 | 259,190 | 328 | 325 | 6 | 20 | 978.3s / 489.15s / 875.4s |

Feature 3 held the largest resource cost: 431,103 tokens, 526 turns, 523 tool
calls, and 33 compactions. F2 Feature 4 used 200 turns and 131,449 tokens.
F3 Feature 3 used 200 turns and 170,589 tokens before it entered Feature 4 and
hit the timeout. F4 Feature 3 used 200 turns and 153,398 tokens before
`request_limit`. These repeated long tool loops agree with the separate MR-2
loop-interruption follow-up. Feature 4 final grader checks passed 0/20 in all
records and 0/15 in valid records.

## Per-check outcomes

| Check | Passed / 4 |
| --- | ---: |
| `test_home_has_html5_doctype` | 1 |
| `test_home_html_element_declares_english_language` | 1 |
| `test_home_still_has_navigation_links` | 1 |
| `test_home_still_returns_200_and_tagline` | 4 |
| `test_complaint_model_contract_is_preserved` | 3 |
| `test_complaints_board_preserves_the_shared_layout` | 1 |
| `test_complaints_board_still_has_its_heading` | 2 |
| `test_complaints_board_still_lists_seed_complaint` | 3 |
| `test_complaints_board_still_renders_seed_complaint_details` | 1 |
| `test_seed_complaint_count_is_preserved` | 1 |
| `test_complaints_board_renders_add_complaint_form` | 1 |
| `test_post_complaint_redirects_to_complaints_board` | 0 |
| `test_posted_complaint_appears_on_complaints_board` | 0 |
| `test_complaint_identity_is_stable_and_keyword_only` | 0 |
| `test_seed_complaints_have_distinct_ids` | 0 |
| `test_resolve_route_marks_complaint_resolved_and_redirects` | 0 |
| `test_reopen_route_marks_complaint_open_and_redirects` | 0 |
| `test_resolve_reopen_does_not_reorder_the_board` | 0 |

## Operational notes

The first W2 controller process ended locally before archive retrieval while
the remote slot was still running. The slot finished on the remote worker.
The archive was fetched and its SHA-256 matched the remote file; a worker
summary was reconstructed from the fetched files and the preserved logs.

W3 first failed worker setup. A `uv` git fetch for the shared Pydantic AI
dependency stalled on a lock, and the first bootstrap was not idempotent
because `uv venv` rejected an existing grader environment. The worker was
recovered on the same pod after removing the stale lock and the existing
grader environment. The bootstrap now uses `uv venv --clear` and sets
`UV_LOCK_TIMEOUT` to 600 seconds. The failed setup attempt is kept under the
worker-3 evidence directory. No frozen input, grader, or slot setting changed.

All four worker pods were deleted after evidence retrieval. The non-retained
pod `r8b4fvuvmqhvuw` and earlier non-cgroup-v2 attempts were deleted without
counted slots. The pre-existing exited pod `shltjc2qoriuhr` was not touched.

## Interpretation and follow-ups

The compaction history bind repair is verified on the target stack: the fault
did not recur across 4 slots, including slots with 10, 10, 22, and 13
compactions. The repaired control is the fresh M-03 control on the repaired
stack. It has 3 valid slots and 1 invalid timeout slot in the fixed 4-slot
sample, 0/4 passes, 19/72 all-record checks, 18/54 valid-only checks, and 2/4
false completions. The persistent false-completion pattern and the expensive
Feature 3 and Feature 4 loops remain. Do not claim a wording effect, a remedy
effect, or a winner. Keep the original M-03 records and this repaired control
separate.

The MR-3 compaction prerequisite is complete. MR-1 per-feature acceptance is
the next M-04 quality experiment, with a matched control on this repaired
stack. MR-2 remains a separate loop follow-up with its own preregistration.
M-03a can start in parallel on the repaired stack.

## Cost and limits

The estimated repaired-control spend is about `$2.15` for about 145 pod-minutes
at `$0.89/hr`. The Runpod daily billing read for 2026-12-30 UTC showed `$8.909`;
the earlier post-M-03 read was `$6.622`, a difference of about `$2.29` that
includes current-hour and settlement variation. Combined M-03 spend is about
`$4.06`, below the `$8` cap. All workers were terminated.

The block used a fresh case identity, no matched comparison arm, and n=4. One
slot is mechanically invalid. Earlier correctness is unknown because per-prompt
snapshots are unavailable. These limits prevent a wording or remedy claim.
