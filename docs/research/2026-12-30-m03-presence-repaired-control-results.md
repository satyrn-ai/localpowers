# M-03 presence-repaired Feature edition control results

- Date: 2026-12-30
- Status: exploratory control block complete on the post-fix native library.
  The presence-window repair is verified on the target stack. The block has 2
  valid and 2 mechanically invalid slots; it makes no wording, remedy, or
  winner claim.
- Preregistration: [M-03 presence-repaired Feature edition control preregistration](2026-12-30-m03-presence-repaired-control-preregistration.md)
- Evidence: `localpowers-evidence/m03-presence-repaired-control-2026-12-30`;
  manifest SHA-256
  `9336e9a7d813cdb61118e0fe595b6e0ebd6e997ba75f5e9429b268d9aa2f460f`
  (41 files).
- Related: [Bonsai 2 9B presence-window repair](2026-12-30-bonsai-presence-window-repair.md),
  [M-03 repaired control results](2026-12-30-m03-repaired-control-results.md),
  and [M-03 Feature edition results](2026-12-30-m03-feature-edition-results.md).

## Question and fixed setup

This control runs the fresh plain Pax control on `agentclinic-medium-r2-feature-easy`
with the frozen Easy bundle and the repaired Bonsai 2 9B presence-window seed.
The case hash is
`d2db34d56d090b404887876dc6182856ad356a2348c166333e66293146a6ddd8`.
It uses the same task, prompts, grader, baselines, 18 expected checks, model,
host profile, and sampling. Earlier M-03 blocks stay separate as pre-fix
native cohorts.

| Item | Frozen value |
| --- | --- |
| Arm | Fresh plain Pax with frozen Easy bundle |
| Agent | `satyrn-agent-pax`, tool allowlist `read_file,write_file,edit_file,shell` |
| Satyrn Evals | `7a64a84` (code `f7124bd`) |
| Satyrn Agent | `3a7a775` |
| ds4-py | `0f17468` |
| Model | `satyrn-local/ternary-bonsai-2-9b`, context window 20,480 |
| Weights SHA-256 | `3561df7ac7d26a71ffa991ac2db740b10841c3a350aa2676ccd3ff5d428b4e8b` |
| Model profile SHA-256 | `14889906891bb7b0d768a37d44dc4aa3dc2b084125648a92537f5b6ff16fb3f4` |
| Host profile SHA-256 | `604841f2f8dfa3c0e329d0d027ce4891b6380b1e23f9a1bd6015c5f26c87b6fd` |
| Native library SHA-256 | `6451555ddf64adf1aa9ba38ee310d4e6bb6026a929bc37e78484b192176c972d` |
| ABI manifest SHA-256 | `d9af52db69a15712231d1fce8fbb6c622196f5934718ecccbcf048d5f25b79ce` |
| Deployment archive | `presence-code-clean.tgz`, SHA-256 `6aeac1f8fee80819d61a94b94f80bff3c69839f80e97da38676df9a705185d73`, 1,805 files |
| Tree manifest SHA-256 | `55bc2600ccb595f5168cba9db245a91745af4cbef69e8605bc74cbcd342180d7` |
| qwen35 patch series | `0001-0123`; materialized tree hash `e9704d1ec3c76f383533d1b73f179a543406e5d8` |

Before slot 1, the first W1 validation attempt failed because the first rebuilt
ABI manifest had only 60 core bindings and omitted the Satyrn extension
bindings. No slot started. The library was rebuilt in the Satyrn Agent
environment with 80 bindings; the corrected manifest has 58 required bindings
ok and layouts ok. The failed attempt stays in the evidence root as
`attempts/worker-1-validation-failure`. A separate pod rejected as
non-cgroup-v2 before upload is kept as `attempts/worker-1-cgroup-reject`.

All four workers verified the 1,805-file tree with zero missing, bad, or
unexpected files; matched the canonical native and ABI digests, host profile,
and model profile; passed qualification; and passed the one LPE7 validation
smoke command. Validation results were: W1 failed valid 7/13, W2 passed valid
13/13, W3 failed valid 7/13, and W4 failed valid 11/13. All showed CUDA
markers, complete cleanup, and no prohibited trace text.

## Fixed sample and outcomes

The fixed schedule was W1 F1, W2 F2, W3 F3, W4 F4 on fresh cgroup-v2 workers.
All 4 scheduled slots wrote `result.json`. No slot was missing or unstarted.
Two slots were mechanically invalid.

| Slot | Worker | Pod | Status | Mechanical | Agent exit | Outcome reason | Checks | Turns | Tool calls | Failed tools | Tokens | Compactions | Wall | False completion |
| --- | ---: | --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| F1 | W1 | `eqceyzyianvn55` | `agent_failed` | valid | 1 | `parser_error` | 3/18 | 122 | 119 | 4 | 59,457 | 4 | 481.4s | no |
| F2 | W2 | `wp90vme2vupj9t` | failed | valid | 0 | none | 2/18 | 236 | 232 | 14 | 163,292 | 12 | 959.9s | yes |
| F3 | W3 | `9rq2af3fk90w7t` | stopped | invalid | 124 | `timeout` | 3/18 | 404 | 401 | 11 | 230,550 | 16 | 1,236.1s | no |
| F4 | W4 | `6myskplmuazu1i` | `agent_failed` | invalid | 1 | none | 5/18 | 238 | 235 | 3 | 117,082 | 7 | 820.2s | no |

F2 is the one false completion: valid failed with 2/18 checks. F1 is valid
`agent_failed` with `parser_error`. F3 hit the agent timeout. F4 failed with
exit code 1 and no outcome reason; its session `run_end` records the error
`image input requires M5 vision support` immediately after a
`clear_tool_results` compaction during Feature 3. The fixed sample was not
replaced or retried. Both invalid slots stay in the 4-slot denominator and
their observed checks stay in all-record checks. The compaction history bind
fault did not recur.

## Aggregate results

| Measure | All records | Valid only |
| --- | ---: | ---: |
| Scheduled slots | 4 | 2 |
| Passes | 0/4 | 0/2 |
| Checks | 13/72 (18.1%) | 5/36 (13.9%) |
| False completions | 1 | 1 |
| Invalid slots | 2 | 0 |
| Missing / unstarted | 0 / 0 | 0 / 0 |
| Tokens total / median / max | 570,381 / 140,187 / 230,550 | 222,749 / 111,374.5 / 163,292 |
| Turns total / median / max | 1,000 / 237 / 404 | 358 / 179 / 236 |
| Tool calls total | 987 | 351 |
| Failed tool calls total | 32 | 18 |
| Compactions total | 39 | 16 |
| Wall total / median / max | 3,497.6s / 890.05s / 1,236.1s | 1,441.3s / 720.65s / 959.9s |

No pass was observed. The block is separate from the pre-fix M-03 cohorts; do
not pool or compare it as a quality claim.

## Feature outcomes

Prompt entry and successful prompt end come from the session `run_start` and
`run_end` events. Report prompt entry, successful prompt end, and final grader
checks separately. Earlier correctness is unknown because no per-prompt
workspace snapshots exist. Feature walls and resource values below cover the
trace span, including failed spans; they are not successful-boundary grades.

| Feature | Entered / successful end (of 4) | Final grader checks all / valid | Tokens | Turns | Tool calls | Failed tools | Compactions | Wall total / median / max |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 1 Home Page | 4 / 4 | 6/16 / 1/8 | 60,866 | 123 | 119 | 7 | 2 | 270.2s / 69.45s / 105.6s |
| 2 Complaints Board | 4 / 4 | 7/24 / 4/12 | 93,585 | 226 | 222 | 0 | 7 | 693.0s / 20.7s / 636.5s |
| 3 Add Complaint | 4 / 2 | 0/12 / 0/6 | 222,769 | 297 | 295 | 12 | 16 | 1,164.6s / 186.6s / 782.9s |
| 4 Resolve and Reopen | 2 / 1 | 0/20 / 0/10 | 193,161 | 352 | 351 | 13 | 14 | 834.1s / 834.1s / 834.1s |

All four trials entered Features 1 and 2 and ended them successfully. All four
entered Feature 3; F2 and F3 ended it successfully, while F1 ended with
`parser_error` and F4 ended with the `image input requires M5 vision support`
error after a `clear_tool_results` compaction. F2 and F3 entered Feature 4;
F2 ended it successfully (200 turns, 149,418 tokens) and F3 timed out during it
(152 turns). F4 had 7 compactions before its final error; the new failure is
recorded as an integration fault separate from the compaction history bind
fault.

## Per-check outcomes

| Check | Passed / 4 |
| --- | ---: |
| `test_home_has_html5_doctype` | 1 |
| `test_home_html_element_declares_english_language` | 1 |
| `test_home_still_has_navigation_links` | 1 |
| `test_home_still_returns_200_and_tagline` | 3 |
| `test_complaint_model_contract_is_preserved` | 4 |
| `test_complaints_board_preserves_the_shared_layout` | 0 |
| `test_complaints_board_still_has_its_heading` | 1 |
| `test_complaints_board_still_lists_seed_complaint` | 1 |
| `test_complaints_board_still_renders_seed_complaint_details` | 0 |
| `test_seed_complaint_count_is_preserved` | 1 |
| `test_complaints_board_renders_add_complaint_form` | 0 |
| `test_post_complaint_redirects_to_complaints_board` | 0 |
| `test_posted_complaint_appears_on_complaints_board` | 0 |
| `test_complaint_identity_is_stable_and_keyword_only` | 0 |
| `test_seed_complaints_have_distinct_ids` | 0 |
| `test_resolve_route_marks_complaint_resolved_and_redirects` | 0 |
| `test_reopen_route_marks_complaint_open_and_redirects` | 0 |
| `test_resolve_reopen_does_not_reorder_the_board` | 0 |

## Interpretation and follow-ups

The presence-window repair is verified on the target stack: all four workers
loaded the corrected 80-binding canonical ABI manifest, and the block exercised
39 compactions without the earlier compaction history bind fault. The control
has 2 valid and 2 invalid slots, 0/4 passes, 13/72 all-record checks, 5/36
valid-only checks, and 1/4 false completions. The F4 error
`image input requires M5 vision support` is a separate integration failure
after `clear_tool_results` compaction and needs diagnosis before it is treated
as a model failure. F3 timeout and the long F2 Feature 4 and F3 Feature 3 loops
remain consistent with the separate MR-2 loop-interruption follow-up.

Keep this post-fix cohort separate from the pre-fix M-03 blocks and the
transfer cohort. No wording, remedy, or winner claim is made. M-04 remains
blocked on the next quality experiment and on diagnosing the F4 integration
error; no paid trial is authorized by this record.

## Cost and limits

The estimated block spend is about `$1.66` for about 112 pod-minutes at
`$0.89/hr`, plus a small rejected-pod attempt. The Runpod daily billing read
for 2026-12-30 UTC showed `$10.750`. Including the earlier M-03 controls and
local native verification build, estimated M-03-related spend is about `$5.8`,
below the `$8` cap. All worker pods were deleted after evidence retrieval.

The block used one native library build and no matched comparison arm. Two of
four slots are mechanically invalid. Earlier correctness is unknown because
per-prompt snapshots are unavailable. These limits prevent a wording or remedy
claim.

Follow-up: the F4 `image input requires M5 vision support` error was a text-only compaction-content false positive; it is repaired at ds4-py `4f89b08` in the [F4 compaction-vision fix record](2026-12-30-f4-compaction-vision-fix.md). The F4 result stays invalid.
