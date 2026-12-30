# M-03 post-fix Feature edition control results

- Date: 2026-12-30
- Status: exploratory control block complete on the full post-fix stack.
  The Bonsai presence-window repair and the compaction-vision repair are both
  verified live. No wording, remedy, or winner claim is made.
- Preregistration: [M-03 post-fix Feature edition control preregistration](2026-12-30-m03-presence2-control-preregistration.md)
- Evidence: `localpowers-evidence/m03-presence2-control-2026-12-30`;
  manifest SHA-256
  `f71e71f16f732fccc91279e276b4d3443034d620ac42609ad3e27a522b0889f9`
  (32 files).
- Related: [F4 compaction-vision false positive fix](2026-12-30-f4-compaction-vision-fix.md),
  [M-03 presence-repaired control results](2026-12-30-m03-presence-repaired-control-results.md),
  and [Bonsai 2 9B presence-window repair](2026-12-30-bonsai-presence-window-repair.md).

## Question and fixed setup

This block runs the next four-slot plain Pax control on
`agentclinic-medium-r2-feature-easy` with the frozen Easy bundle. It includes
the presence-window repair at Agent `3a7a775` and native library
`6451555d...`, plus the compaction-vision repair at ds4-py `4f89b08`. The case
hash is
`d2db34d56d090b404887876dc6182856ad356a2348c166333e66293146a6ddd8`.

| Item | Frozen value |
| --- | --- |
| Arm | Fresh plain Pax with frozen Easy bundle |
| Agent | `satyrn-agent-pax`, tool allowlist `read_file,write_file,edit_file,shell` |
| Satyrn Evals | `4b25636` (code `f7124bd`) |
| Satyrn Agent | `3a7a775` |
| ds4-py | `4f89b08` |
| Model | `satyrn-local/ternary-bonsai-2-9b`, context window 20,480 |
| Weights SHA-256 | `3561df7ac7d26a71ffa991ac2db740b10841c3a350aa2676ccd3ff5d428b4e8b` |
| Model profile SHA-256 | `14889906891bb7b0d768a37d44dc4aa3dc2b084125648a92537f5b6ff16fb3f4` |
| Host profile SHA-256 | `604841f2f8dfa3c0e329d0d027ce4891b6380b1e23f9a1bd6015c5f26c87b6fd` |
| Native library SHA-256 | `6451555ddf64adf1aa9ba38ee310d4e6bb6026a929bc37e78484b192176c972d` |
| ABI manifest SHA-256 | `d9af52db69a15712231d1fce8fbb6c622196f5934718ecccbcf048d5f25b79ce` |
| Deployment archive | `presence2-code-clean.tgz`, SHA-256 `919d48e29d3bb8502f4fcc0d692703f60501f6084a217dd9b7c007fe1c6815fa`, 1,805 files |
| Tree manifest SHA-256 | `e479595ba707981a0cdaebef31cbb66149fe2a577bb65154f66f4fac86c1956a` |

All four workers matched the 1,805-file tree with zero missing, bad, or
unexpected files; matched the canonical native library, ABI manifest, host
profile, and model profile; passed qualification; and passed one LPE7
validation smoke. Validation results were: W1 failed valid 9/13, W2 failed
valid 8/13, W3 failed valid 9/13, and W4 failed valid 9/13. All showed CUDA
markers, complete cleanup, and no prohibited trace text.

## Fixed sample and outcomes

The fixed schedule was W1 F1, W2 F2, W3 F3, W4 F4. All 4 scheduled slots wrote
`result.json`. There were no missing or unstarted slots. One slot was
mechanically invalid.

| Slot | Worker | Pod | Status | Mechanical | Agent exit | Outcome reason | Checks | Turns | Tool calls | Failed tools | Tokens | Compactions | Wall | False completion |
| --- | ---: | --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| F1 | W1 | `yg8mr7cm8r1cxv` | `agent_failed` | valid | 1 | `request_limit` | 0/18 | 200 | 200 | 1 | 58,556 | 4 | 550.4s | no |
| F2 | W2 | `24drwwotfywlmf` | failed | valid | 0 | none | 1/18 | 51 | 47 | 2 | 24,909 | 1 | 164.0s | yes |
| F3 | W3 | `dnchfxvmiem41j` | stopped | invalid | 124 | `timeout` | 2/18 | 212 | 208 | 4 | 87,332 | 6 | 1,235.0s | no |
| F4 | W4 | `fq2dpjsibbhhj2` | `agent_failed` | valid | 1 | `request_limit` | 3/18 | 295 | 292 | 10 | 203,235 | 15 | 1,126.7s | no |

F2 is the one false completion. F1 hit `request_limit` during Feature 1.
F3 hit the timeout during Feature 4. F4 hit `request_limit` during Feature 4
after 15 compactions and is valid; the earlier F4 compaction-vision error did
not recur.

## Aggregate results

| Measure | All records | Valid only |
| --- | ---: | ---: |
| Scheduled slots | 4 | 3 |
| Passes | 0/4 | 0/3 |
| Checks | 6/72 (8.3%) | 4/54 (7.4%) |
| False completions | 1 | 1 |
| Invalid slots | 1 | 0 |
| Missing / unstarted | 0 / 0 | 0 / 0 |
| Tokens total / median / max | 374,032 / 72,944 / 203,235 | 286,700 / 58,556 / 203,235 |
| Turns total / median / max | 758 / 206 / 295 | 546 / 200 / 295 |
| Tool calls total | 747 | 539 |
| Failed tool calls total | 17 | 13 |
| Compactions total | 26 | 20 |
| Wall total / median / max | 3,076.1s / 838.55s / 1,235.0s | 1,841.1s / 550.4s / 1,126.7s |

## Feature outcomes

Prompt entry and successful prompt end come from session `run_start` and
`run_end` events. Report prompt entry, successful prompt end, and final grader
checks separately. Earlier correctness is unknown because no per-prompt
workspace snapshots exist. Resource spans include failed spans.

| Feature | Entered / successful end (of 4) | Final grader checks all / valid | Tokens | Turns | Tool calls | Failed tools | Compactions | Wall total / median / max |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 1 Home Page | 4 / 3 | 1/16 / 1/12 | 81,275 | 262 | 259 | 2 | 4 | 475.8s / 41.7s / 370.7s |
| 2 Complaints Board | 3 / 3 | 3/24 / 1/18 | 12,412 | 32 | 29 | 1 | 1 | 68.8s / 20.2s / 33.4s |
| 3 Add Complaint | 3 / 3 | 2/12 / 2/9 | 44,308 | 71 | 68 | 1 | 2 | 210.9s / 20.9s / 173.3s |
| 4 Resolve and Reopen | 3 / 1 | 0/20 / 0/15 | 236,037 | 393 | 391 | 13 | 19 | 832.2s / 416.1s / 794.7s |

F1 failed during Feature 1 with `request_limit` after 200 turns. F2 ended all
four features successfully and is the false completion. F3 ended Features 1 to
3 and timed out during Feature 4 after 180 turns. F4 ended Features 1 to 3 and
hit `request_limit` during Feature 4 after 200 turns and 15 compactions.
Feature 4 held the largest resource use (236,037 tokens, 393 turns, 19
compactions).

## Per-check outcomes

| Check | Passed / 4 |
| --- | ---: |
| `test_home_has_html5_doctype` | 0 |
| `test_home_html_element_declares_english_language` | 0 |
| `test_home_still_has_navigation_links` | 0 |
| `test_home_still_returns_200_and_tagline` | 1 |
| `test_complaint_model_contract_is_preserved` | 1 |
| `test_complaints_board_preserves_the_shared_layout` | 0 |
| `test_complaints_board_still_has_its_heading` | 0 |
| `test_complaints_board_still_lists_seed_complaint` | 1 |
| `test_complaints_board_still_renders_seed_complaint_details` | 0 |
| `test_seed_complaint_count_is_preserved` | 1 |
| `test_complaints_board_renders_add_complaint_form` | 0 |
| `test_post_complaint_redirects_to_complaints_board` | 1 |
| `test_posted_complaint_appears_on_complaints_board` | 1 |
| `test_complaint_identity_is_stable_and_keyword_only` | 0 |
| `test_seed_complaints_have_distinct_ids` | 0 |
| `test_resolve_route_marks_complaint_resolved_and_redirects` | 0 |
| `test_reopen_route_marks_complaint_open_and_redirects` | 0 |
| `test_resolve_reopen_does_not_reorder_the_board` | 0 |

## Interpretation and follow-ups

The full post-fix stack passed live validation: F4 completed 15 compactions
without the compaction-vision error, and no slot showed the earlier compaction
history bind fault. The block has 3 valid slots and 1 invalid timeout, 0/4
passes, 6/72 all-record checks, 4/54 valid-only checks, and 1/4 false
completions. F1, F3, and F4 all hit request or wall limits, and Feature 4 again
held the largest resource use. These results continue to support the separate
MR-2 loop-interruption follow-up and MR-1 per-feature acceptance work.

This block is its own cohort and must not be pooled with earlier pre-fix or
presence-repaired controls. No wording, remedy, or winner claim is made.

## Cost and limits

The estimated block spend is about `$1.22` for about 82 pod-minutes at
`$0.89/hr`. The Runpod daily billing read for 2026-12-30 UTC showed `$11.997`.
Combined M-03-related spend is about `$7.0`, below the `$8` cap. All worker
pods were deleted after evidence retrieval.

The block used a single arm and no matched comparison. One of four slots is
mechanically invalid. Earlier correctness is unknown because per-prompt
snapshots are unavailable. These limits prevent a wording or remedy claim.
