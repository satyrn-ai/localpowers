# M-04 MR-1 acceptance fixed-stack screen results

- Date: 2026-12-31
- Status: complete. One valid failed gate slot and one invalid control slot remain
  in the two-slot denominator. No gate effect is claimed.
- Purpose: screen C1 and G1 after the transient framework-note projection repair
  at ds4-py `c22e0a4`.
- Related records:
  [preregistration](2026-12-31-m04-mr1-acceptance-fixed-preregistration.md),
  [rerun results](2026-12-31-m04-mr1-acceptance-rerun-results.md), and
  [overnight work plan](2026-12-31-overnight-work-plan.md).

## Results

| Slot | Arm | Status | Mechanical | Exit | Turns | Tool calls | Tokens | Compactions | Checks |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| C1 | Plain Pax control | `agent_failed` | invalid | 1 | 251 | 248 | 285,222 | 7 | 0/18 |
| G1 | MR-1 gate | `agent_failed` | valid | 1 | 200 | 199 | 65,697 | 4 | 4/18 |

C1 failed at compaction after 251 turns and about 1,094 seconds with no failed
tool calls: `compaction history does not cover the bound transcript: missing
['8eb7fc83b09246daa4ee28024f9c3d97']`. Pydantic AI Harness
`ClearToolResults` rewrote its truncation `CompactionPart` when the cleared
tool-result count changed from 44 to 45. That in-place rewrite dropped the
message key. ds4-py `a3bc941` normalizes the cleared-results note for unkeyed
recovery and keeps the bound key; regression test covers `plan_tail` after the
count changes.

G1 is mechanically valid. It failed with `request_limit` after 200 turns, one
failed acceptance check, one goal rejection, zero goal accepts, zero
exhaustions, and 4/18 checks (Feature 1 checks only). It did not hit a binder
fault.

Fixed-sample passes: `0/2`. Valid slots: `1/2`. False completions: `0`.
Gate false accepts: `0`. All-record checks: `4/36`. Valid-only checks: `4/18`.
Estimated compute cost: about `$0.73`. Both pods were deleted after evidence
retrieval; zero live pods remain for this block.

Raw evidence root: `m04-mr1-acceptance-fixed-2026-12-31`, manifest SHA-256
`aa7afd6d153e7ef1656332553eff8082f6d57e8e18bca5c53d19d50362981764`.

## Interpretation

The gate produced a valid failed completion with one rejection and no fault,
so the `c22e0a4` repair held for that slot. The control exposed one more
harness-compaction interaction with `ClearToolResults`; it is repaired at
ds4-py `a3bc941` with a regression test and a fresh 3,365-test pass. Keep this
block separate; start a new frozen screen on `a3bc941`.
