# LP.8b Scorecard page implementation plan

**Goal:** Generate the first public scorecard page from sanitized trial entries.

**Design:** [LP.8b scorecard page design](../specs/2026-12-27-lp8b-scorecard-page-design.md)

- Status: active
- Date: 2026-12-27
- Cycle: LP.8b Evidence pages

## Tasks

- [x] Render the summary and full trial tables from `scorecards/entries/`.
- [x] Add the generated page to the site navigation and learning center.
- [x] Add renderer tests and generate `docs/scorecard.md` from the six Phase 2
  entries.
- [x] Run the strict site build, quality gate, and Localpowers tests.

## Result

The generated scorecard page is `docs/scorecard.md`. It covers six Phase 2
entries from the partial n=6 screen: 2 passed, 2 valid failed, and 2 invalid
trials. The page states that the screen makes no comparative claim.
