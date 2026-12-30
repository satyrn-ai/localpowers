# M-03 Feature edition control results

- Date: 2026-12-30
- Status: exploratory control block complete with an infrastructure fault.
  Feature edition is established; the control does not support a wording
  claim.
- Preregistration: [M-03 Feature edition control preregistration](2026-12-30-m03-feature-edition-preregistration.md)
- Evidence: `localpowers-evidence/m03-feature-edition-2026-12-30`; manifest SHA-256 `1bc57b1f7d5da7d88a3a08eebb60550b4231c2d0808bee7a0f6315ea4dbed71a` (14 files).
- Related: [Easy-to-Medium transfer results](2026-12-30-easy-to-medium-transfer-results.md) and [M-02 plain Medium baseline results](2026-12-30-m02-plain-medium-baseline-results.md).

## Question and fixed setup

M-03 establishes a fresh plain Pax control on the Feature edition with the
frozen Easy bundle. The case is `agentclinic-medium-r2-feature-easy`, hash
`d2db34d56d090b404887876dc6182856ad356a2348c166333e66293146a6ddd8`.
It changes only visible Phase wording to Feature in the four prompts,
`AGENTS.md`, workspace roadmap, tech-stack, and home smoke docstring. Grader
files, baselines, 18 expected checks, provenance, license, and `uv.lock` are
byte-identical to `agentclinic-medium-r2-easy`.

| Item | Frozen value |
| --- | --- |
| Satyrn Evals | `3f62485` (code `f7124bd`) |
| Satyrn Agent | `caaaadd` |
| ds4-py | `baed864` |
| Model | `satyrn-local/ternary-bonsai-2-9b`, context window 20,480 |
| Weights SHA-256 | `3561df7ac7d26a71ffa991ac2db740b10841c3a350aa2676ccd3ff5d428b4e8b` |
| Model profile SHA-256 | `14889906891bb7b0d768a37d44dc4aa3dc2b084125648a92537f5b6ff16fb3f4` |
| Host profile SHA-256 | `604841f2f8dfa3c0e329d0d027ce4891b6380b1e23f9a1bd6015c5f26c87b6fd` |
| Native library SHA-256 | `6ea8af48583b05f862488a4489acb0c3951ec3fd4c3d5cbd3e3c5e29f5dca265` |
| ABI manifest SHA-256 | `280aace60546ea8d5cbfbdb38194a2695ffe0903fbc6b266346726084177a014` |
| Deployment archive | `m03-code-clean.tgz`, SHA-256 `e1aa2e390931d23873d3fc0cbb2c9012ce1ad942cb81847c38155622f0e37c75`, 1,804 files |
| Tree manifest SHA-256 | `6f9ec30bd3aa83f399183c01588d758d7cc594c013a9f132284193d8bcf7e114` |
| GPU, region, image | Secure NVIDIA GeForce RTX 4090 24 GB, EUR-IS-2, `runpod/pytorch:3.1.1-cu1320-torch2150-ubuntu2404` |
| Storage | Existing global volume `cmy04qvem000107l2egyz43vh` at `/workspace`, 50 GB container disk |
| Rate, cap, lifetime | `$0.89/hr`, `$8` new cap, two-hour pod limit, assistant shutdown owner |

All four workers ran sequentially on the same cgroup-v2 host (100 GB RAM, 6
vCPU) because only one eligible host was available. Every worker matched the
1,804-file archive tree with zero missing, bad, or unexpected files; matched
the model, host, and native digests; passed the model-free four-prompt Pax
check; passed qualification for `agentclinic-medium-r2-feature-easy`; and
passed one LPE7 short-prompt validation smoke with mechanical validity, CUDA
full offload, complete cleanup, and no `mktemp`, outside-workspace, or
permission-denied trace text.

## Fixed sample and outcomes

The sample was 4 fixed slots: W1 F1, W2 F2, W3 F3, W4 F4. All 4 scheduled
slots wrote `result.json`. There were no missing or unstarted slots. Two
slots were mechanically invalid.

| Slot | Worker | Status | Mechanical | Checks | Turns | Tool calls | Failed tools | Tokens | Compactions | Wall | False completion |
| --- | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| F1 | W1 | failed | valid | 3/18 | 236 | 232 | 5 | 140,955 | 10 | 846.8s | yes |
| F2 | W2 | `agent_failed` | invalid | 2/18 | 241 | 238 | 2 | 128,479 | 8 | 1,033.2s | no |
| F3 | W3 | `agent_failed` | invalid | 2/18 | 236 | 234 | 2 | 99,426 | 6 | 736.5s | no |
| F4 | W4 | `agent_failed` | valid | 3/18 | 240 | 238 | 1 | 131,755 | 9 | 1,217.4s | no |

F1 has agent exit code 0 with 15 failed checks and is the one false
completion. F4 is mechanically valid with agent exit code 1 and
`outcome_reason: request_limit`. F2 and F3 are mechanically invalid with agent
exit code 1 and no outcome reason. Their `agent.stderr.log` records
`compaction history does not cover the bound transcript: missing
['ec4969bdc574402f81cc033e87b8e461']...` during the run. This is an
infrastructure or integration fault. The fixed sample was not replaced or
retried. Their observed grader checks are kept in all-record checks, and both
entries stay in the 4-slot denominator.

## Aggregate results

| Measure | All records | Valid only |
| --- | ---: | ---: |
| Scheduled slots | 4 | 2 |
| Passes | 0/4 | 0/2 |
| Checks | 10/72 (13.9%) | 6/36 (16.7%) |
| False completions | 1 | 1 |
| Invalid slots | 2 | 0 |
| Missing / unstarted | 0 / 0 | 0 / 0 |
| Tokens total / median / max | 500,615 / 130,117 / 140,955 | 372,710 / 136,355 / 140,955 |
| Turns total / median / max | 953 / 238 / 241 | 476 / 238 / 240 |
| Tool calls total | 942 | 470 |
| Failed tool calls total | 10 | 6 |
| Compactions total | 33 | 19 |
| Wall total / median / max | 3,833.9s / 940.0s / 1,217.4s | 2,064.2s / 1,032.1s / 1,217.4s |

The single valid false completion had F1's 3/18 checks and 140,955 tokens.
F2 and F3 each observed 2/18 checks but are invalid due the compaction fault.
F4 hit the request limit with 3/18 checks. No pass was observed. This block
cannot support a wording-effect claim without a comparison on the same
edition.

## Feature outcomes

Corrected on 2026-12-30 from the session events and prompt-run boundaries.
Report prompt entry, successful prompt end, and final grader checks
separately. Earlier feature correctness is unknown; the block kept no
per-prompt workspace snapshots.

All 4 trials entered Features 1 and 2 and ended them successfully. All 4
entered Feature 3; only F1 and F2 ended Feature 3 successfully. F3 failed
during Feature 3 with the compaction history bind fault, and F4 hit
`request_limit` during Feature 3. F1 and F2 entered Feature 4; only F1 ended
Feature 4 successfully. F2 failed during Feature 4 with the compaction history
bind fault. Feature walls and resource values below cover the trace span,
including the failed spans; they are not successful-boundary grades.

| Feature | Entered / successful end (of 4) | Final grader checks all / valid | Tokens | Turns | Tool calls | Failed tools | Compactions | Wall total / median / max |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 1 Home Page | 4 / 4 | 2/16 / 2/8 | 42,776 | 83 | 79 | 2 | 1 | 160.8s / 28.75s / 76.6s |
| 2 Complaints Board | 4 / 4 | 8/24 / 4/12 | 90,134 | 231 | 227 | 2 | 6 | 676.9s / 25.55s / 611.9s |
| 3 Add Complaint | 4 / 2 | 0/12 / 0/6 | 227,447 | 425 | 423 | 1 | 17 | 1,855.8s / 388.4s / 1,052.5s |
| 4 Resolve and Reopen | 2 / 1 | 0/20 / 0/10 | 140,258 | 214 | 213 | 5 | 9 | 743.3s / 371.65s / 709.5s |

Feature 3 held the largest token, turn, and compaction cost (227,447 tokens,
425 turns, 17 compactions). The final grader check table is dominated by the
model-contract check (4/4 passed); most navigation, layout, add-form, and
Feature 4 checks failed in every trial. Final checks are not boundary checks.

## Per-check outcomes

| Check | Passed / 4 |
| --- | ---: |
| `test_home_has_html5_doctype` | 0 |
| `test_home_html_element_declares_english_language` | 0 |
| `test_home_still_returns_200_and_tagline` | 2 |
| `test_home_still_has_navigation_links` | 0 |
| `test_complaints_board_still_has_its_heading` | 0 |
| `test_complaints_board_still_lists_seed_complaint` | 2 |
| `test_complaints_board_still_renders_seed_complaint_details` | 0 |
| `test_complaints_board_preserves_the_shared_layout` | 0 |
| `test_complaint_model_contract_is_preserved` | 4 |
| `test_seed_complaint_count_is_preserved` | 2 |
| `test_complaints_board_renders_add_complaint_form` | 0 |
| `test_post_complaint_redirects_to_complaints_board` | 0 |
| `test_posted_complaint_appears_on_complaints_board` | 0 |
| `test_complaint_identity_is_stable_and_keyword_only` | 0 |
| `test_seed_complaints_have_distinct_ids` | 0 |
| `test_resolve_route_marks_complaint_resolved_and_redirects` | 0 |
| `test_reopen_route_marks_complaint_open_and_redirects` | 0 |
| `test_resolve_reopen_does_not_reorder_the_board` | 0 |

## Interpretation and follow-ups

The Feature edition is qualified and recorded. Its fresh control is
inconclusive because 2 of 4 slots failed mechanically with the same compaction
history bind error. The single valid false completion and the heavy Feature 3
and Feature 4 resource use still show the recurring Medium failure pattern
seen in M-02 and the Easy transfer. Do not claim that Feature wording improves
or worsens outcomes.

The compaction history bind error is repaired at ds4-py `0f17468`; see the
[fault record](2026-12-30-m03-compaction-history-fault.md). The [repaired
Feature edition control](2026-12-30-m03-repaired-control-results.md) completed
on the repaired stack with 3 valid slots, 1 invalid timeout slot, 0/4 passes,
19/72 all-record checks, 18/54 valid-only checks, and 2/4 false completions;
the fault did not recur. Keep this block and its invalid slots in the record;
do not replace F2 or F3.

## Cost and limits

The estimated M-03 spend is about `$1.91` from about 129 pod-minutes at
`$0.89/hr`, below the `$8` cap. The Runpod daily billing read for 2026-12-30
UTC showed `$6.622` posted, including the earlier transfer block and not settled
for the current hour. All four workers were terminated. The pre-existing
exited L4 pod was not changed.

The block used one cgroup-v2 host sequentially and a new case edition with no
matched comparison arm. The valid sample is n=2. Earlier correctness is
unknown because per-prompt snapshots are unavailable. These limits prevent a
wording or remedy claim.
