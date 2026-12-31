# M-05 Localpowers workflow readiness notes

- Date: 2026-12-31
- Status: planning notes only. No plugin implementation or paid M-05 slot yet.
- Purpose: record the inputs, first bounded workflow, proof surface, and blockers
  for M-05 before paid work.
- Related records: [overnight work plan](2026-12-31-overnight-work-plan.md),
  [roster and plugin contract](../ROADMAP.md#localpowers-pax-plugin),
  [Superpowers compatibility](../ROADMAP.md#superpowers-compatibility-and-comparison-arms),
  and [M-03a results](2026-12-30-m03a-superpowers-reference-results.md).

## Required inputs

M-05 uses the frozen Easy bundle, the Feature edition, and an approved Add
Complaint fixture with at least two tasks. The fixture must provide a base
commit, a working branch, a real Task 1 implementation with a commit and passing
test, and a Task 2 that does not repeat Task 1. The pinned Superpowers
`task-done` script and plan ledger must be usable in the sandbox. The case
workspace must stay disposable and must not expose parent remotes or
credentials.

Current gaps: the approved Add Complaint fixture is not built, the
`localpowers-pax` package is not scaffolded, and the M-03a Superpowers
reference has no compliant preregistered trial yet. M-05 local preparation can
continue; M-06 waits for a valid reference.

## First bounded workflow and proof surface

Prefer one typed transition before a broad bundle. Candidate order:

1. **Artifact handoff:** read the current plan and revision; emit a typed
   `HandoffResolved` record with the next task ID and revision. Start Localpowers
   from a real upstream plan and ledger; resume an unfinished plan with the
   pinned execution skill; identify the same next task and checks without
   manual conversion.
2. **Verification state:** invalidate saved test evidence after a relevant file
   change and bind the passing result to the file revision digest. Refuse stale
   evidence.
3. **Feature review:** only after the first two have independent proof.

The first M-05 cycle needs two independent trials with opposite handoff
directions. Each trial completes Task 1 with real commits and a passing test,
then proves that the recipient starts Task 2 without repeating Task 1. Compare
remaining criteria, review state, and verification commands. Refuse automatic
resume on plan mismatch, missing approval, conflicting history, or stale test
evidence. Record every exception with version, difference, reason, user impact,
and fallback.

## Local proof before paid work

- Build the two workspace members only when their first consumer needs them:
  `localpowers-harness` for opt-in capabilities and `localpowers-pax` for the
  plugin; add `localpowers-core` only for shared workflow state.
- Prove the Harness capability with a scripted model without Pax: normal call,
  missing opportunity, false trigger, cleanup, cancellation, and recovery.
- Prove plugin load, explicit activation, effective configuration, capability
  inventory, session reset/resume/fork, and cleanup in plain Pax with a scripted
  model. Route interactive and headless input to the same controller.
- Record wheel identity, plugin version, settings digest, component IDs, and
  capability identity before a CUDA trial. Keep raw arguments and outputs in
  local evidence only.
- Pre-register the paid comparison separately after local proof and fixture
  approval. Do not combine M-05 with M-04 loop or acceptance remedies.
