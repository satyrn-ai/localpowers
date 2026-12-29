# Reporting public records implementation plan

- Status: active
- Date: 2026-12-30
- Cycle: Evaluation reporting CLI
- Design: [reporting CLI design](../specs/2026-12-29-reporting-cli-design.md)
- User documentation: [Evaluation reporting CLI](../reporting-cli.md)

## Goal

Extend the read-only reporting CLI and runner identity checks so that the CLI
reads Satyrn Evals public records and runner state directly, matches frozen
identity evidence, produces versioned JSON first, and renders reports and
scorecard entries from the same data.

## Tasks

- [x] Add a standard-library public record validator and summary module that
      follows the Satyrn Evals schema version 4 and 5 fields.
- [x] Add a shared identity module for canonical design digests, extended
      preflight identity validation, observed record extraction and mismatch
      checks. Use it in the runner and the audit.
- [x] Extend the runner with extended preflight failure checks, the design
      freeze file, the dated proof exception and observed record comparison.
- [x] Extend the audit with public record mode, runner state mode, the five
      trial states, identity and comparison checks, mechanism checks, worker
      concentration, directional statements, automatic rankings and schema
      version 2 output.
- [x] Update the Markdown renderer to render tables and directional statements
      from the JSON document and publish no host path.
- [x] Update the scorecard exporter to use the shared public record summary and
      to accept report JSON.
- [x] Write failing tests first for the runner identity checks and for the
      handoff failure cases 1 through 12 with small public-record fixtures and
      a real CLI invocation. Keep legacy summary compatibility tests.
- [x] Update the user documentation after implementation and run the full
      pytest suite, the quality gate and the strict site build.

## Result

The slice is implemented in `src/localpowers/public_record.py`,
`src/localpowers/identity.py`, `src/localpowers/audit.py`,
`src/localpowers/runner.py` and `src/localpowers/scorecard.py`.

The reporting CLI emits schema version 2 JSON and renders the Markdown report,
metric metadata and directional statements from that JSON. It reads legacy
summaries, Satyrn Evals public records and runner state. The runner freezes the
design digest before the first counted slot and compares the observed identity
with the frozen expectation.

The tests use small public record fixtures and a real CLI invocation for the
12 handoff failure cases. The legacy summary tests keep their coverage with the
schema version 2 state and totals migration. The strict site build, the full
pytest suite and the full quality gate pass.

Review remains open. The reusable Satyrn Evals contract stays a proposal for
the final report. The case composition study remains separate work.
