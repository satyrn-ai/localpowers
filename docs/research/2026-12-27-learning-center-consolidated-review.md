# Learning Center consolidated review and decisions

- Date: 2026-12-27
- Sources: Kimi K3.2 deep review and the second consolidated review
- Status: decisions accepted; roadmap and backlog updated

## Decisions

- Keep AgentClinic Phase 2 (`agentclinic-workshop-01-complaints-board`) as the
  Learning Center anchor.
- Present Phase 2 as the first Localpowers development challenge, between
  Mellum Easy and Mellum Medium. Do not call it a Mellum Easy result.
- Retain the A0/A1 n=6 results as historical descriptive evidence.
- Repair and requalify the Phase 2 grader before the fresh n=2 preview.
- Merge the two case-input feature branches into the integration branches.
- Include the A1 timeout cap fix and intervention telemetry before A1 v2.
- File the proposed upstream issues.
- Run a fresh, counterbalanced n=2 exploratory block with matched policies and
  no winner declaration.
- Keep LP.6 low-level engine experiments deferred.

## Challenge progression

| Challenge | Starting state | Task | Checks |
| --- | --- | --- | ---: |
| Mellum Easy | Starter application | Home page | 4 |
| Localpowers home page | Starter application | Home page | 14 |
| Localpowers Phase 2 | Working Phase 1 | Complaints board | 13 |
| Mellum Medium | Starter application | Phases 1 to 4 | 18 |
| Localpowers Medium | Starter application | Phases 1 to 4 | 18 |
| Localpowers Hard | Starter application | Extended application | 34 |

## Historical A0 and A1

A0 and A1 remain useful as a preregistered descriptive comparison with a
historical control. A0 results were known before A1 preregistration, A0 ran at
`584a722`, and A1 ran at `68adc68`. Do not use this comparison to select the
permanent starting line.

| Metric | A0 plain | A1 minimum |
| --- | ---: | ---: |
| Trials | 6 | 6 |
| Passed | 2 | 0 |
| Valid failed | 2 | 5 |
| Invalid | 2 | 1 |
| Fixed-sample pass rate | 33.3% | 0% |
| Valid-only pass rate | 50% | 0% |
| Valid checks passed | 45/52 (86.5%) | 46/65 (70.8%) |
| All-trial checks passed | 65/78 (83.3%) | 53/78 (67.9%) |
| Median wall time | 401.9s | 316.6s |
| Median turns | 79 | 65 |
| Median tokens | 41,649 | 38,631 |

No A1 session triggered a server guard refusal. One A1 trial reached the
1200-second timeout.

## Configuration identities

| Identity | Meaning |
| --- | --- |
| Historical A0 | Original plain agent with the previous discovery behavior (`584a722`) |
| Historical A1 | Original minimum-remediation experiment (`68adc68`) |
| A0 v2 | Plain agent under the explicit no-context/no-skills input policy |
| A1 v2 | Minimum remediations under the explicit input policy, timeout cap fix, and telemetry |
| Starting line v1 | First configuration selected for later experiments |

A qualified starting line can initially match the plain control. It needs
repeatable mechanical execution, a retained measurement record, and a stable
configuration identity.

## Phase 2 grader repair

Create a new qualified Phase 2 case revision and keep the original case and
results.

- Replace source-spelling checks with behavioral runtime checks where possible:
  timestamp construction and timezone awareness, positional construction,
  keyword seeds, `kw_only`, and dataclass equivalents.
- Keep verifier isolation.
- Add regression fixtures for known false positives and false negatives,
  including the A1 `d52c72` timezone-in-`__post_init__` implementation.
- Improve failure attribution so one seed defect does not read as four
  independent failures.
- Clarify the Phase 2 instruction: remove future-phase scope drift, remove the
  test-writer note, add the layout section and `AGENTS.md` pointer.
- Decide the public acceptance-suite change separately. Adding an authoritative
  public test suite changes the assistance available to the model; make it a
  declared case variant or experimental arm.
- Add `.pydantic-ai-harness/**` to the layout ignore list.
- Requalify the case and record the new case hash.

## Next experiment

Fresh exploratory n=2 block, two trials per arm, fixed counterbalanced order:

1. A0 v2
2. A1 v2
3. A1 v2
4. A0 v2

Hold the agent commit, Satyrn Evals commit, case hash, model profile, weights,
native library, hardware, sandbox, tool profile, context and skill discovery
policy, and budgets constant. Record the arm separately from the agent and
model. Declare no winner. Repair the grader and qualify the revised case
before this run.

## Upstream backlog

### Satyrn Evals

| Priority | Work | Tracking |
| --- | --- | --- |
| P0 | Repair Phase 2 grader correctness and task contract | File new issue |
| P0 | Record explicit arm and effective configuration identity | Extend `#98` |
| P0 | Preserve timeout causes and cleanup diagnostics | File new issue |
| P1 | Report fixed-sample and valid-only outcomes | Follow-up to `#72` |
| P1 | Compare arms across run roots | Reporting follow-up |
| P1 | Record effective arguments and input content identity | Partially implemented; extend `#98` |
| P1 | Record guard and timeout intervention metrics | File new issue |
| P1 | Resumable registered experiments | `#99` |
| P1 | Explicit rules and context inputs | File new issue |
| P2 | Case variants | `#84` |
| P2 | Repeatable macOS host setup | `#97` |

### Satyrn Agent

| Priority | Work | Tracking |
| --- | --- | --- |
| P0 | Review and integrate explicit agent input policy | File new issue |
| P1 | Prove guard refusal and timeout replacement during actual execution | File new issue |
| P1 | Emit capability registration and intervention events | File new issue |
| P1 | Distinguish parser failures and request exhaustion from infrastructure faults | Shared with Satyrn Evals |
| P1 | Support explicit rule-file loading | File new issue |
| P2 | Investigate child-shell `TMPDIR` propagation | File new issue |
| P2 | Investigate workspace absolute-path handling | File new issue |
| P2 | Support repeatable headless Pax plugin configurations | File new issue |

### ds4-py

| Priority | Work | Tracking |
| --- | --- | --- |
| P1 | Supported capability composition hook | Deferred record |
| P1 | Explicit default capability and discovery policy | Deferred record |
| P2 | Multi-session trace selection | Deferred record |
| P2 | Repeated-prompt session restoration | Deferred record |

### Localpowers

| Priority | Work | Tracking |
| --- | --- | --- |
| P0 | Scorecard schema and arm/case-hash grouping | LP.8b |
| P0 | Define experimental configuration identities | This record |
| P0 | Fresh exploratory preregistration | LP.3b |
| P1 | Publish the Phase 2 case review and measured lessons | LP.8b |
| P1 | Package reusable remedies | LP.5b |
| P1 | Define the qualified starting line | LP.3b |
| P2 | Publish challenge progression and comparative scoreboard | LP.8c |

## Execution order

1. Update the roadmap and backlog.
2. Repair and qualify the Phase 2 case.
3. Merge the case-input branches and add the timeout fix and telemetry.
4. Fix scorecard grouping and effective configuration identity.
5. Preregister and run the fresh n=2 preview.
6. Publish the first complete Learning Center lesson.
7. Run a fresh higher-n comparison and begin acceptance-verification work.
