# LP.3 Trusted baseline implementation plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use
> superpowers:executing-plans to implement this plan task-by-task. Steps use
> checkbox (`- [ ]`) syntax for tracking.

**Goal:** Record a preregistered baseline of Ternary Bonsai 2 9B with no added
help on two published AgentClinic cases and retain the evidence outside Git.

**Architecture:** Localpowers holds the design, preregistration, plan, and
result record. Satyrn Evals integration holds the harness, cases, host
profile, model profile, and public trial records. Raw runs stay in the local
evidence store.

**Tech Stack:** Markdown, Zensical, Satyrn Evals integration worktree,
`devenv`, `uv`, Nono, Pi, and the local Mac Metal host.

**Design:** `docs/specs/2026-12-25-lp3-trusted-baseline-design.md`

- Status: closed
- Date: 2026-12-25
- Cycle: LP.3 Trusted baseline
- Approval: The user approved starting the LP.3 preregistration on 2026-12-25.
  The baseline run waits for approval of the preregistration.

## User documentation

This cycle adds research records and a baseline result. It changes no
Localpowers user-facing product behavior. It adds no user documentation page.
This plan records that fact as the Localpowers SDD requires.

## Global Constraints

- Use ASD-STE100 Simplified Technical English, Issue 9, Strict mode for
  Localpowers documents.
- Do not use a CUDA or Linux host for this baseline. Use the local Mac Metal
  host.
- Do not put raw telemetry, full prompts, trial workspaces, or large trial
  output in Git.
- Keep raw evidence in the local evidence store and apply Localpowers ADR 0003.
- Do not push without user approval.
- Do not change the Satyrn Evals integration worktree, case files, grader,
  model profile settings, or preregistration after the run starts.
- Use the Testing Value Gate. This is a research cycle, so use the recorded
  harness report and direct evidence checks instead of new Localpowers tests.

## Tasks

### Task 1: Freeze the design and preregistration

**Files:** `docs/specs/2026-12-25-lp3-trusted-baseline-design.md`,
`docs/research/2026-12-25-lp3-baseline-preregistration.md`, this plan, and
their indexes.

- [x] Step 1: Write the LP.3 design record and preregistration.
- [x] Step 2: Add the records to the Localpowers indexes and site navigation.
- [x] Step 3: Read the preregistration to the user and wait for approval before
  the baseline run.

### Task 2: Prepare the local profiles and qualify the cases

**Files:** Local host and model profile files outside Git, and the Satyrn Evals
integration worktree.

- [x] Step 1: Enter `devenv shell` from the Satyrn Evals integration worktree
  and confirm the pinned Pi and llama.cpp versions.
- [x] Step 2: Confirm the model weights digest is
  `7a89ab48f5038c704480f60781f9b8d4035351f5f6beb7d11fad80001fde23f9`.
- [x] Step 3: Generate the model profile with `satyrn-evals model-profile`
  using the preregistered settings.
- [x] Step 4: Generate the host profile with `satyrn-evals host-profile` into
  the local evidence location and record its SHA-256.
- [x] Step 5: Run `satyrn-evals qualify` for both selected cases with that host
  profile. If a case fails qualification, record the fault and stop before the
  baseline run.

### Task 3: Run and retain the baseline

**Files:** Local raw evidence below
`../localpowers-evidence/lp3-baseline-2026-12-25` from the Localpowers checkout,
and the public records produced by Satyrn Evals.

- [x] Step 1: Create the local evidence root and run three trials of
  `agentclinic-01-home-page` with `--agent pi --provider nono --runs 3`.
- [x] Step 2: Run three trials of `agentclinic-medium` with the same host,
  model profile, agent, and run root.
- [x] Step 3: Run `satyrn-evals report --run-root <raw-root>` and keep the
  report output in the local evidence root.
- [x] Step 4: Run `satyrn-evals evidence-index --root <raw-root> --output
  <raw-root>/manifest.jsonl` and record the manifest SHA-256.
- [x] Step 5: Keep all raw records and artifacts in the local evidence root.
  Do not copy them into Git.

### Task 5: Retry the baseline with the PrismML server

- [x] Step 1: Generate the PrismML host profile with `host-profile
  --inference-executable`.
- [x] Step 2: Run `qualify` for both cases with the PrismML host profile.
- [x] Step 3: Run three trials of each case into
  `../localpowers-evidence/lp3-baseline-2026-12-25-prism` from the Localpowers
  checkout.
- [x] Step 4: Write the PrismML result, report, and manifest.
- [x] Step 5: Close the cycle only after the result record and site checks
  pass.

### Task 4: Record results and close the cycle

**Files:** `docs/research/2026-12-25-lp3-baseline-results.md`, this plan,
`ROADMAP.md`, `docs/plans/README.md`, and `docs/research/README.md`.

- [x] Step 1: Write the result record with case pass counts, per-check rates,
  mechanical validity, metrics, faults, run duration, and local cost.
- [x] Step 2: Link the raw evidence root, public record paths, and manifest
  SHA-256 without committing raw evidence.
- [x] Step 3: Update this plan `## Result`, change its status to `closed`, and
  move it to `docs/plans/archive/`.
- [x] Step 4: Update the roadmap status for LP.3 and the relevant index links.
- [x] Step 5: Run the Localpowers quality gate and strict site build.


## Result

The first baseline attempt with the upstream llama.cpp `b9190` server failed in
all six trials at model load. The PrismML llama.cpp rerun completed five valid
trials and one invalid trial. No trial passed every expected check. The
`agentclinic-01-home-page` valid trials passed 2 of 14 checks each, and the
`agentclinic-medium` valid trials passed 1 of 18 checks each.

The failed attempt and the PrismML baseline result are recorded in
[attempt 1](../../research/2026-12-25-lp3-baseline-results.md) and
[PrismML result](../../research/2026-12-25-lp3-baseline-prism-results.md). The raw
evidence stays in `localpowers-evidence` outside Git. The PrismML baseline
manifest SHA-256 is `679b15ea4189dcb28aab68c1cfb61d45b882abc3476f1e93303fa6ccf9eea71a`.
No comparative claim follows from this descriptive baseline.
