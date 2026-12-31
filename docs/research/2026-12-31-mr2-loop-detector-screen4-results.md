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

## Later correction: root cause of screen 4

The screen 4 failure was not only a stale-key opening case. It had two causes:

1. The Evals sandbox did not forward `DS4_PAX_DETECT_LOOPS`. Both screen 4 arms
   loaded `detect_loops` and emitted nudges, so the control did not truly omit
   the detector. Evals `5cf99ae` forwards the variable and adds a regression
   test.
2. A detector nudge (`LoopNudgePart`) renders as an instruction-voice capability
   part. Inline system-prompt merging joined that part to the preceding
   tool-return request, but ds4-py projected instruction-voice capability parts
   as `capability-instruction`, not as `system-prompt`. The binder could not
   rejoin the merged and split requests and lost bound keys. ds4-py `4fd49a8`
   projects instruction-voice capability parts as system prompts and adds a
   regression test.

The screen 4 block and its invalid status stay unchanged. Screen 5 retested the
repair with a corrected control; it fixed the screen 4 failure but exposed a
later post-compaction multi-nudge case (see
[screen 5 results](2026-12-31-mr2-loop-detector-screen5-results.md)).
