# M-04 MR-1 acceptance cleared-note screen 3 results

- Date: 2026-12-31
- Status: complete. Both slots are mechanically valid and remain in the
  two-slot denominator. This is a descriptive n=1 per arm screen; no winner
  claim.
- Purpose: screen C1 and G1 on the stack with ds4-py `1d17b2b`, Satyrn Agent
  `25b9154`, and Satyrn Evals `a9b6920`.
- Related records:
  [screen 3 preregistration](2026-12-31-m04-mr1-acceptance-cleared-note-screen3-preregistration.md),
  [screen 2 results](2026-12-31-m04-mr1-acceptance-cleared-note-screen2-results.md), and
  [overnight work plan](2026-12-31-overnight-work-plan.md).

## Results

| Slot | Arm | Status | Mechanical | Exit | Turns | Tool calls | Tokens | Compactions | Checks |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| C1 | Plain Pax control | `agent_failed` | valid | 1 | 23 | 22 | 8,809 | 0 | 0/18 |
| G1 | MR-1 gate | `agent_failed` | valid | 1 | 200 | 199 | 91,306 | 6 | 1/18 |

C1 ended with the valid model outcome `parser_error` after 83 seconds and no
compactions. G1 hit `request_limit` after 200 turns, 956 seconds, and 6
compactions. Its public acceptance check ran with the seeded project
interpreter, executed `acceptance/feature1_acceptance.py`, and rejected the
answer because the HTML navigation links had escaped quotes. It recorded one
failed acceptance check, one goal rejection, zero goal accepts, and zero
exhaustions.

Fixed-sample passes: `0/2`. Valid slots: `2/2`. False completions: `0`.
Gate false accepts: `0`. All-record and valid-only checks: `1/36`. Estimated
compute cost: about `$0.69`. Both pods were deleted after evidence retrieval;
zero live pods remain for this block.

Raw evidence root: `m04-mr1-acceptance-cleared-note-screen3-2026-12-31`, manifest
SHA-256 `e8ffacb4b98e3387cac128e6724e561d09a1c6de8109d6dd7f74d4f4c08c370a`.

## Interpretation

The repaired stack produced two mechanically valid slots with no binder fault
and a real public acceptance check execution. Both arms failed, so this screen
does not show a pass-rate difference. Proceed to the separately preregistered
larger-n confirmation; keep the screen separate.
