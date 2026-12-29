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
