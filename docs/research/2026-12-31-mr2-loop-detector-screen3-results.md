# MR-2 loop detector screen 3 results

- Date: 2026-12-31
- Status: complete. One invalid control and one valid treatment slot stay in the
  two-slot denominator. No detector effect is claimed.
- Purpose: screen minimal Pax control (with `DS4_PAX_DETECT_LOOPS=0`) against the
  same archive with the built-in `detect_loops` nudge enabled, on the Feature
  edition.
- Related records:
  [screen 3 preregistration](2026-12-31-mr2-loop-detector-screen3-preregistration.md),
  [model-free replay](2026-12-31-mr2-loop-replay.md), and
  [overnight work plan](2026-12-31-overnight-work-plan.md).

## Results

| Slot | Arm | Status | Mechanical | Exit | Outcome reason | Turns | Tokens | Compactions | Checks |
| --- | --- | --- | --- | ---: | --- | ---: | ---: | ---: | --- |
| C1 | Control | `agent_failed` | invalid | 1 | none | 172 | 88,133 | 5 | 2/18 |
| T1 | Treatment | `agent_failed` | valid | 1 | `parser_error` | 46 | 17,686 | 1 | 2/18 |

C1 failed at compaction after 172 turns and about 612 seconds with a missing
bound key `152facfb8acd495489f94a77a993eb07`; the stale-key bound-merge recovery
at ds4-py `f1e3bc9` was added after this block. T1 completed valid with a
`parser_error` model outcome. Neither slot produced a trace nudge event; no
repeated-call intervention is claimed. No detection event was recorded in the
available session evidence, which is a missing-opportunity/observability gap.

Fixed-sample passes: `0/2`. Valid slots: `1/2`. Estimated compute cost: about
`$0.55`. Both pods were deleted after evidence retrieval.

Raw evidence root: `mr2-loop-detector-screen3-2026-12-31`, manifest SHA-256 `c7f4159ed67fbd70b6171191406760c105049d85955afefd7a4635ab7b283ef8`.

## Interpretation

The treatment slot did not show a detectable intervention opportunity, and the
control slot exposed one more compaction binder case. Keep this block separate;
the stale-key repair is used in screen 4.
