# MR-2 loop detector screen 4 results

- Date: 2026-12-31
- Status: complete. Both slots are mechanically invalid with compaction binder
  faults and stay in the two-slot denominator. No detector effect is claimed.
- Purpose: retry the matched control/treatment screen after the stale-key
  bound-merge repair at ds4-py `f1e3bc9`.
- Related records:
  [screen 4 preregistration](2026-12-31-mr2-loop-detector-screen4-preregistration.md),
  [screen 3 results](2026-12-31-mr2-loop-detector-screen3-results.md), and
  [overnight work plan](2026-12-31-overnight-work-plan.md).

## Results

| Slot | Arm | Status | Mechanical | Exit | Turns | Tokens | Compactions | Checks |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | --- |
| C1 | Control | `agent_failed` | invalid | 1 | 52 | 29,083 | 1 | 1/18 |
| T1 | Treatment | `agent_failed` | invalid | 1 | 71 | 40,894 | 2 | 3/18 |

Both slots failed with `compaction history does not cover the bound transcript`
after ds4 compaction, at a missing bound key. T1 reached 71 turns before the
fault; C1 reached 52 turns. The stale-key opening repair did not cover these
cases. No trace nudge event was observed before the faults. The open binder
failure is a reliability blocker for long runs with the Pydantic compaction and
Pax Coder path; do not add another loop-detector block until it is root-caused
locally.

Fixed-sample passes: `0/2`. Valid slots: `0/2`. Estimated compute cost: about
`$0.60`. Both pods were deleted after evidence retrieval.

Raw evidence root: `mr2-loop-detector-screen4-2026-12-31`, manifest SHA-256
`9dc12dc36dbac769f5b4df0467401c37899a66661cda32865b476f833e0a171a`.
