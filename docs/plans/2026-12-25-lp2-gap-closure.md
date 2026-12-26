# LP.2 Satyrn Evals gap closure implementation plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use
> superpowers:executing-plans to implement this plan task-by-task. Steps use
> checkbox (`- [ ]`) syntax for tracking.

**Goal:** Close the trusted grading gaps in Satyrn Evals and track the work from
Localpowers.

**Architecture:** Localpowers tracks the gap closure. The code changes live in
Satyrn Evals. The first Satyrn Evals cycle is verifier isolation (`#29`). The
second is the same-UID `/proc` limit (`#33`). Each Satyrn Evals cycle has its
own spec, plan, branch, and pull request.

**Tech Stack:** Markdown, Zensical, Satyrn Evals Python harness, Nono.

**Design:** `ROADMAP.md`,
`docs/research/2026-12-25-satyrn-evals-gap-harvest.md`

- Status: active
- Date: 2026-12-25
- Cycle: LP.2 Satyrn Evals gap closure
- Approval: The user approved the trusted grading pair on 2026-12-25 and chose
  verifier isolation (`#29`) first.

## Spec

This cycle changes no Localpowers product behavior or public contract. It needs
no Localpowers spec.

## User documentation

This cycle changes no Localpowers user-facing behavior. It adds no Localpowers
user documentation page. This plan records that fact as the Localpowers SDD
requires.

## Global Constraints

- Use ASD-STE100 Simplified Technical English, Issue 9, Strict mode for
  Localpowers documents.
- The Localpowers GitHub remote is skipped for now. The Satyrn Evals issue
  links to this Localpowers gap record wait for a remote.
- The Satyrn Evals work follows the Satyrn Evals SDD. The Localpowers user
  documentation step applies only to Localpowers cycles.
- Do not change the Satyrn Evals integration worktree. Start each Satyrn Evals
  cycle in a new worktree from `origin/main`.
- Do not push without user approval.

## Tasks

### Task 1: Start the verifier isolation cycle in Satyrn Evals

**Files:** Satyrn Evals worktree `.worktrees/verifier-isolation` on branch
`fix/verifier-isolation`, plus the Satyrn Evals spec, plan, source, tests, and
docs.

- [x] Step 1: Write the Satyrn Evals spec for `#29`.
- [x] Step 2: Write the Satyrn Evals plan for `#29`.
- [x] Step 3: Implement the separate application sandbox and the HTTP test
  interface.
- [x] Step 4: Add the hostile application regressions and migrate the current
  case grader.
- [x] Step 5: Run the Satyrn Evals tests and quality gate.
- [x] Step 6: Update the Satyrn Evals operator guide after implementation.

### Task 2: Start the same-UID `/proc` cycle in Satyrn Evals

**Files:** A new Satyrn Evals worktree from `origin/main`, plus the Satyrn Evals
spec, plan, source, tests, and docs.

- [x] Step 1: Write the Satyrn Evals spec for `#33`.
- [x] Step 2: Write the Satyrn Evals plan for `#33`.
- [x] Step 3: Narrow the `/proc` grants and add the real Nono behavior row.
- [x] Step 4: Run the Satyrn Evals tests and quality gate.
- [x] Step 5: Update the Satyrn Evals operator guide after implementation.

### Task 3: Record the Localpowers closure evidence

**Files:** `docs/research/2026-12-25-satyrn-evals-gap-harvest.md`, this plan,
and the Localpowers roadmap.

- [ ] Step 1: Record the Satyrn Evals cycle links when a Localpowers GitHub
  remote exists. No remote exists yet.
- [x] Step 2: Record the reviewed local integration branch for the first
  gap cycle. No pull request exists because the project is not pushed.
- [ ] Step 3: Update this plan `## Result` and move it to
  `docs/plans/archive/` when LP.2 closes.
