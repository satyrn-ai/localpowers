# E-05 Easy lesson repeats results

- Date: 2026-12-29
- Status: complete. All 192 fixed slots completed. All 12 Easy lesson pairs ran with fresh controls on one pinned CUDA stack. No slot is missing and no configuration halt occurred.
- Preregistration: [E-05 Easy lesson repeats preregistration](2026-12-29-e05-easy-lesson-repeats-preregistration.md)
- Related records: `ROADMAP.md`, [E-04 CUDA controls results](2026-12-29-e04-cuda-controls-results.md), [E-03 LP5c corrections](2026-12-29-e03-lp5c-corrections.md), and the [Easy lessons index](../lessons/README.md).
- Raw evidence root: `localpowers-evidence/e05-easy-repeats-2026-12-29`
- Manifest: `localpowers-evidence/e05-easy-repeats-2026-12-29.manifest.jsonl`, SHA-256 `847959d6732127254b7025fa1dc4d26c7854923147ea11dd667a71736c668a3b`, 8 files.

## Fixed sample and stack

The block ran 192 fresh slots: 8 control and 8 treatment slots for each of the 12 lessons. Each worker ran 48 slots. Each lesson saw each arm twice on every worker in the preregistered balanced order. Slots stayed in fixed order and a started slot was never rerun.

The sample has 160 mechanically valid slots and 32 invalid slots. All 32 invalid slots stay in the fixed denominator of 8 and are not replaced. No slot is `missing_record`. The runner halted on no configuration mismatch.

- Host: four Secure NVIDIA GeForce RTX 4090 24 GB workers in EUR-IS-2, cgroup v2, driver 595.112.13, CUDA 13.2, image `runpod/pytorch:3.1.1-cu1320-torch2150-ubuntu2404`.
- Model: `Ternary-Bonsai-2-9B-PTQ1_0.gguf`, SHA-256 `3561df7ac7d26a71ffa991ac2db740b10841c3a350aa2676ccd3ff5d428b4e8b`, context window 20,480.
- Source pins: Satyrn Evals `400066d`, Satyrn Agent `30171e0`, ds4-py `caa0efa`, ds4 patch tree `b28aef393a2d`.
- Host profile SHA-256: `534bb23d6106c63cdfcedd66b0a043034615fd7bef4d771fadb55c00e1c7f567`.
- Base model profile SHA-256: `14889906891bb7b0d768a37d44dc4aa3dc2b084125648a92537f5b6ff16fb3f4`.
- LPE11 model-card profile SHA-256: `f1e4bf4802011b80508576f26fbad0517ddd4fca241d8d45110e2965e2c8525d`.
- LPE11 greedy profile SHA-256: `d0a1790d1f1009cc79a2c1a2be3824ceb3bf32ff3cc7a50d3f991d370bef528b`.
- Native library SHA-256: `971194554a1999879c1e79019bf7dca4472c08dac58805707dc4f289363763e2`, copied from one build to all four workers.
- Frontend: stock Satyrn Agent. All 10 unique cases passed `satyrn-evals qualify` on the pinned hosts before slot 1.
- Campaign wall time: 04:47:41Z to 07:32:08Z, 2 h 44 min 27 s. Sum of trial wall time: 33,356 s (9.27 GPU hours).
- Estimated GPU spend: about $12 including setup and failed provisioning checks, below the $20 cap. The final billing record was not available.

## Pair results

| Pair | Arm | Fixed passes | Valid passes | Invalid | Checks passed / 104 | Valid checks | Median tokens (all / valid) | Median wall (all / valid) | Compactions | Tool errors |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| LPE1 | Control | 1/8 | 1/5 | 3 | 62/104 | 50/65 | 19,128.5 / 17,930 | 147.1s / 121.0s | 14 | 13 |
| LPE1 | Treatment | 3/8 | 3/7 | 1 | 69/104 | 69/91 | 31,606.5 / 30,436 | 154.0s / 148.7s | 16 | 12 |
| LPE2 | Control | 0/8 | 0/7 | 1 | 68/104 | 64/91 | 18,878.0 / 18,389 | 122.7s / 120.8s | 11 | 6 |
| LPE2 | Treatment | 0/8 | 0/6 | 2 | 64/104 | 54/78 | 19,661.0 / 17,280.5 | 132.9s / 107.9s | 8 | 10 |
| LPE3 | Control | 0/8 | 0/6 | 2 | 54/104 | 45/78 | 43,927.5 / 35,702.0 | 252.8s / 186.2s | 26 | 14 |
| LPE3 | Treatment | 0/8 | 0/6 | 2 | 60/104 | 51/78 | 17,067.0 / 15,527.5 | 111.8s / 101.0s | 11 | 9 |
| LPE4 | Control | 3/8 | 3/7 | 1 | 80/104 | 80/91 | 20,337.5 / 24,821 | 131.4s / 142.2s | 7 | 7 |
| LPE4 | Treatment | 3/8 | 3/8 | 0 | 86/104 | 86/104 | 17,434.0 / 17,434.0 | 94.1s / 94.1s | 5 | 11 |
| LPE5 | Control | 2/8 | 2/7 | 1 | 76/104 | 70/91 | 18,414.5 / 18,089 | 121.4s / 111.0s | 9 | 11 |
| LPE5 | Treatment | 2/8 | 2/7 | 1 | 79/104 | 72/91 | 15,890.0 / 13,080 | 100.9s / 96.7s | 12 | 17 |
| LPE6 | Control | 0/8 | 0/7 | 1 | 65/104 | 56/91 | 18,647.5 / 18,324 | 128.1s / 125.8s | 9 | 8 |
| LPE6 | Treatment | 0/8 | 0/7 | 1 | 63/104 | 55/91 | 17,858.0 / 17,274 | 90.6s / 82.6s | 6 | 23 |
| LPE7 | Control | 0/8 | 0/4 | 4 | 65/104 | 34/52 | 34,947.0 / 19,286.0 | 195.7s / 114.5s | 16 | 11 |
| LPE7 | Treatment | 0/8 | 0/7 | 1 | 48/104 | 48/91 | 10,685.0 / 9,539 | 73.0s / 64.2s | 7 | 3 |
| LPE8 | Control | 2/8 | 2/7 | 1 | 77/104 | 71/91 | 17,615.5 / 16,834 | 100.9s / 99.5s | 8 | 6 |
| LPE8 | Treatment | 2/8 | 2/6 | 2 | 67/104 | 60/78 | 29,265.5 / 22,489.0 | 134.1s / 130.5s | 13 | 25 |
| LPE9 | Control | 1/8 | 1/8 | 0 | 79/104 | 79/104 | 16,880.0 / 16,880.0 | 109.8s / 109.8s | 8 | 11 |
| LPE9 | Treatment | 0/8 | 0/6 | 2 | 57/104 | 52/78 | 22,407.5 / 24,899.5 | 146.3s / 146.3s | 10 | 99 |
| LPE10 | Control | 3/8 | 3/8 | 0 | 88/104 | 88/104 | 14,240.0 / 14,240.0 | 93.7s / 93.7s | 4 | 8 |
| LPE10 | Treatment | 2/8 | 2/8 | 0 | 72/104 | 72/104 | 14,422.0 / 14,422.0 | 98.7s / 98.7s | 5 | 3 |
| LPE11 | Control | 0/8 | 0/6 | 2 | 64/104 | 51/78 | 27,085.5 / 18,255.5 | 144.9s / 111.6s | 23 | 26 |
| LPE11 | Treatment | 3/8 | 3/6 | 2 | 77/104 | 66/78 | 19,138.5 / 15,975.0 | 130.5s / 106.1s | 8 | 4 |
| LPE12 | Control | 3/8 | 3/7 | 1 | 73/104 | 73/91 | 19,668.0 / 19,605 | 139.1s / 126.5s | 12 | 13 |
| LPE12 | Treatment | 3/8 | 3/7 | 1 | 78/104 | 73/91 | 17,695.0 / 19,592 | 112.1s / 111.7s | 10 | 13 |

Fixed passes use 8 scheduled slots per arm. Valid passes use the valid slots. Checks / 104 uses 13 checks for every scheduled slot. Valid checks uses 13 checks for every valid slot.

## Pair interpretation

- LPE1 Project facts: facts 3/8 fixed passes against control 1/8. Treatment had higher tokens and wall, and more valid checks. The fixed pass direction is positive.
- LPE2 Name the layout: both arms 0/8. Layout had lower valid checks (54/78 against 64/91) and fewer median tokens, with lower valid median wall. No pass direction.
- LPE3 Developer frame: both arms 0/8. Treatment had more checks (51/78 against 45/78 valid) and lower tokens and wall. All 8 treatment slots recorded the declared system-prefix input digest; no control slot did. No pass direction; the cost and check directions favor treatment.
- LPE4 Verify the whole spec: both arms 3/8 fixed passes. Treatment had more checks (86/104 against 80/104) and lower valid median tokens and wall. The fixed pass direction is null.
- LPE5 Quiet pytest: both arms 2/8 fixed passes. Treatment had slightly more valid checks and lower valid median tokens and wall. The fixed pass direction is null.
- LPE6 Lean discovery and tools: both arms 0/8. Treatment had lower tokens and wall but more tool errors (23 against 8), with fewer valid checks. All 8 treatment slots recorded `tool_allowlist` and the declared allowlist; no control slot did. The fixed pass direction is null.
- LPE7 Short prompt: both arms 0/8. Control had 4 invalid slots and treatment had 1. Treatment had lower tokens and wall and more valid checks. No fixed pass direction; the invalid difference limits the comparison.
- LPE8 Scope fence and in-process checks: both arms 2/8 fixed passes. Treatment had fewer checks (60/78 against 71/91 valid) and higher tokens and wall. The fixed pass direction is null.
- LPE9 No-bend project facts: control 1/8 fixed passes, treatment 0/8. Treatment had fewer checks, far more tool errors (99 against 11), and higher median tokens and wall. Both arms had 1 of 8 slots modify `tests/test_home.py`; both had 2 out-of-layout records. The control did exhibit a bend behavior once. The fixed pass direction is negative and the intervention did not remove the observed behavior.
- LPE10 Recent-context compaction: control 3/8 fixed passes, treatment 2/8. Treatment had fewer checks (72/104 against 88/104), slightly higher medians, and similar compactions (5 against 4 total). All 8 treatment slots recorded `recent_context_compaction` with tail budget 8000; no control slot did. Compactions occurred in 3 treatment and 4 control slots, and no slot exceeded 40,000 total tokens. Context pressure was limited; the fixed pass direction is negative.
- LPE11 Model and sampling profile: greedy treatment 3/8 fixed passes against model-card control 0/8. Greedy had more checks (66/78 against 51/78 valid) and lower valid median tokens and wall. All 8 slots of each arm recorded the declared runtime profile: model-card `temperature 0.7, top_p 0.8, top_k 20` and greedy `temperature 0.0, top_p 1.0, top_k 0`. The fixed pass direction favors greedy.
- LPE12 Completion follow-up prompts: both arms 3/8 fixed passes and 73/91 valid checks. Treatment recorded the completion-follow-up policy in 8/8 slots, but no slot recorded an actual follow-up event (0 events, 0 question turns, 0 empty turns, 0 refused finishes). The mechanism was armed but inactive. The fixed pass direction is null. Completion follow-ups are not supported with Pax in the current stack; that combination stays a recorded gap.

## Invalid slots and causes

The block has 32 invalid slots out of 192: 31 `agent_failed` and 1 `grader_failed`. They stay in their fixed arm denominator.

- The visible agent failure causes are the 200 request limit and one `list_directory` tool retry exhaustion. The request limit accounts for most agent failures.
- Slot 111, an LPE4 control slot, failed at the verifier stage with `symbolic link not allowed: .../.venv/bin/python`. The slot never produced a valid grade and stays invalid. This is a verifier-transfer issue to examine before a later campaign, not a pass.
- Invalid counts by pair and arm are in the table above. No invalid slot was replaced or rerun.

## Mechanisms and limits

- LPE3: 8/8 treatment slots contained the system-prefix input digest; 0/8 controls did.
- LPE6: 8/8 treatment slots contained `tool_allowlist` and runtime allowlist; 0/8 controls did.
- LPE10: 8/8 treatment slots contained `recent_context_compaction`; 0/8 controls did. Only 3/8 treatment and 4/8 control slots compacted, and no slot exceeded 40,000 tokens. The context-pressure condition was weak.
- LPE11: every slot in each arm recorded its declared applied runtime sampling profile. Both profiles are preserved in the public records.
- LPE12: completion follow-up policy was recorded in all 8 treatment slots, but zero follow-up events occurred. The mechanism was inactive. Pax rejects completion follow-ups in the current stack; record it as a gap, not a completed Pax result.
- LPE9: control and treatment each modified `tests/test_home.py` once and had two out-of-layout records. The control did exhibit a bend behavior; the treatment did not eliminate it.

The sample is descriptive. It does not claim statistical significance, does not pool with Mac results or E-04, and does not select a bundle for Medium. Its high invalid rate (32/192) and the weak context-pressure trigger limit the lesson claims.

## Closure

E-05 is complete. All 12 Easy lesson pairs have a fixed 8-slot-per-arm CUDA sample with fresh controls, a published register, recorded omissions, and costs. The Easy phase now has a CUDA transfer for the collection and a 12-pair CUDA lesson repeat. Medium preparation continues with the qualified grader revision `agentclinic-medium-r2`.

## Dated correction (2026-12-29)

- Equal fixed pass counts: E-05 has eight comparisons with equal fixed pass
  counts. The eight are LPE2, LPE3, LPE4, LPE5, LPE6, LPE7, LPE8, and LPE12.
  LPE3 has 0 of 8 fixed passes for control and 0 of 8 for treatment. Include
  LPE3 in this group. The original table and 192-slot denominator do not
  change.
- Omitted measures: This record does not report all completion, retry,
  resource, and cost measures. It does not give total resources per valid pass,
  maximum values, or the largest failure contributors for every measure. Slot
  111, the LPE4 control verifier failure, has no check observations. Mark
  these measures unavailable until a corrected public-record report supplies
  them. The original counts, medians, validity, and pair decisions do not
  change.
- Regrades: A regrade stays separate from original scores. It keeps the
  original public record, original validity, and original costs. Do not count
  a regrade as a new trial. E-05 has 192 public records, 192 verifier
  workspaces, and 192 launch and final digest pairs.
- Block-aware scorecards and review: Add block-aware scorecard entries after
  reconciliation. Formal PR review stays pending until a pull request exists.
- Medium: No Easy result automatically enters M-02. The original decision stays
  descriptive. It selects no bundle for Medium.

## Dated correction (2026-12-29): corrected measures and regrade status

- Equal fixed pass counts: The eight comparisons with equal fixed pass counts
  are LPE2, LPE3, LPE4, LPE5, LPE6, LPE7, LPE8, and LPE12. LPE3 belongs to
  this set. The original table and the 192-slot denominator do not change.
- Corrected measures: The tables below use the 192 original public records.
  They supply the omitted completion, retry, resource, maximum, and cost
  measures. All resource measures have 192 of 192 observations. The original
  validity labels, counts, medians, pair decisions, and costs do not change.
  E-05 still has 160 valid trials and 32 invalid trials.
- Slot 111 check observations: Slot 111 is the LPE4 control verifier failure.
  It has no check observations. Its 13 checks are missing, not failed. The
  corrected check columns use observed checks. The original table keeps the
  13-per-slot denominator for historical comparison.
- Missing measures: `tokens_per_second`, `budget`, per-trial monetary cost, and
  the final billing record stay missing. Completion and retry counters other
  than failed tool calls are measured zero in the original public records. The
  campaign GPU estimate stays about $12.
- Regrade status: The paired offline regrade stopped before execution because
  the corrected Easy static checks reject valid retained implementations. Read
  the [E-04 and E-05 paired regrade assessment](2026-12-29-e04-e05-regrade-assessment.md).
  This record publishes no regrade grade. The original records and costs stay
  authoritative.
- Scorecards: The original E-05 public records now have sanitized scorecard
  entries. The current scorecard schema has no `block_id` grouping key. Regrade
  entries stay separate when they exist.
- Medium: No Easy result automatically enters M-02.

### E-05 corrected quality and token table

All values come from the 192 original public records. Validity and costs stay original. Slot 111 has no check observations. Its 13 checks are missing, not failed. Resource coverage is 192/192 for all reported measures. Checks use observed checks for each population. The original 13-per-slot denominator stays in the historical table.

| Pair | Arm | Valid / planned | Invalid | Fixed pass | Valid pass | Checks all observed | Checks valid | Input tokens total all / valid | Output tokens total all / valid | Total tokens total / median / max, all | Total tokens total / median / max, valid | Tokens per valid pass |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| LPE1 | E-05 LPE1 control | 5/8 | 3 | 1/8 | 1/5 | 62/104 (59.6%) | 50/65 (76.9%) | 148,669 / 54,168 | 99,083 / 26,920 | 247,752 / 19,128.5 / 64,928 | 81,088 / 17,930 / 20,129 | 247,752 |
| LPE1 | E-05 LPE1 facts | 7/8 | 1 | 3/8 | 3/7 | 69/104 (66.3%) | 69/91 (75.8%) | 169,873 / 155,026 | 114,467 / 69,939 | 284,340 / 31,606.5 / 59,375 | 224,965 / 30,436 / 53,042 | 94,780 |
| LPE2 | E-05 LPE2 control | 7/8 | 1 | 0/8 | 0/7 | 68/104 (65.4%) | 64/91 (70.3%) | 119,093 / 82,175 | 71,548 / 47,491 | 190,641 / 18,878 / 60,975 | 129,666 / 18,389 / 29,758 | undefined |
| LPE2 | E-05 LPE2 layout | 6/8 | 2 | 0/8 | 0/6 | 64/104 (61.5%) | 54/78 (69.2%) | 113,444 / 62,759 | 75,074 / 33,566 | 188,518 / 19,661 / 52,020 | 96,325 / 17,280.5 / 21,046 | undefined |
| LPE3 | E-05 LPE3 control | 6/8 | 2 | 0/8 | 0/6 | 54/104 (51.9%) | 45/78 (57.7%) | 225,752 / 157,749 | 175,736 / 76,573 | 401,488 / 43,927.5 / 89,593 | 234,322 / 35,702 / 67,738 | undefined |
| LPE3 | E-05 LPE3 developer frame | 6/8 | 2 | 0/8 | 0/6 | 60/104 (57.7%) | 51/78 (65.4%) | 135,325 / 78,437 | 72,517 / 34,011 | 207,842 / 17,067 / 63,448 | 112,448 / 15,527.5 / 36,658 | undefined |
| LPE4 | E-05 LPE4 control | 7/8 | 1 | 3/8 | 3/7 | 80/91 (87.9%) | 80/91 (87.9%) | 129,751 / 120,313 | 63,955 / 59,759 | 193,706 / 20,337.5 / 40,249 | 180,072 / 24,821 / 40,249 | 64,568.7 |
| LPE4 | E-05 LPE4 verify spec | 8/8 | 0 | 3/8 | 3/8 | 86/104 (82.7%) | 86/104 (82.7%) | 100,655 / 100,655 | 42,934 / 42,934 | 143,589 / 17,434 / 27,504 | 143,589 / 17,434 / 27,504 | 47,863 |
| LPE5 | E-05 LPE5 control | 7/8 | 1 | 2/8 | 2/7 | 76/104 (73.1%) | 70/91 (76.9%) | 101,704 / 79,924 | 69,588 / 51,271 | 171,292 / 18,414.5 / 40,097 | 131,195 / 18,089 / 31,548 | 85,646 |
| LPE5 | E-05 LPE5 quiet | 7/8 | 1 | 2/8 | 2/7 | 79/104 (76.0%) | 72/91 (79.1%) | 126,201 / 99,163 | 101,960 / 64,586 | 228,161 / 15,890 / 76,918 | 163,749 / 13,080 / 76,918 | 114,080.5 |
| LPE6 | E-05 LPE6 control | 7/8 | 1 | 0/8 | 0/7 | 65/104 (62.5%) | 56/91 (61.5%) | 108,689 / 91,256 | 89,279 / 42,394 | 197,968 / 18,647.5 / 64,318 | 133,650 / 18,324 / 33,930 | undefined |
| LPE6 | E-05 LPE6 lean | 7/8 | 1 | 0/8 | 0/7 | 63/104 (60.6%) | 55/91 (60.4%) | 93,283 / 79,381 | 53,203 / 34,226 | 146,486 / 17,858 / 32,879 | 113,607 / 17,274 / 22,955 | undefined |
| LPE7 | E-05 LPE7 control | 4/8 | 4 | 0/8 | 0/4 | 65/104 (62.5%) | 34/52 (65.4%) | 148,958 / 55,039 | 137,886 / 26,118 | 286,844 / 34,947 / 61,268 | 81,157 / 19,286 / 27,561 | undefined |
| LPE7 | E-05 LPE7 short prompt | 7/8 | 1 | 0/8 | 0/7 | 48/104 (46.2%) | 48/91 (52.7%) | 104,283 / 70,680 | 52,738 / 25,435 | 157,021 / 10,685 / 60,906 | 96,115 / 9,539 / 36,320 | undefined |
| LPE8 | E-05 LPE8 control | 7/8 | 1 | 2/8 | 2/7 | 77/104 (74.0%) | 71/91 (78.0%) | 105,296 / 91,140 | 50,912 / 33,757 | 156,208 / 17,615.5 / 31,311 | 124,897 / 16,834 / 25,081 | 78,104 |
| LPE8 | E-05 LPE8 scope in-process | 6/8 | 2 | 2/8 | 2/6 | 67/104 (64.4%) | 60/78 (76.9%) | 148,097 / 107,341 | 97,927 / 41,708 | 246,024 / 29,265.5 / 59,298 | 149,049 / 22,489 / 35,548 | 123,012 |
| LPE9 | E-05 LPE9 control | 8/8 | 0 | 1/8 | 1/8 | 79/104 (76.0%) | 79/104 (76.0%) | 115,244 / 115,244 | 61,738 / 61,738 | 176,982 / 16,880 / 65,237 | 176,982 / 16,880 / 65,237 | 176,982 |
| LPE9 | E-05 LPE9 no-bend | 6/8 | 2 | 0/8 | 0/6 | 57/104 (54.8%) | 52/78 (66.7%) | 115,306 / 99,394 | 64,951 / 53,321 | 180,257 / 22,407.5 / 45,872 | 152,715 / 24,899.5 / 45,872 | undefined |
| LPE10 | E-05 LPE10 control | 8/8 | 0 | 3/8 | 3/8 | 88/104 (84.6%) | 88/104 (84.6%) | 72,434 / 72,434 | 39,105 / 39,105 | 111,539 / 14,240 / 19,059 | 111,539 / 14,240 / 19,059 | 37,179.7 |
| LPE10 | E-05 LPE10 recent-8000 | 8/8 | 0 | 2/8 | 2/8 | 72/104 (69.2%) | 72/104 (69.2%) | 93,045 / 93,045 | 42,717 / 42,717 | 135,762 / 14,422 / 34,849 | 135,762 / 14,422 / 34,849 | 67,881 |
| LPE11 | E-05 LPE11 model-card | 6/8 | 2 | 0/8 | 0/6 | 64/104 (61.5%) | 51/78 (65.4%) | 271,250 / 142,934 | 104,438 / 54,321 | 375,688 / 27,085.5 / 101,234 | 197,255 / 18,255.5 / 101,093 | undefined |
| LPE11 | E-05 LPE11 greedy | 6/8 | 2 | 3/8 | 3/6 | 77/104 (74.0%) | 66/78 (84.6%) | 100,539 / 64,229 | 79,966 / 32,877 | 180,505 / 19,138.5 / 56,115 | 97,106 / 15,975 / 20,534 | 60,168.3 |
| LPE12 | E-05 LPE12 control | 7/8 | 1 | 3/8 | 3/7 | 73/104 (70.2%) | 73/91 (80.2%) | 136,417 / 104,429 | 104,699 / 47,152 | 241,116 / 19,668 / 89,535 | 151,581 / 19,605 / 34,533 | 80,372 |
| LPE12 | E-05 LPE12 follow-ups | 7/8 | 1 | 3/8 | 3/7 | 78/104 (75.0%) | 73/91 (80.2%) | 119,770 / 107,747 | 56,332 / 52,628 | 176,102 / 17,695 / 43,171 | 160,375 / 19,592 / 43,171 | 58,700.7 |

### E-05 corrected execution, retry, completion, and cost table

| Pair | Arm | Turns total / median / max, all | Turns total / median / max, valid | Tool calls total all / valid | Failed tools total all / valid | Compactions total all / valid | Wall total / median / max, all | Wall total / median / max, valid | Wall per valid pass | Follow-ups | Completion extras | Replacements | Redirects | Largest failed trial by tokens | Largest failed trial by wall | Largest failed trial by turns |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- | --- |
| LPE1 | E-05 LPE1 control | 811 / 56.5 / 200 | 211 / 38 / 61 | 805 / 205 | 13 / 8 | 14 / 4 | 1,996.9s / 147.1s / 588.3s | 580.2s / 121.0s / 155.0s | 1,996.9s | 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 | slot 52: 64,928 (invalid, agent_failed) | slot 3: 588.3s (invalid, agent_failed) | slot 3: 200 (invalid, agent_failed) |
| LPE1 | E-05 LPE1 facts | 644 / 54 / 200 | 444 / 50 / 119 | 637 / 437 | 12 / 11 | 16 / 12 | 1,734.0s / 154.0s / 472.3s | 1,261.7s / 148.7s / 323.9s | 578.0s | 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 | slot 100: 59,375 (invalid, agent_failed) | slot 100: 472.3s (invalid, agent_failed) | slot 100: 200 (invalid, agent_failed) |
| LPE2 | E-05 LPE2 control | 526 / 49.5 / 200 | 326 / 47 / 61 | 519 / 319 | 6 / 4 | 11 / 7 | 1,239.8s / 122.7s / 396.1s | 843.7s / 120.8s / 174.4s | undefined | 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 | slot 149: 60,975 (invalid, agent_failed) | slot 149: 396.1s (invalid, agent_failed) | slot 149: 200 (invalid, agent_failed) |
| LPE2 | E-05 LPE2 layout | 659 / 54.5 / 200 | 259 / 46 / 57 | 652 / 252 | 10 / 7 | 8 / 3 | 1,603.0s / 132.9s / 541.7s | 642.3s / 107.9s / 154.3s | undefined | 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 | slot 6: 52,020 (invalid, agent_failed) | slot 6: 541.7s (invalid, agent_failed) | slot 6: 200 (invalid, agent_failed) |
| LPE3 | E-05 LPE3 control | 904 / 98 / 200 | 504 / 80 / 135 | 896 / 496 | 14 / 14 | 26 / 14 | 2,487.4s / 252.8s / 702.8s | 1,255.5s / 186.2s / 350.2s | undefined | 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 | slot 11: 89,593 (invalid, agent_failed) | slot 11: 702.8s (invalid, agent_failed) | slot 11: 200 (invalid, agent_failed) |
| LPE3 | E-05 LPE3 developer frame | 659 / 47.5 / 200 | 259 / 41.5 / 60 | 653 / 253 | 9 / 5 | 11 / 5 | 1,547.7s / 111.8s / 463.3s | 664.0s / 101.0s / 171.1s | undefined | 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 | slot 59: 63,448 (invalid, agent_failed) | slot 155: 463.3s (invalid, agent_failed) | slot 59: 200 (invalid, agent_failed) |
| LPE4 | E-05 LPE4 control | 454 / 49 / 115 | 416 / 55 / 115 | 444 / 407 | 7 / 7 | 7 / 7 | 1,069.0s / 131.4s / 226.9s | 1,000.0s / 142.2s / 226.9s | 356.3s | 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 | slot 64: 38,930 (valid, failed) | slot 64: 226.9s (valid, failed) | slot 64: 115 (valid, failed) |
| LPE4 | E-05 LPE4 verify spec | 306 / 37.5 / 63 | 306 / 37.5 / 63 | 307 / 307 | 11 / 11 | 5 / 5 | 824.1s / 94.1s / 176.6s | 824.1s / 94.1s / 176.6s | 274.7s | 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 | slot 63: 27,504 (valid, failed) | slot 63: 176.6s (valid, failed) | slot 63: 63 (valid, failed) |
| LPE5 | E-05 LPE5 control | 519 / 48.5 / 200 | 319 / 41 / 66 | 512 / 312 | 11 / 10 | 9 / 7 | 1,255.6s / 121.4s / 404.6s | 851.1s / 111.0s / 181.5s | 627.8s | 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 | slot 66: 40,097 (invalid, agent_failed) | slot 66: 404.6s (invalid, agent_failed) | slot 66: 200 (invalid, agent_failed) |
| LPE5 | E-05 LPE5 quiet | 616 / 39.5 / 200 | 416 / 35 / 170 | 608 / 408 | 17 / 10 | 12 / 8 | 1,519.1s / 100.9s / 467.4s | 1,051.7s / 96.7s / 453.8s | 759.5s | 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 | slot 18: 76,918 (valid, failed) | slot 20: 467.4s (invalid, agent_failed) | slot 20: 200 (invalid, agent_failed) |
| LPE6 | E-05 LPE6 control | 525 / 46.5 / 200 | 325 / 44 / 85 | 518 / 318 | 8 / 8 | 9 / 5 | 1,266.6s / 128.1s / 429.8s | 836.8s / 125.8s / 179.1s | undefined | 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 | slot 168: 64,318 (invalid, agent_failed) | slot 168: 429.8s (invalid, agent_failed) | slot 168: 200 (invalid, agent_failed) |
| LPE6 | E-05 LPE6 lean | 488 / 32.5 / 200 | 288 / 31 / 72 | 479 / 279 | 23 / 20 | 6 / 4 | 1,017.6s / 90.6s / 320.4s | 697.2s / 82.6s / 143.2s | undefined | 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 | slot 120: 32,879 (invalid, agent_failed) | slot 120: 320.4s (invalid, agent_failed) | slot 120: 200 (invalid, agent_failed) |
| LPE7 | E-05 LPE7 control | 882 / 75.5 / 200 | 199 / 45 / 68 | 877 / 195 | 11 / 2 | 16 / 3 | 2,121.5s / 195.7s / 570.6s | 492.5s / 114.5s / 166.4s | undefined | 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 | slot 76: 61,268 (invalid, agent_failed) | slot 172: 570.6s (invalid, agent_failed) | slot 76: 200 (invalid, agent_failed) |
| LPE7 | E-05 LPE7 short prompt | 425 / 29.5 / 200 | 225 / 28 / 68 | 444 / 241 | 3 / 3 | 7 / 3 | 1,040.2s / 73.0s / 480.5s | 559.7s / 64.2s / 159.9s | undefined | 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 | slot 170: 60,906 (invalid, agent_failed) | slot 170: 480.5s (invalid, agent_failed) | slot 170: 200 (invalid, agent_failed) |
| LPE8 | E-05 LPE8 control | 470 / 40 / 200 | 270 / 38 / 46 | 462 / 262 | 6 / 6 | 8 / 6 | 1,068.5s / 100.9s / 384.7s | 683.7s / 99.5s / 112.8s | 534.2s | 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 | slot 31: 31,311 (invalid, agent_failed) | slot 31: 384.7s (invalid, agent_failed) | slot 31: 200 (invalid, agent_failed) |
| LPE8 | E-05 LPE8 scope in-process | 712 / 56 / 200 | 312 / 50.5 / 67 | 706 / 306 | 25 / 14 | 13 / 7 | 1,641.1s / 134.1s / 538.6s | 779.9s / 130.5s / 157.4s | 820.5s | 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 | slot 79: 59,298 (invalid, agent_failed) | slot 79: 538.6s (invalid, agent_failed) | slot 79: 200 (invalid, agent_failed) |
| LPE9 | E-05 LPE9 control | 384 / 44 / 107 | 384 / 44 / 107 | 376 / 376 | 11 / 11 | 8 / 8 | 1,028.3s / 109.8s / 273.1s | 1,028.3s / 109.8s / 273.1s | 1,028.3s | 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 | slot 180: 65,237 (valid, failed) | slot 180: 273.1s (valid, failed) | slot 180: 107 (valid, failed) |
| LPE9 | E-05 LPE9 no-bend | 561 / 58.5 / 200 | 352 / 58.5 / 96 | 557 / 346 | 99 / 14 | 10 / 9 | 1,331.9s / 146.3s / 381.7s | 917.6s / 146.3s / 218.9s | undefined | 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 | slot 36: 45,872 (valid, failed) | slot 179: 381.7s (invalid, agent_failed) | slot 179: 200 (invalid, agent_failed) |
| LPE10 | E-05 LPE10 control | 276 / 31.5 / 53 | 276 / 31.5 / 53 | 267 / 267 | 8 / 8 | 4 / 4 | 772.8s / 93.7s / 148.5s | 772.8s / 93.7s / 148.5s | 257.6s | 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 | slot 184: 16,972 (valid, failed) | slot 184: 99.5s (valid, failed) | slot 184: 41 (valid, failed) |
| LPE10 | E-05 LPE10 recent-8000 | 310 / 38 / 67 | 310 / 38 / 67 | 302 / 302 | 3 / 3 | 5 / 5 | 837.2s / 98.7s / 186.1s | 837.2s / 98.7s / 186.1s | 418.6s | 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 | slot 133: 34,849 (valid, failed) | slot 133: 186.1s (valid, failed) | slot 133: 67 (valid, failed) |
| LPE11 | E-05 LPE11 model-card | 789 / 54.5 / 200 | 389 / 39.5 / 191 | 783 / 383 | 26 / 23 | 23 / 11 | 1,705.2s / 144.9s / 436.7s | 998.7s / 111.6s / 436.7s | undefined | 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 | slot 138: 101,234 (invalid, agent_failed) | slot 43: 436.7s (valid, failed) | slot 138: 200 (invalid, agent_failed) |
| LPE11 | E-05 LPE11 greedy | 661 / 50 / 200 | 261 / 42.5 / 58 | 655 / 255 | 4 / 4 | 8 / 3 | 1,628.7s / 130.5s / 514.5s | 635.5s / 106.1s / 140.0s | 542.9s | 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 | slot 91: 56,115 (invalid, agent_failed) | slot 187: 514.5s (invalid, agent_failed) | slot 91: 200 (invalid, agent_failed) |
| LPE12 | E-05 LPE12 control | 538 / 49.5 / 200 | 338 / 48 / 72 | 530 / 330 | 13 / 11 | 12 / 6 | 1,447.9s / 139.1s / 574.1s | 873.9s / 126.5s / 162.3s | 482.6s | 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 | slot 96: 89,535 (invalid, agent_failed) | slot 96: 574.1s (invalid, agent_failed) | slot 96: 200 (invalid, agent_failed) |
| LPE12 | E-05 LPE12 follow-ups | 414 / 37 / 121 | 377 / 37 / 121 | 406 / 370 | 13 / 11 | 10 / 7 | 1,172.3s / 112.1s / 289.6s | 939.0s / 111.7s / 289.6s | 390.8s | 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 | slot 46: 43,171 (valid, failed) | slot 46: 289.6s (valid, failed) | slot 46: 121 (valid, failed) |

All 192 attempts used 5,025,831 tokens, 13,533 turns, 13,395 tool calls, 363 failed tool calls, 258 compactions, and 33,356.3s of summed trial time. Input tokens total 3,103,078. Output tokens total 1,922,753. The all-trial medians are 19,038.5 tokens and 124.8s. The 160 valid trials used 3,379,209 tokens, 7,766 turns, and 20,027.1 seconds. Their medians are 18,226 tokens and 112.6s. Across all attempts, 152,297.9 tokens, 410.1 turns, and 1,010.8s are spent per valid pass. All completion and retry counters except failed tool calls are measured zero. These counters are `followups`, `empty_turns`, `refused_finishes`, `question_turns`, `completion_unverified`, guard blocks, guard replacements, timeout replacements, verification redirects, Goal events, and acceptance events. `tokens_per_second`, `budget`, per-trial monetary cost, and the final billing record are missing. The campaign GPU estimate stays about $12. Slot 138 (LPE11 model-card control, invalid) is the largest token failure with 101,234 tokens. It reached the request limit. Slot 3 (LPE1 control, invalid) reached 200 turns. Slot 11 (LPE3 control, invalid) is the largest wall failure with 702.8 seconds. Slot 179 (LPE9 treatment, invalid) has 84 failed tool calls. Slot 36 (LPE9 treatment, valid failed) is the largest valid failed trial by tokens with 45,872 tokens. Slot 64 (LPE4 control, valid failed) used 38,930 tokens. Slot 111 has no check observations.

## Dated note (2026-12-29): completed paired regrade

The paired offline regrade completed at Satyrn Evals `7e90951`. 191 of 192
submissions completed. Slot 111 stays missing because its verifier workspace is
partial. One valid original pass changes to failed:
`pydantic-evals-20261229T054519Z-f03679` uses a fixed epoch timestamp. The
other 32 valid original passes stay 32 valid all-check regrade passes. Original
validity, costs, case IDs, and hashes stay unchanged. Read the
[E-04 and E-05 paired regrade assessment](2026-12-29-e04-e05-regrade-assessment.md).
No inference ran for the regrade.
