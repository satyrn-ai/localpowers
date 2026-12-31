# M-04 MR-1 acceptance rerun results

- Date: 2026-12-31
- Status: rerun complete. One valid failed control (false completion) and one
  invalid gate slot remain in the two-slot denominator. No gate effect is
  claimed.
- Purpose: rerun C1 and G1 after the Goal retry-feedback projection repair at
  ds4-py `bae2371`.
- Related records:
  [preregistration](2026-12-31-m04-mr1-acceptance-rerun-preregistration.md),
  [first screen results](2026-12-31-m04-mr1-acceptance-screen-results.md),
  [first screen results](2026-12-31-m04-mr1-acceptance-screen-results.md), and
  [overnight work plan](2026-12-31-overnight-work-plan.md).

## Results

| Slot | Arm | Status | Mechanical | Exit | Turns | Tool calls | Tokens | Compactions | Checks |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| C1 | Plain Pax control | `failed` | valid | 0 | 220 | 216 | 145,542 | 10 | 6/18 |
| G1 | MR-1 gate | `agent_failed` | invalid | 1 | 30 | 29 | 15,524 | 0 | 0/18 |

C1 is a valid failed completion with 6/18 checks passed; it is a false
completion because exit code was 0 with failed checks. G1 passed one failed
acceptance check and one goal rejection, then hit the compaction history bind
fault again after 30 turns. The missing key was caused by Pydantic's transient
`_FrameworkNote` announcement before the first framed retry feedback, which was
not ignored in canonical projection. ds4-py `c22e0a4` repairs it and adds the
regression test.

Fixed-sample passes: `0/2`. Valid slots: `1/2`. False completions: `1/1 valid`.
Gate false accepts: `0`. All-record checks: `6/36`. Valid-only checks: `6/18`.
Estimated compute cost: about `$0.73`. Both pods were deleted after evidence
retrieval; zero live pods remain for this block.

Raw evidence root: `m04-mr1-acceptance-rerun-2026-12-31`, manifest SHA-256
`53eb73640346faf5fb37226c9071009308f57403cd5621eb9b734ee4ec14d64e`.

## Interpretation

The rerun does not measure a gate effect because G1 is invalid. It confirms the
first repair was incomplete and identifies the final transient framing-note
projection bug, now repaired at ds4-py `c22e0a4`. Keep this block separate; the
fixed-stack screen is recorded separately.
