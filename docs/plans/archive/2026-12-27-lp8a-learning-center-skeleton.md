# LP.8a Learning center skeleton implementation plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use
> superpowers:executing-plans to implement this plan task-by-task. Steps use
> checkbox (`- [ ]`) syntax for tracking.

**Goal:** Recreate the first Small AI Learning Center structure in the
Localpowers site with Satyrn Agent as the working agent.

**Architecture:** Keep the center in the existing Zensical site. One landing
page carries the first navigation sections. Later cycles split pages and add
generated scoreboards. Raw evidence stays in the local evidence store.

**Tech Stack:** Markdown, Zensical, Satyrn Evals, Satyrn Agent.

**Design:** [LP.8a learning center skeleton](../../specs/2026-12-27-lp8a-learning-center-skeleton-design.md)

- Status: closed
- Date: 2026-12-27
- Cycle: LP.8a Learning center skeleton
- Approval: The user approved the roadmap adjustment on 2026-12-27: LP.4 is
  held, LP.8a is current, and Satyrn Agent is the working agent.

## Global Constraints

- Use ASD-STE100 Simplified Technical English, Issue 9, Strict mode for
  Localpowers documents.
- Do not copy raw telemetry, full prompts, or large trial output into Git.
- Do not make a comparative claim without preregistration.
- Do not create GitHub issues until the user asks.
- Keep the page in `docs/` and in `nav` in `zensical.toml`.

## Tasks

### Task 1: Create the learning center landing page

**Files:** `docs/learning-center.md`, `zensical.toml`

- [x] Step 1: Add the landing page with introduction, getting started,
  glossary, pathologies, lessons, scoreboard, and challenge sections.
- [x] Step 2: Add the page to site navigation.
- [x] Step 3: Link the Satyrn Agent workshop screen and the glossary.

### Task 2: Record the Satyrn Agent getting-started path

**Files:** `docs/learning-center.md`

- [x] Step 1: Name Satyrn Agent `0.1.0`, Bonsai 2 9B, the weights digest, and
  the macOS Metal prerequisites.
- [x] Step 2: Show the `check-inference`, `run --agent satyrn-agent`, `report`,
  and `evidence-index` commands.
- [x] Step 3: State that the smoke trials are exploratory and keep evidence
  outside Git.

### Task 3: Verify the first slice

**Files:** `docs/plans/2026-12-27-lp8a-learning-center-skeleton.md`

- [x] Step 1: Run the strict site build and the quality gate.
- [x] Step 2: Check that no host paths or private data entered the new page.
- [x] Step 3: Record the result and close the cycle after the first site
  slice.

## Result

Added the learning center landing page and navigation, the Satyrn Agent getting
started path, the scorecard export and rendering support, and six Phase 2
scorecard entries. The strict site build, quality gate, and exporter tests pass.
The next cycle is LP.8b scorecard and lesson evidence pages.
