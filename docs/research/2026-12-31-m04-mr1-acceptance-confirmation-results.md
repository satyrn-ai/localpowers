# M-04 MR-1 acceptance larger-n confirmation results

- Date: 2026-12-31
- Status: complete. Four slots per arm are in the fixed eight-slot denominator;
  three per arm are mechanically valid and one per arm is invalid. No pass-rate
  or winner claim is made.
- Purpose: measure MR-1 ordered public acceptance on four fresh slots per arm
  after the valid screen 3 on ds4-py `1d17b2b`, Satyrn Agent `25b9154`, and
  Satyrn Evals `a9b6920`.
- Related records:
  [preregistration](2026-12-31-m04-mr1-acceptance-confirmation-preregistration.md),
  [screen 3 results](2026-12-31-m04-mr1-acceptance-cleared-note-screen3-results.md),
  and [overnight work plan](2026-12-31-overnight-work-plan.md).

## Results

| Slot | Arm | Status | Mechanical | Exit | Outcome reason | Turns | Tokens | Compactions | Checks | Acceptance events |
| --- | --- | --- | --- | ---: | --- | ---: | ---: | ---: | --- | --- |
| C2 | Control | `stopped` | invalid | 124 | `timeout` | 418 | 285,916 | 20 | 3/18 | none |
| C3 | Control | `agent_failed` | valid | 1 | `request_limit` | 235 | 173,830 | 13 | 10/18 | none |
| C4 | Control | `failed` | valid | 0 | none | 242 | 146,870 | 10 | 5/18 | none |
| C5 | Control | `failed` | valid | 0 | none | 236 | 151,881 | 11 | 5/18 | none |
| G2 | Gate | `agent_failed` | valid | 1 | `request_limit` | 200 | 58,765 | 4 | 0/18 | 0 checks |
| G3 | Gate | `grader_failed` | invalid | 1 | `request_limit` | 519 | 285,500 | 21 | 0/18 | 6 checks, 2 failures, 4 accepts, 2 rejections |
| G4 | Gate | `agent_failed` | valid | 1 | `request_limit` | 340 | 245,341 | 17 | 10/18 | 6 checks, 2 failures, 4 accepts, 2 rejections |
| G5 | Gate | `agent_failed` | valid | 1 | `request_limit` | 200 | 123,235 | 9 | 0/18 | 1 check, 1 failure, 1 rejection |

| Summary | Control | Gate |
| --- | ---: | ---: |
| Valid slots | 3/4 | 3/4 |
| Fixed-sample passes | 0/4 | 0/4 |
| Valid-only passes | 0/3 | 0/3 |
| All-record checks | 23/72 | 10/72 |
| Valid-only checks | 20/54 | 10/54 |
| False completions | 2/3 valid | 0/3 valid |
| Gate false accepts | not applicable | 0 |
| Goal accepts / rejections / exhaustions | 0 / 0 / 0 | 8 / 5 / 0 |

## Faults and findings

- C2 timed out at 1,800 seconds and is mechanically invalid. The worker SSH
  wrapper hung after the result was written and returned `rc=255` after the
  local client closed; the timeout result is complete and stays invalid.
- G3 is mechanically invalid with `grader_failed`: the agent created a full
  `venv` directory containing a `venv/bin/python` symlink. The verifier
  snapshot transfer rejected symlinks, so hidden grading did not run. Evals
  `ed16726` later omits workspace symlinks without following them; this
  confirmation archive keeps the earlier transfer behavior and G3 stays
  invalid. G3 public events show four goal accepts and two rejections, but no
  hidden checks; do not count it as a pass.
- Valid controls passed more checks than valid gate slots (`20/54` vs `10/54`).
  The gate ran 13 public acceptance checks in its slots and rejected five
  answers; both arms had zero passes. The gate valid slots had no false
  completions, but all recorded `agent_failed` exits, so do not attribute that
  to the gate alone.
- Both G4 and C3 reached 10/18 hidden checks; no slot passed all 18 checks.

Estimated compute cost: about `$3.10` for the confirmation pods. All four pods
were deleted after evidence retrieval; the pre-existing EXITED pod
`shltjc2qoriuhr` was not touched. An earlier MR-2 pre-registration remains
unstarted and superseded by the toggle-matched screen 3.

Raw evidence root: `m04-mr1-acceptance-confirmation-2026-12-31`, manifest
SHA-256 `dac99873cb63420c4f2be7d49ed74cec27ad237fe6479597133f2d876174d3a6`.
