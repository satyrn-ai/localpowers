# Phase 2 minimum remediations comparison results

- Date: 2026-12-27
- Preregistration:
  [Phase 2 minimum remediations comparison](2026-12-27-phase2-minimum-remediations-preregistration.md)
- Case: `agentclinic-workshop-01-complaints-board`
- Case hash: `1ff76d938010242a52318f477384c1f66b332001b37fe1dcddcdd49290f438ed`
- Decision: no improvement; A0 had more passed trials.

## Record counts

| Arm | Passed | Valid failed | Invalid | Valid checks | Wall median | Turns median | Tokens median | Compaction median |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| A0 plain | 2 | 2 | 2 | 45/52 (86.5%) | 401.9s | 79 | 41,649 | 2.5 |
| A1 minimum | 0 | 5 | 1 | 46/65 (70.8%) | 316.6s | 65 | 38,631 | 2.5 |

All records, including invalid trials, stay in the fixed sample. The A1
invalid trial is `sandbox_failed` after the 1200-second agent timeout. Its run
made 198 turns and 11 compactions.

## A0 plain records

| Run | Status | Mechanical | Checks | Wall | Turns | Tokens | Compactions |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| `pydantic-evals-20261227T184222Z-be2f7f` | passed | valid | 13/13 | 310.7s | 64 | 33,259 | 2 |
| `pydantic-evals-20261227T184734Z-ee1ca1` | failed | valid | 7/13 | 343.7s | 70 | 39,485 | 2 |
| `pydantic-evals-20261227T185319Z-03695f` | agent_failed | invalid | 11/13 | 716.0s | 116 | 66,054 | 5 |
| `pydantic-evals-20261227T190517Z-ce6347` | agent_failed | invalid | 9/13 | 538.9s | 200 | 45,365 | 3 |
| `pydantic-evals-20261227T191417Z-eccdda` | passed | valid | 13/13 | 119.3s | 33 | 13,685 | 0 |
| `pydantic-evals-20261227T191618Z-488bde` | failed | valid | 12/13 | 460.1s | 88 | 43,813 | 3 |

## A1 minimum remediation records

| Run | Status | Mechanical | Checks | Wall | Turns | Tokens | Compactions |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| `pydantic-evals-20261227T202308Z-6ffcea` | failed | valid | 8/13 | 453.3s | 98 | 55,012 | 4 |
| `pydantic-evals-20261227T203049Z-5085ba` | failed | valid | 8/13 | 77.0s | 21 | 10,583 | 0 |
| `pydantic-evals-20261227T203210Z-71b2d5` | failed | valid | 9/13 | 148.3s | 42 | 16,619 | 1 |
| `pydantic-evals-20261227T203442Z-6e904c` | sandbox_failed | invalid | 7/13 | 1,213.3s | 198 | 121,957 | 11 |
| `pydantic-evals-20261227T205459Z-6f3ba3` | failed | valid | 9/13 | 179.9s | 40 | 22,250 | 1 |
| `pydantic-evals-20261227T205803Z-d52c72` | failed | valid | 12/13 | 471.5s | 88 | 58,944 | 4 |

## Findings

- A1 did not improve the Phase 2 pass count: 0 passes against 2 for A0.
- The common Phase 2 failure in A1 is completeness. Five of six trials miss the
  board card checks, the seeded complaints checks, and the card date checks.
  One trial misses only the timezone-aware timestamp check.
- No A1 session contains a guard refusal for a server start or loopback HTTP
  probe. The Phase 2 failures are missing implementation and early stopping,
  not the live-server spiral that the minimum guard blocks.
- A1 used fewer median turns and tokens, but its invalid timeout trial reached
  198 turns, 11 compactions, and 121,957 tokens. The fixed-sample decision is
  based on passes and invalid counts, not on median budget.
- The A1 prompt and guard capabilities were present in the runtime. The
  wrapper invocation and minimum prompt text are in the retained records.
- Raw evidence stays in the local evidence store:
  - A0: `localpowers-evidence/satyrn-agent-workshop-n6-2026-12-27`
  - A1: `localpowers-evidence/satyrn-agent-workshop-phase2-a1-2026-12-27`

## Limits and disclosures

- A0 is a convenience baseline from the earlier workshop campaign. Its results
  were known before A1 preregistration. A0 ran Satyrn Agent `584a722`; A1 ran
  `68adc68`. The harness Python source was unchanged between `f6d7121` and
  `55de8a5`. The native library SHA-256 is
  `f53809093d12dac9b114c5f64d2a15f0d38ec620f51f177f06d44e12ae4a2b27`.
- Do not publish this case as a Mellum Worker easy result. It is an
  AgentClinic Phase 2 case with a longer prompt, a prebuilt Phase 1, and 13
  hidden checks. Mellum easy is Phase 1 from an empty base with 4 checks.
- The A1 timeout trial `6e904c` is labeled `sandbox_failed` with
  `agent_exit_code: 125` after the 1200-second deadline. A cleanup error during
  the kill changed the timeout status. The sandbox and grader still completed
  and graded the workspace. The A0 invalid trials ended on a model parser
  error and on the 200-request limit, not on a sandbox fault.
- The reported valid-only check rates are 45/52 (86.5%) for A0 and 46/65
  (70.8%) for A1. With all trials, the rates are 65/78 (83.3%) for A0 and
  53/78 (67.9%) for A1.
- Raw roots currently have no generated aggregate report or JSON Lines hash
  manifest. Record those hashes before closing the evidence record.

## Related issues and open items

- Filed: Satyrn Evals `#97` (repeatable host profile), `#98` (scorecard
  export), `#99` (tracked resumable runner), and Satyrn Agent `#113`
  (minimum guardrails).
- The Satyrn Evals scorecard entry exporter does not yet label the arm
  configuration in each entry. Both arms share the same case, agent, and model
  strings, so a flat scorecard merge would blur A0 and A1.
- Satyrn Evals has no agent-argument option. The A1 arm used a recorded wrapper
  executable in the host profile to add `--remediations minimum`.
- Satyrn Agent installs the new capabilities through a small runtime
  composition hook because the ds4-py extension protocol has no capability
  hook.
- The deep review records additional follow-ups in
  [2026-12-27-phase2-case-review.md](2026-12-27-phase2-case-review.md).
