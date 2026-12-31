# M-04 MR-1 acceptance cleared-note screen 2 results

- Date: 2026-12-31
- Status: complete. Both slots invalid and remain in the two-slot denominator.
  No gate effect is claimed.
- Purpose: screen C1 and G1 after the cleared-tool-results note recovery repair
  at ds4-py `a3bc941` on preflighted cgroup-v2 workers.
- Related records:
  [screen 2 preregistration](2026-12-31-m04-mr1-acceptance-cleared-note-screen2-preregistration.md),
  [fixed-stack results](2026-12-31-m04-mr1-acceptance-fixed-screen-results.md), and
  [overnight work plan](2026-12-31-overnight-work-plan.md).

## Results

| Slot | Arm | Status | Mechanical | Exit | Turns | Tool calls | Tokens | Compactions | Checks |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| C1 | Plain Pax control | `agent_failed` | invalid | 1 | 283 | 280 | 265,384 | 16 | 1/18 |
| G1 | MR-1 gate | `agent_failed` | invalid | 1 | 200 | 198 | 105,087 | 7 | 0/18 |

C1 failed at compaction after 283 turns and about 1,294 seconds: missing bound
key `b38e9eb4a00945b0819851b451ea8738`. Pydantic bound a processed merged
request (a `ClearToolResults` truncation plus the adjacent saved request) while
the later canonical history kept the source requests separate. ds4-py
`1d17b2b` rejoins that exact separated run by part projection and applies
cleared-note recovery during normal request keying. Regression tests cover both
paths; full ds4-py suite 3,366 passed, 23 skipped.

G1 failed with `Exceeded maximum output retries (1)` after 200 turns, two failed
acceptance checks, two goal rejections, and no checks passed. Both acceptance
checks ran the agent interpreter and failed with `No module named pytest`; the
gate must use the seeded project interpreter named by `UV_PROJECT_ENVIRONMENT`.
Pax also runs with one output retry, while the exhaustion check required two, so
the run became an invalid `agent_failed` instead of a valid `goal_exhausted`.
Satyrn Agent `25b9154` fixes both with regression tests; Agent suite 915
passed, 35 skipped.

Fixed-sample passes: `0/2`. Valid slots: `0/2`. False completions: `0`.
Gate false accepts: `0`. All-record checks: `1/36`. Estimated compute cost:
about `$0.85`. Both pods were deleted after evidence retrieval; zero live pods
remain for this block.

Raw evidence root: `m04-mr1-acceptance-cleared-note-screen2-2026-12-31`, manifest
SHA-256 `fa2f028c28504171ec50538606cd82b9d6e2365090cddc1af424b31823a93971`.
