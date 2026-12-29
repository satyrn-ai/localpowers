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

Pax plain used more tokens, wall time, failed tool calls, and compactions than
stock plain, while neither plain cell passed. On the collection case, Pax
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
