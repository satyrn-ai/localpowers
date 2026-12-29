# M-01 Medium qualification preparation

- Status: preparation only. No Medium slot ran and no Medium code changed.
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

## Next action

After the E-04 block closes, work on the Medium grader corrections and
qualification fixtures in a separate Satyrn Evals cycle. Do not change the E-04
pinned tree while the E-04 block is open.
