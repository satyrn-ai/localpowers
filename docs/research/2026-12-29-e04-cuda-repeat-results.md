# E-04 CUDA repeat results

- Date: 2026-12-29
- Status: complete. All 16 fixed slots ran and completed. The block is a
  descriptive E-04 repeat on the current local integration stack. Do not pool
  it with the historical 32-slot E-04 block or Mac Metal results.
- Preregistration:
  [E-04 CUDA repeat n=16 preregistration](2026-12-29-e04-cuda-repeat-preregistration.md)
- Related records: [E-04 CUDA controls results](2026-12-29-e04-cuda-controls-results.md)
  and [E-04 CUDA proc verification](2026-12-29-e04-cuda-proc-verification.md).
- Raw evidence root: `localpowers-evidence/e04-cuda-repeat-20261229`
- Manifest:
  `localpowers-evidence/e04-cuda-repeat-20261229.manifest.jsonl`, SHA-256
  `f42d6564ad90cfab1f0d578e573da31b5007765d2103abe54385980f0e4b0a66`,
  8 files.

## Fixed sample and stack

Four Secure RTX 4090 24 GB workers in EUR-IS-2 ran four slots each in the
fixed schedule. All 16 slots wrote `result.json`. All 16 are mechanically
valid. No slot is `missing_record`. No runner halt or configuration mismatch
occurred. All four pods were terminated after retrieval. Provisional
fourth-worker pods on cgroup v1 hosts failed qualification and were terminated
before any counted slot; the cgroup v2 replacement qualified.

| Item | Value |
| --- | --- |
| Model | `satyrn-local/ternary-bonsai-2-9b` |
| Weights SHA-256 | `3561df7ac7d26a71ffa991ac2db740b10841c3a350aa2676ccd3ff5d428b4e8b` |
| Model profile SHA-256 | `14889906891bb7b0d768a37d44dc4aa3dc2b084125648a92537f5b6ff16fb3f4` |
| Host profile SHA-256 | `534bb23d6106c63cdfcedd66b0a043034615fd7bef4d771fadb55c00e1c7f567` |
| Native library SHA-256 | `3c6e797f0a090923f7c1f2e5348bdcdb8a2b20bc0d254be1484a91a0360f239e` |
| ABI manifest SHA-256 | `7188b161b95b9b7a525f333c5dce68737e740ea967b7ed6827f0ab7b5cbb3251` |
| Satyrn Evals | `7e90951` |
| Satyrn Agent | `be15c7b` |
| ds4-py | `caa0efa` |
| GPU | Secure NVIDIA GeForce RTX 4090, 24 GB, EUR-IS-2, cgroup v2 |
| Driver and CUDA | driver 595.112.13, CUDA 13.2 |
| Image | `runpod/pytorch:3.1.1-cu1320-torch2150-ubuntu2404` |
| Runner block | `e04-cuda-repeat-20261229` |
| Counted wall time | 18:29:47Z to 18:49:22Z, 19 min 35 s |
| Sum of trial wall time | 3,533.4 s (0.98 GPU hours) |
| Estimated GPU spend | about $5 including setup and replacement provisioning; below the $12 cap |

The native library and its ABI manifest came from one canonical build
generation and were copied to all four workers. The six installed ds4-py
`caa0efa` source files matched across all four workers. The case hashes matched
the frozen inputs: plain `53802b56d877ab9556cba9165625df37ff06b156a1a517546c631b9616370bfc`
and collection `2004b1433558ed4022a3f52961e214184e8cbf8f2f01c9b0bb102b66f9916e9b`.
The public records show `remediations: none`, `context_files: false`,
`skills: false`, and the declared tool allowlist in every slot.

The runtime records do not include sampling values, and the model profile was
not applied, as the preregistration required. Sampling values, seed policy,
`tokens_per_second`, `budget`, per-trial monetary cost, and the final billing
record are missing. Keep these values marked missing. Do not infer runtime
sampling from the command or the profile file.

## Cell summary

The four cells are A stock plain, B stock collection, C Pax plain, and D Pax
collection. Each cell has 4 scheduled slots.

| Measure | A stock plain | B stock collection | C Pax plain | D Pax collection |
| --- | ---: | ---: | ---: | ---: |
| Fixed-sample passes | 1/4 | 3/4 | 0/4 | 1/4 |
| Valid-only passes | 1/4 | 3/4 | 0/4 | 1/4 |
| Checks, all records | 42/52 (80.8%) | 51/52 (98.1%) | 37/52 (71.2%) | 42/52 (80.8%) |
| Checks, valid records | 42/52 (80.8%) | 51/52 (98.1%) | 37/52 (71.2%) | 42/52 (80.8%) |
| Invalid slots | 0 | 0 | 0 | 0 |
| Missing records | 0 | 0 | 0 | 0 |
| False completions | 3 | 1 | 4 | 3 |
| Input tokens total | 66,798 | 50,393 | 109,090 | 110,415 |
| Output tokens total | 45,040 | 31,926 | 42,330 | 43,948 |
| Total tokens total / median / max | 111,838 / 23,542.5 / 52,963 | 82,319 / 12,885.5 / 49,150 | 151,420 / 26,494.5 / 78,818 | 154,363 / 29,131.5 / 83,819 |
| Tokens per valid pass | 111,838 | 27,439.7 | undefined | 154,363 |
| Wall total / median / max | 701.9s / 132.3s / 344.4s | 624.3s / 96.5s / 374.9s | 1,122.2s / 208.4s / 567.9s | 1,085.0s / 209.6s / 527.9s |
| Wall per valid pass | 701.9s | 208.1s | undefined | 1,085.0s |
| Turns total / median / max | 262 / 49 / 135 | 229 / 32.5 / 140 | 283 / 50 / 138 | 311 / 50.5 / 182 |
| Tool calls total / median | 258 / 48 | 225 / 31.5 | 279 / 49 | 307 / 49.5 |
| Failed tool calls total | 8 | 6 | 7 | 3 |
| Compactions total | 5 | 4 | 9 | 9 |
| Out-of-layout records | 1 | 0 | 1 | 0 |

A false completion is a trial with agent exit code 0 and at least one failed
grader check. All 16 trials have agent exit code 0, complete cleanup, and no
cleanup error. There are no cleanup exit 124 or 125 cases. The cleanup-exit
sensitivity is empty.

All 16 conversations reached `agent_end` and agent exit 0. The block used
499,940 total tokens, 1,085 turns, 1,069 tool calls, 24 failed tool calls, 27
compactions, and 3,533.4s of summed trial wall time. The 24 failed tool calls
have 24 `retried` tool outcomes in the session events. The counters for
follow-ups, empty turns, refused finishes, question turns, verification
redirects, completion-unverified closures, guard blocks, guard replacements,
timeout replacements, acceptance checks, acceptance failures, acceptance
timeouts, and Goal events are all measured zero.

## Per-slot records

| Slot | Cell | Mechanical | Outcome | Checks | Turns | Tool calls | Failed tools | Tokens | Wall | False completion | Run |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 1 | A stock plain | valid | failed | 12/13 | 135 | 134 | 4 | 52,963 | 344.4s | yes | `pydantic-evals-20261229T182946Z-f931e7` |
| 2 | B stock collection | valid | passed | 13/13 | 35 | 34 | 1 | 16,877 | 111.7s | no | `pydantic-evals-20261229T182950Z-9089cf` |
| 3 | C Pax plain | valid | failed | 12/13 | 45 | 44 | 0 | 21,985 | 209.6s | yes | `pydantic-evals-20261229T182950Z-7850dd` |
| 4 | D Pax collection | valid | failed | 7/13 | 182 | 181 | 3 | 83,819 | 527.9s | yes | `pydantic-evals-20261229T182949Z-13d0a0` |
| 5 | B stock collection | valid | passed | 13/13 | 140 | 139 | 1 | 49,150 | 374.9s | no | `pydantic-evals-20261229T183543Z-3cccc1` |
| 6 | C Pax plain | valid | failed | 7/13 | 138 | 137 | 3 | 78,818 | 567.9s | yes | `pydantic-evals-20261229T183155Z-e1eb14` |
| 7 | D Pax collection | valid | failed | 11/13 | 50 | 49 | 0 | 25,245 | 205.1s | yes | `pydantic-evals-20261229T183334Z-feb0a2` |
| 8 | A stock plain | valid | passed | 13/13 | 48 | 47 | 2 | 18,475 | 103.2s | no | `pydantic-evals-20261229T183847Z-c5d477` |
| 9 | C Pax plain | valid | failed | 11/13 | 55 | 54 | 1 | 31,004 | 207.2s | yes | `pydantic-evals-20261229T184208Z-385636` |
| 10 | D Pax collection | valid | passed | 13/13 | 28 | 27 | 0 | 12,281 | 137.9s | no | `pydantic-evals-20261229T184138Z-bd53d5` |
| 11 | A stock plain | valid | failed | 11/13 | 29 | 28 | 1 | 11,790 | 92.8s | yes | `pydantic-evals-20261229T183713Z-ce72b5` |
| 12 | B stock collection | valid | passed | 13/13 | 24 | 23 | 1 | 7,398 | 56.4s | no | `pydantic-evals-20261229T184039Z-115aa3` |
| 13 | D Pax collection | valid | failed | 11/13 | 51 | 50 | 0 | 33,018 | 214.0s | yes | `pydantic-evals-20261229T184547Z-a8d28c` |
| 14 | A stock plain | valid | failed | 6/13 | 50 | 49 | 1 | 28,610 | 161.5s | yes | `pydantic-evals-20261229T184411Z-becac5` |
| 15 | B stock collection | valid | failed | 12/13 | 30 | 29 | 3 | 8,894 | 81.3s | yes | `pydantic-evals-20261229T183900Z-623138` |
| 16 | C Pax plain | valid | failed | 7/13 | 45 | 44 | 3 | 19,613 | 137.6s | yes | `pydantic-evals-20261229T184143Z-b00deb` |

The largest failed trials by tokens, wall time, and turns were slot 1 in A
(52,963; 344.4s; 135), slot 15 in B (8,894; 81.3s; 30), slot 6 in C (78,818;
567.9s; 138), and slot 4 in D (83,819; 527.9s; 182).

## Check failures and tool boundaries

The block has 36 failed checks across 11 slots and 172 passed checks out of
208 observed checks. The failed checks were timestamp-awareness 9 times,
positional constructor 6, one card per complaint 5, card agent name/text/date
5, seeded scope-creep complaint 3, board 200 response 2, board heading 2,
shared layout 2, and module-level seeded list 2.

Session events show no `mktemp` error. They show five outside-workspace
`read_file` errors in stock plain slots 1 (3) and 14 (2). The block has two
out-of-layout records: slot 8 wrote `pyproject.toml`, and slot 16 created
`models/__init__.py`. These records show tool and workspace boundary events.
They stay in the fixed sample and are not retried or removed.

## Direction and interpretation

- Stock row, collection against plain: B passed 3/4 against A 1/4, passed
  51/52 checks against 42/52, used fewer median tokens (12,885.5 against
  23,542.5), and used less median wall time (96.5s against 132.3s). The
  observed direction favors the collection.
- Pax row, collection against plain: D passed 1/4 against C 0/4, passed
  42/52 checks against 37/52, used fewer failed tool calls (3 against 7), and
  had similar median wall time (209.6s against 208.4s). D used more median
  tokens (29,131.5 against 26,494.5). The observed fixed-pass and check
  direction is positive for the collection, but the sample is small and does
  not reproduce the larger historical E-04 gap.
- Plain column, stock against Pax: A passed 1/4 against C 0/4, passed 42/52
  checks against 37/52, and used lower median tokens and wall time (23,542.5
  against 26,494.5; 132.3s against 208.4s). The observed direction favors the
  stock frontend on the plain case in this sample.
- Collection column, stock against Pax: B passed 3/4 against D 1/4, passed
  51/52 checks against 42/52, and used lower median tokens and wall time
  (12,885.5 against 29,131.5; 96.5s against 209.6s). The observed direction
  favors the stock frontend on the collection case in this sample.

The sample is descriptive. It does not test statistical significance, does
not pool with the historical E-04 CUDA block or Mac Metal results, and selects
no general Medium default. It has no invalid slots. Eleven of 16 trials are
false completions. The check-failure pattern is the main limit: the current
contract checks pass in only 5 of 16 trials, and the collection cells are not
at the 13/13 level seen in the historical E-04 collection cells.

## Notes on the stack and limits

- The four workers used one canonical native library and ABI manifest after
  the setup phase. Early setup smoke attempts that failed before agent start
  remain in the raw evidence under `smoke-*-attempt1` roots. One worker Pax
  smoke also had a model parser failure and was rerun as a non-counted smoke.
- All four workers passed `satyrn-evals qualify` for the plain and collection
  cases before slot 1. Each worker also ran one stock and one Pax smoke on the
  LPE7 short-prompt case outside the counted run root.
- The runtime records prove the case, instruction, command, inputs, agent,
  model, host profile, native library, and installed source digests. They do
  not prove the true runtime sampling values. Keep the sampling and seed gaps
  open.
- `satyrn-agent#118` remains open. The block records zero `mktemp` events, five
  outside-workspace tool errors in stock plain slots 1 and 14, and one outside
  error in the worker 1 stock smoke.

## Closure

The E-04 n=16 CUDA repeat is complete. The fixed sample, all slot records,
qualification/smoke evidence, and the manifest are retained outside Git. The
block does not change the historical E-04 result, does not regrade old data,
and does not select a Medium bundle. Future work can use this repeat as a
separate descriptive baseline on the current local integration stack.
