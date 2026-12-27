# LP.8b Scorecard page design

- Status: implemented (schema v2 arm-aware)
- Date: 2026-12-27
- Cycle: LP.8b Evidence pages

## Purpose

Generate a public scorecard page from the sanitized entries under
`scorecards/entries/`. It follows the Mellum Worker scoreboard shape: a
summary table for current configurations and a full record of every trial,
with invalid trials kept visible.

## Scope

- Read one JSON entry per trial from `scorecards/entries/`.
- Render a summary grouped by case, agent, and model with passed/runs, valid
  and invalid counts, check pass rate, and best passing turns and wall time.
- Render every trial with date, run id, case, agent, model, status, mechanical
  status, checks, failed checks, turns, wall, tokens, compactions, and tool
  errors.
- Keep the page generated from entries; do not edit it by hand.
- Record the arm label, case hash, agent version, and host profile hash in each
  entry. Group summary rows by all of them. Show valid-only and all-trial check
  rates with explicit labels.
- Do not include raw telemetry, prompts, workspace files, or host paths.

## Acceptance

- `python -m localpowers.scorecard render --entries-dir scorecards/entries --output docs/scorecard.md`
  writes the page.
- The page is in site navigation and linked from the learning center.
- The strict Zensical build passes.
