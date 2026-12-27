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
| P0 | Repair Phase 2 grader correctness and task contract | `#100`; repaired at `b538f21` |
| P0 | Record explicit arm and effective configuration identity | `#98` (scope comment added) |
| P0 | Preserve timeout causes and cleanup diagnostics | `#101` |
| P1 | Report fixed-sample and valid-only outcomes | `#102` |
| P1 | Compare arms across run roots | `#102` |
| P1 | Record effective arguments and input content identity | Partially implemented; `#98` |
| P1 | Record guard and timeout intervention metrics | `#103`; mapped at `f566d26` |
| P1 | Resumable registered experiments | `#99` |
| P1 | Explicit rules and context inputs | `#104`, satyrn-agent `#117` |
| P2 | Case variants | `#84` |
| P2 | Repeatable macOS host setup | `#97` |

### Satyrn Agent

| Priority | Work | Tracking |
| --- | --- | --- |
| P0 | Review and integrate explicit agent input policy | `#114`; merged at `7fcf5fe` |
| P1 | Prove guard refusal and timeout replacement during actual execution | `#115` |
| P1 | Emit capability registration and intervention events | `#116`; guard events at `235efea` |
| P1 | Distinguish parser failures and request exhaustion from infrastructure faults | `#101` |
| P1 | Support explicit rule-file loading | `#117` |
| P2 | Investigate child-shell `TMPDIR` propagation | `#118` |
| P2 | Investigate workspace absolute-path handling | `#118` |
| P2 | Support repeatable headless Pax plugin configurations | `#119` |

### ds4-py

| Priority | Work | Tracking |
| --- | --- | --- |
| P1 | Supported capability composition hook | ds4-py `#95` |
| P1 | Explicit default capability and discovery policy | ds4-py `#95` |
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

## Progress after decisions

- Feature branches `feat/agent-input-policy` and `feat/case-agent-inputs`
  merged into the integration branches; integration heads are Satyrn Agent
  `235efea` and Satyrn Evals `b538f21`.
- Timeout cap fix and guardrail events are at Satyrn Agent `235efea`. An
  omitted timeout keeps the baseline 30-second default; only an explicit
  timeout above 60 seconds is clamped. The capability emits
  `guardrail_block` and `guardrail_replace` events with the guardrail id, tool
  name, and changed fields. Satyrn Evals maps them into `guard_blocks` and
  `guard_replacements` metrics at `f566d26`.
- Phase 2 grader repaired and qualified at Satyrn Evals `b538f21`; new case
  hash is `b3d9f11260efe1b354a1a327a6a46ba4d38b3eacc02b96e77bdb93c12cd76372`.
  `satyrn-evals qualify` passes for the new case. The repair uses runtime
  model checks, matches card dates to complaint timestamps, accepts ISO dates
  and keyword seeds, rejects redirect-following, trims future phases, adds the
  layout and `AGENTS.md` pointer, and ignores `.pydantic-ai-harness/**`.
- Verification after the changes: Satyrn Agent 705 tests with 100% coverage;
  Satyrn Evals 681 passed, 21 skipped, 34 subtests; static gates and strict
  site builds passed.
- Issues filed: Satyrn Evals `#100` to `#104`, Satyrn Agent `#114` to `#119`,
  ds4-py `#95`; scope comment added to `#98`.
- Scorecard schema v2 now records arm, case hash, agent version, and host
  profile, and groups separate rows with valid-only and all-trial rates.
- Phase 2 grader regression fixtures are at Satyrn Evals `d92eb36`.
  `tests/cases/test_agentclinic_phase2_grader.py` covers the real known-good and
  known-broken baselines, the A1 `d52c72` `__post_init__` timezone variant,
  keyword seeds and list appends, module-qualified dataclasses, a plain class,
  ISO card dates, `kw_only` rejection, a naive `__post_init__` timestamp, a
  source-only timezone name, the A0 v2 `BaseModel` variant, a board that omits
  the complaint list, and a two-seed list. The case hash and raw evidence stay
  unchanged.
- The fresh n=2 v2 block ran in the preregistered counterbalanced order. Both
  arms had 0/2 passed, 1 valid failed, and 1 invalid at the 200-request limit.
  No guard intervention fired. Results are in
  [Phase 2 v2 n=2 exploratory results](2026-12-27-phase2-v2-n2-results.md).
- LP.5b is implemented in Satyrn Evals `3021b39`, Satyrn Agent `69678b8`, and
  ds4-py `45170e2`; see
  [Effective configuration and intervention evidence](2026-12-27-effective-configuration-evidence.md).
  The Localpowers scorecard schema is version 3 and the retained entries keep
  their arm labels with null values for fields that their raw records predate.
  No new trial ran and no comparative claim is made.

## Execution order

1. Update the roadmap and backlog.
2. Repair and qualify the Phase 2 case.
3. Merge the case-input branches and add the timeout fix and telemetry.
4. Fix scorecard grouping and effective configuration identity.
5. Preregister and run the fresh n=2 preview.
6. Publish the first complete Learning Center lesson.
7. Run a fresh higher-n comparison and begin acceptance-verification work.
