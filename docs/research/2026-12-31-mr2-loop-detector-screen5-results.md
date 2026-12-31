# MR-2 loop detector screen 5 results

- Date: 2026-12-31
- Status: complete. One valid control slot and one invalid treatment slot stay
  in the two-slot denominator. No effect claim is made.
- Purpose: retry the matched control/treatment screen after the loop-nudge
  projection repair at ds4-py `4fd49a8` and the Evals toggle forwarding at
  `5cf99ae`.
- Related records:
  [screen 5 preregistration](2026-12-31-mr2-loop-detector-screen5-preregistration.md),
  [screen 4 results](2026-12-31-mr2-loop-detector-screen4-results.md), and
  [overnight work plan](2026-12-31-overnight-work-plan.md).

## Results

| Slot | Arm | Status | Mechanical | Exit | Outcome reason | Nudges | Turns | Tokens | Compactions | Checks |
| --- | --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | --- |
| C1 | Control (`DS4_PAX_DETECT_LOOPS=0`) | `agent_failed` | valid | 1 | `request_limit` | 0 | 370 | 285,208 | 22 | 6/18 |
| T1 | Treatment (default enabled) | `agent_failed` | invalid | 1 | none | 15 | 319 | 164,034 | 11 | 5/18 |

The control now truly omits `detect_loops`: its event log has zero capability
or nudge events, and it completed valid with 22 compactions and no binder fault.
The treatment loaded `detect_loops` and emitted 15 nudges. It then failed
compaction after a compaction at 11:50:35: nine bound keys were missing while
nine more nudges were added after that compaction. The earlier nudge projection
repair removed the screen 4 failure and let the treatment run for 319 turns,
but this post-compaction multi-nudge binder case remains open.

Fixed-sample passes: `0/2`. Valid slots: `1/2`. Estimated compute cost: about
`$1.22`. Both pods were deleted after evidence retrieval.

Raw evidence root: `mr2-loop-detector-screen5-2026-12-31`, manifest SHA-256
`eeb2006b761508e69d587e5bb95d7519ef5704943c41f0d314b138b9720f89eb`.
