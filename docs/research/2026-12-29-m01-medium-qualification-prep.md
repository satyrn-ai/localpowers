# M-01 Medium qualification preparation

- Status: preparation plus qualified grader revision. No Medium slot ran. A local Evals branch holds the grader corrections and regression fixtures.
- Cycle: M-01 Qualify Medium.
- Related records: `ROADMAP.md`, [roadmap revision](2026-12-28-roadmap-easy-medium-hard-revision.md), and [E-04 CUDA proc verification](2026-12-29-e04-cuda-proc-verification.md).

## Starting line

The imported case is `agentclinic-medium` in the Satyrn Evals integration
worktree. It has four ordered prompts: Home Page, Complaints Board, Add
Complaint, and Resolve and Reopen. It has 18 hidden checks and a known-good and
known-broken baseline.

The standard Medium command uses one trial with all four prompts in one
session. Satyrn Evals gives the trial 1,200 seconds and passes a 200 request
limit to Satyrn Agent. The planned frontends are stock Satyrn Agent and Satyrn
Agent through Pax, with the same CUDA host profile, model, and tool allowlist
that E-04 uses.

A local `satyrn-evals qualify --case agentclinic-medium` returned
`{"case": "agentclinic-medium", "passed": true}`. That proof covers only the
two baseline directories. It does not prove equivalent implementations.

## Findings to repair before M-02

1. Phase 2 hides incidental syntax requirements inside AST checks. The
   timestamp check accepts several timezone tokens, but the seed check requires
   the first two constructor arguments to be constants. A valid implementation
   that computes the same seed values or uses another valid form can fail for
   syntax reasons.
2. Phase 4 rejects a named ID factory. `_factory_allocates_id` returns true
   only when the factory text contains `next(` or `count(`. The prompt permits
   any automatic default that gives stable unique IDs without reuse, including
   `field(default_factory=allocate_id)`.
3. The current baseline pairs do not cover the equivalent implementations
   from the qualification findings, a later change that removes an earlier
   route, or a regression in a previously passing feature. Qualification must
   add those fixtures or record the missing proof.
4. The Medium sequence proof must check one runtime across all four prompts,
   request counts per prompt and in total, session identity, workspace
   continuity, and the effective 1,200-second limit on both frontends.

## M-01 work package

1. Add a Medium qualification fixture set with a correct implementation,
   broken implementations for the checks, equivalent implementations, and a
   later edit that removes an earlier route. Qualify hidden execution isolation
   and keep earlier versions for comparison.
2. Correct the Phase 2 and Phase 4 grader checks so they test the prompt
   contract rather than incidental syntax. Keep the original case for
   historical comparison only. Record any new case identity before a deciding
   run.
3. Run the four-prompt qualification on both frontends with the pinned CUDA
   host, model, and native library. Record request counts, prompt boundaries,
   continuity, event order, errors, and evidence retrieval. Keep smoke and
   qualification slots out of counted results.
4. Capture a read-only workspace snapshot after each completed prompt if the
   adapter permits it. Run applicable hidden checks on isolated copies after
   the trial. If snapshots are unavailable, record that earlier correctness is
   unknown and limit M-02 claims to final grades and observed stops.
5. Measure cold provision, warm-pod startup, model load, four-prompt run time,
   grading, evidence retrieval, and shutdown cost. Use those numbers to propose
   the 16-slot M-02 sample and its cost cap.

## Open decisions

- Use the imported four prompts first or start with the Feature edition. The
  roadmap recommends the imported prompts, subject to grader qualification.
- Approve the separate M-01 smoke and qualification spend before any run that
  uses a model.
- Decide whether prompt-boundary snapshots are required for M-02 or whether
  final grades and observed stops are enough.

## Prepared grader revision

The Satyrn Evals branch `feat/m01-medium-qualification` (commit `0edb9f0`)
adds the qualified case revision `agentclinic-medium-r2`, case hash
`8613af08c40a267343eebd85bd40322131f4dcc337668c0b4b17550660deaa31`.
The original `agentclinic-medium` case stays unchanged.

The revision replaces source-syntax checks in Phase 2 and Phase 4 with runtime
behaviour checks. It accepts a named ID factory, a timestamp set in
`__post_init__`, keyword seeds, and a list append. It rejects a naive
timestamp, duplicate or missing IDs, and a later edit that removes an earlier
route. Known-good passes and known-broken fails only the heading check.

Verification:

- `satyrn-evals qualify --case agentclinic-medium-r2` passed.
- `tests/cases/test_agentclinic_medium_grader.py` passed 6 tests.
- Full Satyrn Evals suite passed 811 tests, 22 skipped, 34 subtests.
- Satyrn Evals quality gate passed.

The branch is not integrated yet. Integration waits for the E-05 block to
close so the E-05 pinned tree stays fixed. M-01 smoke and four-turn
qualification still need separate spend approval.

## Next action

After E-05 closes, integrate the Medium grader branch and use the r2 case for
M-01 qualification. Obtain separate approval for M-01 smoke spend before any
model trial. Keep the M-01 smoke and qualification slots separate from counted
M-02 results.

## Dated note (2026-12-29)

The corrected `agentclinic-medium-r2` case and the grader isolation repair are
now integrated locally in Satyrn Evals at `a515d85`. The statements in
[Prepared grader revision](#prepared-grader-revision) about a branch that is not
yet integrated stay as the historical preparation record. Read the
[integration continuation](2026-12-29-satyrn-local-integration-fixes-continuation.md)
for the current state. Paid Medium grading still needs approval. No regrade ran.
