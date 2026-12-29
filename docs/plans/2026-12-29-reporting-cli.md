# Evaluation reporting CLI implementation plan

**Goal:** Reconcile a frozen trial schedule with worker summaries, and report
per-arm statistics and a per-lesson budget index.

**Design:** [evaluation reporting CLI design](../specs/2026-12-29-reporting-cli-design.md)

**User documentation:**

- [Evaluation reporting CLI](../reporting-cli.md)

- Status: active
- Date: 2026-12-29
- Cycle: Evaluation reporting CLI

## Tasks

- [x] Add `src/localpowers/audit.py` with one calculation layer: plan and
      summary loading, schema normalization, reconciliation states, findings,
      per-arm statistics, and the per-lesson budget index.
- [x] Add the `audit` and `report` subcommands, the JSON document with
      `schema_version`, and the Markdown renderer that reads that document.
- [x] Write the behavioral tests before the implementation. Cover the E-04
      schema, the three states, the duplicate and mismatch findings, the invalid
      trial with a full check score, the measured zero and the missing
      measurement, the suppressed index, and the weight tradeoff.
- [x] Run the strict site build and the quality gate.

## Result

The CLI is in `src/localpowers/audit.py`, with the `python -m localpowers`
entry point in `src/localpowers/__main__.py`. It uses the standard library only
and writes no file.

The tests use small fixtures and a command-line invocation. They check the
denominators, the cost of invalid trials and the effect of missing data.
The strict site build checks the documentation and navigation.

A separate check used the original E-04 and E-05 plans and worker summaries.
The reports matched 32 and 192 planned trials. Independent calculations
confirmed the pass counts and check counts for all 28 groups. They also
confirmed the resource totals and medians for tokens, turns, failed tool
calls and duration. All 12 equal-weight indices agreed.

The review remains open. Direct public record validation and identity
verification are separate work.
