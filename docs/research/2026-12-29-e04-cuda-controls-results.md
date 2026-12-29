# E-04 CUDA controls results

- Date: 2026-12-29
- Status: complete. All 32 fixed slots completed. The block closes E-04 as a
  descriptive transfer study. It selects no general Medium default.
- Preregistration:
  [E-04 CUDA controls preregistration](2026-12-28-e04-cuda-controls-preregistration.md)
- Related records: [E-04 CUDA pilot results](2026-12-28-e04-cuda-pilot-results.md)
  and [E-04 CUDA proc verification](2026-12-29-e04-cuda-proc-verification.md).
- Raw evidence root: `localpowers-evidence/e04-cuda-counted-2026-12-29`
- Manifest: `localpowers-evidence/e04-cuda-counted-2026-12-29.manifest.jsonl`,
  SHA-256
  `7b744266bf06de7a8685d9bc2ccd8cd53f1c7ea3fd5076336f884bc482a2ca46`,
  9 files.

## Fixed sample

The block used four Secure RTX 4090 24 GB workers in EUR-IS-2 on one pinned
CUDA stack. Each worker ran eight slots in its fixed schedule column. All 32
slots wrote `result.json`: 30 are mechanically valid and 2 are mechanically
invalid. No slot is `missing_record`. No configuration mismatch or runner
halt occurred. Both invalid slots stay in the fixed denominator and were not
replaced.

One provisional fourth pod failed qualification because its host used cgroup
v1. It was terminated before any counted slot and replaced by a cgroup v2 host.
The replacement worker started later. It kept its fixed cell order, so every
worker still saw each cell twice.

| Item | Value |
| --- | --- |
| Model | `satyrn-local/ternary-bonsai-2-9b` |
| Weights SHA-256 | `3561df7ac7d26a71ffa991ac2db740b10841c3a350aa2676ccd3ff5d428b4e8b` |
| Model profile SHA-256 | `14889906891bb7b0d768a37d44dc4aa3dc2b084125648a92537f5b6ff16fb3f4` |
| Host profile SHA-256 | `534bb23d6106c63cdfcedd66b0a043034615fd7bef4d771fadb55c00e1c7f567` |
| Native library SHA-256 | `bf8ad2853b8445e945ad43a91eed0348b40de9c733f55328961020c4168ce350` |
| Satyrn Evals | `e91d7e2` |
| Satyrn Agent | `d307bf8` |
| ds4-py | `caa0efa` |
| ds4 patch tree | `b28aef393a2d` |
| GPU | Secure NVIDIA GeForce RTX 4090, 24 GB, EUR-IS-2, cgroup v2 |
| Driver and CUDA | driver 595.112.13, CUDA 13.2 |
| Image | `runpod/pytorch:3.1.1-cu1320-torch2150-ubuntu2404` |
| Runner block | `e04-cuda-20261229` |
| Counted wall time | 03:29:26Z to 04:12:08Z, 42 min 42 s |
| Sum of trial wall time | 5,684.0 s (1.58 GPU hours) |
| Estimated GPU spend | about $3.8 including setup, capacity retries, and idle time; below the $12 cap |

The native library was built once and copied to all four workers after the
source and binding check. The verification record used a library digest
`4a8d626ac86f7df1e940dd4bd9ce9de2ef51c45b0e6ad74c615d7d3140944c12`
from the same source and flags. Build output paths differ across builds, so
the campaign used the single shared copy for all slots. The final billing
record was not available.

The runtime records do not include sampling values, and the model profile was
not applied, as the preregistration required. This is the known configuration
identity gap. The records prove the pinned command, inputs, case, agent, model,
and host identity; they do not prove the true runtime sampling values.

## Cell summary

The four cells are A stock plain, B stock collection, C Pax plain, and D Pax
collection.

| Measure | A stock plain | B stock collection | C Pax plain | D Pax collection |
| --- | ---: | ---: | ---: | ---: |
| Fixed-sample passes | 0/8 | 6/8 | 0/8 | 7/8 |
| Valid-only passes | 0/7 | 6/7 | 0/8 | 7/8 |
| Checks, all records | 64/104 | 83/104 | 65/104 | 102/104 |
| Checks, valid records | 57/91 | 83/91 | 65/104 | 102/104 |
| Invalid slots | 1 | 1 | 0 | 0 |
| Missing records | 0 | 0 | 0 | 0 |
| Total tokens, all / valid | 190,205 / 152,835 | 138,045 / 81,524 | 324,021 / 324,021 | 143,854 / 143,854 |
| Total tokens median, all / valid | 20,144.5 / 19,156 | 10,845.5 / 10,295 | 31,921.5 / 31,921.5 | 16,545 / 16,545 |
| Input tokens total, all / valid | 118,335 / 105,244 | 72,306 / 54,590 | 252,003 / 252,003 | 105,104 / 105,104 |
| Output tokens total, all / valid | 71,870 / 47,591 | 65,739 / 26,934 | 72,018 / 72,018 | 38,750 / 38,750 |
| Wall total, all / valid | 1,375.9s / 871.2s | 1,071.2s / 590.2s | 2,135.4s / 2,135.4s | 1,101.4s / 1,101.4s |
| Wall median, all / valid | 113.6s / 104.0s | 78.6s / 73.3s | 142.2s / 142.2s | 143.1s / 143.1s |
| Turns median, all / valid | 50.0 / 47 | 30.5 / 29 | 39.0 / 39.0 | 37.5 / 37.5 |
| Tool calls median, all / valid | 48.5 / 46 | 29.5 / 28 | 38.0 / 38.0 | 36.5 / 36.5 |
| Failed tool calls total | 20 | 13 | 17 | 5 |
| Compactions total | 8 | 5 | 18 | 5 |

## Per-slot records

| Slot | Cell | Mechanical | Outcome | Checks | Turns | Tool calls | Failed tools | Tokens | Wall | Run |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | A stock plain | valid | failed | 11/13 | 31 | 29 | 1 | 10230 | 73.1s | `pydantic-evals-20261229T032928Z-0edb61` |
| 2 | B stock collection | valid | passed | 13/13 | 27 | 26 | 1 | 11396 | 72.7s | `pydantic-evals-20261229T032932Z-f8e137` |
| 3 | C Pax plain | valid | failed | 8/13 | 93 | 92 | 1 | 40995 | 323.1s | `pydantic-evals-20261229T033805Z-2cf232` |
| 4 | D Pax collection | valid | passed | 13/13 | 38 | 37 | 2 | 16756 | 166.3s | `pydantic-evals-20261229T032935Z-617818` |
| 5 | B stock collection | valid | passed | 13/13 | 27 | 26 | 1 | 8402 | 58.3s | `pydantic-evals-20261229T033047Z-4c2cd7` |
| 6 | C Pax plain | valid | failed | 8/13 | 34 | 33 | 2 | 33616 | 133.5s | `pydantic-evals-20261229T033050Z-9842f0` |
| 7 | D Pax collection | valid | passed | 13/13 | 27 | 26 | 0 | 13368 | 109.9s | `pydantic-evals-20261229T034334Z-e56668` |
| 8 | A stock plain | valid | failed | 7/13 | 35 | 34 | 1 | 15544 | 92.5s | `pydantic-evals-20261229T033227Z-cc0240` |
| 9 | C Pax plain | valid | failed | 7/13 | 25 | 24 | 0 | 12493 | 85.7s | `pydantic-evals-20261229T033150Z-bbe97c` |
| 10 | D Pax collection | valid | passed | 13/13 | 41 | 40 | 1 | 28008 | 154.8s | `pydantic-evals-20261229T033309Z-83fd72` |
| 11 | A stock plain | invalid | agent_failed | 7/13 | 200 | 200 | 1 | 37370 | 504.7s | `pydantic-evals-20261229T034529Z-975823` |
| 12 | B stock collection | valid | passed | 13/13 | 29 | 28 | 1 | 8347 | 73.3s | `pydantic-evals-20261229T033405Z-5ddf35` |
| 13 | D Pax collection | valid | passed | 13/13 | 57 | 56 | 0 | 22760 | 172.6s | `pydantic-evals-20261229T033320Z-80b3d6` |
| 14 | A stock plain | valid | failed | 7/13 | 56 | 54 | 1 | 19156 | 131.9s | `pydantic-evals-20261229T033550Z-29e276` |
| 15 | B stock collection | invalid | agent_failed | 0/13 | 200 | 200 | 1 | 56521 | 481.0s | `pydantic-evals-20261229T035359Z-1f7b9d` |
| 16 | C Pax plain | valid | failed | 9/13 | 200 | 199 | 3 | 62756 | 511.2s | `pydantic-evals-20261229T033524Z-fb69fc` |
| 17 | D Pax collection | valid | passed | 13/13 | 30 | 29 | 0 | 16334 | 114.4s | `pydantic-evals-20261229T033618Z-ee6390` |
| 18 | C Pax plain | valid | failed | 9/13 | 34 | 33 | 2 | 15359 | 120.0s | `pydantic-evals-20261229T033807Z-6b4857` |
| 19 | B stock collection | valid | passed | 13/13 | 43 | 42 | 6 | 16659 | 95.8s | `pydantic-evals-20261229T040206Z-123170` |
| 20 | A stock plain | valid | failed | 8/13 | 44 | 43 | 4 | 27526 | 104.0s | `pydantic-evals-20261229T034401Z-f7b04c` |
| 21 | A stock plain | valid | failed | 8/13 | 47 | 46 | 5 | 17994 | 96.1s | `pydantic-evals-20261229T033817Z-c5570d` |
| 22 | D Pax collection | valid | failed | 11/13 | 41 | 40 | 0 | 23029 | 163.8s | `pydantic-evals-20261229T034012Z-feb45c` |
| 23 | C Pax plain | valid | failed | 7/13 | 44 | 43 | 3 | 30227 | 150.8s | `pydantic-evals-20261229T040348Z-1a5935` |
| 24 | B stock collection | valid | failed | 5/13 | 64 | 63 | 1 | 18967 | 145.1s | `pydantic-evals-20261229T034551Z-b1693d` |
| 25 | B stock collection | valid | passed | 13/13 | 25 | 24 | 1 | 7458 | 61.1s | `pydantic-evals-20261229T033958Z-da3422` |
| 26 | A stock plain | valid | failed | 7/13 | 53 | 51 | 1 | 21133 | 123.1s | `pydantic-evals-20261229T034302Z-0856cc` |
| 27 | D Pax collection | valid | passed | 13/13 | 22 | 21 | 1 | 8977 | 88.1s | `pydantic-evals-20261229T040624Z-7591dc` |
| 28 | C Pax plain | valid | failed | 9/13 | 25 | 24 | 0 | 11778 | 86.5s | `pydantic-evals-20261229T034821Z-b31a9e` |
| 29 | C Pax plain | valid | failed | 8/13 | 200 | 199 | 6 | 116797 | 724.6s | `pydantic-evals-20261229T034104Z-7ffefb` |
| 30 | B stock collection | valid | passed | 13/13 | 32 | 31 | 1 | 10295 | 83.9s | `pydantic-evals-20261229T034510Z-9851f2` |
| 31 | A stock plain | valid | failed | 9/13 | 122 | 120 | 6 | 41252 | 250.6s | `pydantic-evals-20261229T040757Z-3ab871` |
| 32 | D Pax collection | valid | passed | 13/13 | 37 | 36 | 1 | 14622 | 131.4s | `pydantic-evals-20261229T034953Z-6bf487` |

## Invalid slots

Slots 11 and 15 both stopped at the 200 request limit. Both have
`status: agent_failed`, `mechanical_status: invalid`, `agent_exit_code: 1`,
`error: null`, a complete cleanup record, 200 turns, and 200 tool calls.
Slot 11 is in A stock plain and passed 7 of 13 checks. Slot 15 is in B stock
collection and passed 0 of 13 checks. Their `agent.stderr.log` files record
`The next request would exceed the request_limit of 200`. They stay in the
fixed denominator. Slot 16 and slot 29 also reached 200 turns but finished
mechanically valid as failed trials.

## Interpretation

The collection transfers to the CUDA stack for both frontends. Stock plain
passed 0 of 8 fixed slots while stock collection passed 6 of 8. Pax plain
passed 0 of 8 while Pax collection passed 7 of 8. The direction agrees with the
Mac Easy collection result. The study does not test statistical significance
and does not pool Mac and CUDA results.

Pax plain used more tokens, wall time, and compactions than stock plain. Stock
plain had 20 failed tool calls and Pax plain had 17. Neither plain cell passed. On the collection case, Pax
passed 7 of 8 against stock's 6 of 8 and passed 102 of 104 checks against 83 of
104. The sample is descriptive. Do not select Pax as the general Medium default
from this block.

The two invalid slots are both in stock cells and both hit the fixed 200
request limit. They lower the stock valid-only denominators but do not change
the fixed-sample direction. The failures are counted; no replacement slot ran.

## Closure

E-04 is complete. The matched CUDA host comparison and the fresh Easy
collection result exist for all four cells. The next Easy work is the five
LP.5c corrections and the E-05 lesson repeats, with separate approvals. The
first Medium work is M-01 qualification preparation.

## Dated correction (2026-12-29)

- Failed tool calls: The interpretation section reverses the failed tool call
  comparison. Stock plain had 20 failed tool calls. Pax plain had 17 failed
  tool calls. Pax plain used more tokens, wall time, and compactions than stock
  plain. Both plain cells passed 0 of 8 fixed slots. The original table and
  32-slot denominator do not change.
- Sampling and seed evidence: The preregistration required actual sampling
  values and seed policy evidence. The public records lack these values. The
  model profile was not applied. The configuration identity gap remains. Do
  not infer runtime sampling values from the command.
- Approval timing: The counted block completed from 03:29:26Z to 04:12:08Z on
  2026-12-29. Commit `3b8e15c` (2026-12-29 03:07:28Z) added
  [E-04 CUDA proc verification](2026-12-29-e04-cuda-proc-verification.md) and
  still described the counted approval as pending. Commit `6eec360`
  (2026-12-29 04:19:59Z) recorded the completed fields with the
  [E-04 preregistration](2026-12-28-e04-cuda-controls-preregistration.md) after
  the block ended. The tracked record has no dated approval or frozen plan
  evidence before slot 1. The worker archives hold `plan.json` per worker.
  This record discloses the timing gap. Do not infer that the spending was
  unauthorized.
- Missing measures: This record does not report all completion, retry,
  resource, and cost measures. The 32 worker summaries lack the follow-up
  measure. Mark these measures unavailable in this record until a corrected
  report supplies them. The original totals, medians, fixed sample, and
  validity do not change.
- Regrades and identity: A regrade stays separate from the original scores. It
  keeps the original public record, original validity, and original costs. Do
  not count a regrade as a new trial. All 32 runs have verifier workspaces in
  the four worker archives. No run has `workspace-launch.sha256` or
  `workspace-final.sha256`. Workspace identity is weaker than E-05. The local
  regrade inventory records this coverage.
- Review and scorecards: Add block-aware scorecard entries after
  reconciliation. Formal PR review stays pending until a pull request exists.

## Dated correction (2026-12-29): corrected measures and regrade status

- Corrected narrative: The interpretation now states that stock plain had 20
  failed tool calls and Pax plain had 17. The rest of the failed tool call
  correction stays unchanged.
- Corrected measures: The tables below use the 32 original public records.
  They supply the omitted completion, retry, resource, and maximum measures.
  All measures have 32 of 32 observations. The original validity labels,
  fixed sample, totals, medians, and costs do not change. E-04 still has 30
  valid trials and 2 invalid trials.
- Missing measures: `tokens_per_second`, `budget`, per-trial monetary cost, the
  final billing record, sampling values, and seed evidence stay missing.
  Completion and retry counters other than failed tool calls are measured zero
  in the original public records. The campaign GPU estimate stays about $3.8.
- Gaps kept visible: The sampling and seed gap stays open. The approval timing
  gap stays disclosed. All 32 runs have no launch or final workspace digest
  file. Workspace identity stays weaker than E-05.
- Regrade status: The paired offline regrade stopped before execution because
  the corrected Easy static checks reject valid retained implementations. Read
  the [E-04 and E-05 paired regrade assessment](2026-12-29-e04-e05-regrade-assessment.md).
  This record publishes no regrade grade. The original records and costs stay
  authoritative.
- Scorecards: The original E-04 public records now have sanitized scorecard
  entries. The current scorecard schema has no `block_id` grouping key. Regrade
  entries stay separate when they exist.

### E-04 corrected quality and token table

All values come from the 32 original public records. Validity and costs stay original. `Missing` is distinct from `0`. Resource coverage is 32/32 for all reported measures.

| Cell | Arm | Valid / planned | Invalid | Fixed pass | Valid pass | Checks all | Checks valid | Input tokens total all / valid | Output tokens total all / valid | Total tokens total / median / max, all | Total tokens total / median / max, valid | Tokens per valid pass |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| A | E-04 A stock plain | 7/8 | 1 | 0/8 | 0/7 | 64/104 (61.5%) | 57/91 (62.6%) | 118,335 / 105,244 | 71,870 / 47,591 | 190,205 / 20,144.5 / 41,252 | 152,835 / 19,156 / 41,252 | undefined |
| B | E-04 B stock collection | 7/8 | 1 | 6/8 | 6/7 | 83/104 (79.8%) | 83/91 (91.2%) | 72,306 / 54,590 | 65,739 / 26,934 | 138,045 / 10,845.5 / 56,521 | 81,524 / 10,295 / 18,967 | 23,007.5 |
| C | E-04 C pax plain | 8/8 | 0 | 0/8 | 0/8 | 65/104 (62.5%) | 65/104 (62.5%) | 252,003 / 252,003 | 72,018 / 72,018 | 324,021 / 31,921.5 / 116,797 | 324,021 / 31,921.5 / 116,797 | undefined |
| D | E-04 D pax collection | 8/8 | 0 | 7/8 | 7/8 | 102/104 (98.1%) | 102/104 (98.1%) | 105,104 / 105,104 | 38,750 / 38,750 | 143,854 / 16,545 / 28,008 | 143,854 / 16,545 / 28,008 | 20,550.6 |

### E-04 corrected execution, retry, completion, and cost table

| Arm | Turns total / median / max, all | Turns total / median / max, valid | Tool calls total all / valid | Failed tools total all / valid | Compactions total all / valid | Wall total / median / max, all | Wall total / median / max, valid | Wall per valid pass | Follow-ups | Completion extras | Replacements | Redirects | Largest failed trial by tokens | Largest failed trial by wall | Largest failed trial by turns |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- | --- |
| E-04 A stock plain | 588 / 50 / 200 | 388 / 47 / 122 | 577 / 377 | 20 / 19 | 8 / 6 | 1,375.9s / 113.6s / 504.7s | 871.2s / 104.0s / 250.6s | undefined | 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 | slot 31: 41,252 (valid, failed) | slot 11: 504.7s (invalid, agent_failed) | slot 11: 200 (invalid, agent_failed) |
| E-04 B stock collection | 447 / 30.5 / 200 | 247 / 29 / 64 | 440 / 240 | 13 / 12 | 5 / 2 | 1,071.2s / 78.6s / 481.0s | 590.2s / 73.3s / 145.1s | 178.5s | 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 | slot 15: 56,521 (invalid, agent_failed) | slot 15: 481.0s (invalid, agent_failed) | slot 15: 200 (invalid, agent_failed) |
| E-04 C pax plain | 655 / 39 / 200 | 655 / 39 / 200 | 647 / 647 | 17 / 17 | 18 / 18 | 2,135.4s / 142.2s / 724.6s | 2,135.4s / 142.2s / 724.6s | undefined | 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 | slot 29: 116,797 (valid, failed) | slot 29: 724.6s (valid, failed) | slot 16: 200 (valid, failed) |
| E-04 D pax collection | 293 / 37.5 / 57 | 293 / 37.5 / 57 | 285 / 285 | 5 / 5 | 5 / 5 | 1,101.4s / 143.1s / 172.6s | 1,101.4s / 143.1s / 172.6s | 157.3s | 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 | slot 22: 23,029 (valid, failed) | slot 22: 163.8s (valid, failed) | slot 22: 41 (valid, failed) |

All 32 attempts used 796,125 tokens, 1,983 turns, 1,949 tool calls, 55 failed tool calls, 36 compactions, and 5,684.0s of summed trial time. The all-trial medians are 17,375 tokens and 121.5s. The 30 valid trials used 702,234 tokens, 1,583 turns, and 4,698.3 seconds. Their medians are 16,707.5 tokens and 117.2s. Across all attempts, 61,240.4 tokens, 152.5 turns, and 437.2s are spent per valid pass. All completion and retry counters except failed tool calls are measured zero. These counters are `followups`, `empty_turns`, `refused_finishes`, `question_turns`, `completion_unverified`, guard blocks, guard replacements, timeout replacements, verification redirects, Goal events, and acceptance events. `tokens_per_second`, `budget`, per-trial monetary cost, sampling values, and seed evidence are missing. Slot 29 (Pax plain, valid failed) is the largest token failure with 116,797 tokens and 724.6s. Slot 16 (Pax plain, valid failed) reached 200 turns. Slot 11 (stock plain, invalid) is the largest invalid wall failure with 504.7s. Slot 15 (stock collection, invalid) used 56,521 tokens. The campaign GPU estimate stays about $3.8 and the final billing record is missing.

## Dated note (2026-12-29): completed paired regrade

The paired offline regrade completed at Satyrn Evals `7e90951`. All 32 E-04
submissions completed. The 13 valid original passes stay 13 valid all-check
regrade passes. No valid original status changed. Original validity, costs,
case IDs, and hashes stay unchanged. Read the
[E-04 and E-05 paired regrade assessment](2026-12-29-e04-e05-regrade-assessment.md).
No inference ran for the regrade.
