# Phase 2 v2 n=2 exploratory results

- Date: 2026-12-27
- Preregistration:
  [Phase 2 v2 n=2 preregistration](2026-12-27-phase2-v2-n2-preregistration.md)
- Case hash:
  `b3d9f11260efe1b354a1a327a6a46ba4d38b3eacc02b96e77bdb93c12cd76372`
- Raw root: `localpowers-evidence/phase2-v2-n2-2026-12-27`
- Verdict: exploratory machinery check only; no winner declared.

## Fixed sample

The four trials ran in the preregistered order:

1. A0 v2: `pydantic-evals-20261227T214606Z-e0a435`
2. A1 v2: `pydantic-evals-20261227T214834Z-1f731c`
3. A1 v2: `pydantic-evals-20261227T215102Z-4c7358`
4. A0 v2: `pydantic-evals-20261227T215924Z-461797`

| Arm | Passed | Valid failed | Invalid | Valid checks | All-trial checks | Guard blocks | Guard replacements |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| A0 v2 | 0/2 | 1 | 1 | 11/13 (84.6%) | 18/26 (69.2%) | 0 | 0 |
| A1 v2 | 0/2 | 1 | 1 | 11/13 (84.6%) | 15/26 (57.7%) | 0 | 0 |

## Trial outcomes

| Arm | Run | Outcome | Mechanical | Checks | Wall | Turns | Tokens | Compactions |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| A0 v2 | `...T214606Z-e0a435` | failed | valid | 11/13 | 144.8s | 43 | 16,180 | 1 |
| A1 v2 | `...T214834Z-1f731c` | failed | valid | 11/13 | 143.0s | 44 | 15,341 | 1 |
| A1 v2 | `...T215102Z-4c7358` | agent_failed | invalid | 4/13 | 498.4s | 200 | 56,219 | 4 |
| A0 v2 | `...T215924Z-461797` | agent_failed | invalid | 7/13 | 573.6s | 200 | 57,337 | 4 |

Both invalid trials reached the 200-request limit. Both valid failures were
real code defects caught by the repaired runtime checks:

- A0 v2 used a Pydantic `BaseModel` instead of a dataclass and failed
  `test_complaint_constructs_positionally` and
  `test_complaint_gets_own_timezone_aware_timestamp`.
- A1 v2 rendered the board without passing `complaints` to the template and
  failed the two card checks.

The repair worked on the known-good and known-broken baselines
(`satyrn-evals qualify` passed). No guard block or timeout replacement event
fired in these trials. The new metrics expose `guard_blocks` and
`guard_replacements` as measured zero values.

## Scorecard

All four arms are separate rows in the generated scorecard: A0 v2 and A1 v2 on
case hash `b3d9f11260ef`, and Historical A0/A1 on case hash `1ff76d938010`.
