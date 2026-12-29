# Evaluation reporting CLI design

- Status: approved
- Date: 2026-12-29
- Cycle: Evaluation reporting CLI
- Related records: [glossary](../glossary.md), [LP.8b scorecard page design](2026-12-27-lp8b-scorecard-page-design.md), [plan](../plans/2026-12-29-reporting-cli.md).

## Purpose

The E-04 and E-05 corrections need a reader that reconciles a frozen schedule
with the worker summaries. The scorecard exporter lists the records that exist.
A directory listing cannot prove that an absent planned trial never started.

This cycle adds one read-only reporting CLI to Localpowers. It compares each
planned trial with the worker summaries and reports quality, resource use, and
expensive failures together.

## Scope

In scope:

- `python -m localpowers audit` and `python -m localpowers report`.
- A design plan or a directory of `plan-worker-*.json` files as the schedule.
- A run root of `worker-*/counted-summary.json` or one `counted-summary.json`.
- Schedule reconciliation with separate unstarted, missing, invalid, and
  recorded states.
- Per-arm statistics for all recorded trials and for valid trials separately.
- A per-lesson budget index with control and treatment pairs, plus sensitivity
  to weights of 0.25, 0.50, and 0.75.
- Versioned JSON output, and Markdown generated from that JSON.
- User documentation and behavioral tests.

Out of scope:

- New model trials, paid runs, and raw evidence archives.
- Reading `result.json` files. The CLI reads summaries only.
- Grading, regrading, and scorecard entry export.
- Satyrn Evals changes. This cycle publishes a local contract only.
- Ranking arms across blocks, and any significance claim.

## Command surface

```text
python -m localpowers audit  --design DESIGN --run-root ROOT [--format json|markdown]
python -m localpowers report --design DESIGN --run-root ROOT [--format json|markdown]
```

`--design` accepts one plan file or a directory. A directory supplies each
`plan-worker-*.json` file. `--run-root` accepts a directory that holds
`worker-*/counted-summary.json`, a directory that holds `counted-summary.json`,
or one summary file.

The CLI is read-only. It uses the Python standard library only. The default
format is `json`.

`audit` prints the reconciliation and the findings. It returns exit code 1 when
one error-severity finding exists, and exit code 0 when the reconciliation is
clean. `report` prints the same reconciliation, the per-arm statistics, and the
budget index. It returns exit code 0 when it writes the report, and exit code 1
when an input cannot be read.

## Design model

A design plan carries `block_id` and `slots`. A plan slot carries `slot`, `arm`,
`run`, and the group fields. The case id comes from the value after `--case` in
the `run` list.

The E-04 plans and summaries use `cell` in place of `lesson`, and `arm` in
place of `variant`. The reader accepts both schemas. It reads the group from
`lesson` and falls back to `cell`. It reads the comparison variant from
`variant`, and falls back to `arm` only when that value is `C` or `T`.

A worker summary carries `block_id` and `slots`. A summary slot carries the
scheduled position, the case, the group fields, the record path, and the
measurements. The worker id comes from the `worker-<id>` directory name.

Matching uses the stable pair `(block_id, slot)`. An arm label never joins two
blocks.

Plan files that share a `block_id` merge into one block, because each worker
plan holds one column of the schedule. A slot number that two plan slots share
is an error.

## States

Each planned trial has one state:

| State | Condition |
| --- | --- |
| `recorded` | One summary entry holds this position and a record path. |
| `missing_record` | One summary entry holds this position and no record path. |
| `unstarted` | No summary entry holds this position. |

Each recorded trial has one validity and one outcome. Valid means
`mechanical_status` is `valid`. A valid pass needs both a valid trial and the
outcome `passed`. An invalid trial earns no valid pass, even when its checks
passed. An invalid trial stays in every planned-trial denominator and keeps its
costs.

A measurement that the summary omits is `missing`. A measured zero is a value
and not a missing measurement.

## Findings

`audit` reports these error findings:

- A plan or a summary is not valid JSON, or lacks a usable `block_id` or `slots`.
- Two plan slots in one block share a slot number.
- Two summary entries claim one scheduled position.
- One run id appears in two records.
- A summary names a block that the design does not declare.
- A summary names a slot that the design does not declare.
- A declared worker differs from the worker that holds the summary.
- A summary case or group field differs from the design for one position.
- A valid trial claims a pass without a complete set of successful checks.
- A comparison label identifies more than one case or group in the same block.
- A check count is invalid or a recorded trial has no known validity.

`audit` reports these warning findings:

- A plan slot has no case id.
- An invalid trial has the outcome `passed`.
- A recorded trial lacks a measurement that the report needs.

An error-severity finding makes the audit fail. A warning finding does not. A
suppressed index is not a finding. Its own row gives the status and the reason.

## Statistics

`report` gives each arm of each block a statistics row. A row holds the counts
for the three states, the valid and invalid counts, the fixed-sample passes, the
valid-only passes, and the two check rates: one over all recorded trials and one
over valid trials.

Each rate and each measure carries a numerator or a total, a denominator, the
population, the unit, the missing count, the aggregation, and the metric
direction. Every resource measure reports median, total, minimum, maximum,
coverage, and the total for invalid trials. The CLI reports no tail percentile,
because eight trials cannot support one.

For each resource, read the median and the largest failed trial together.
The latter includes invalid trials. The total per valid pass includes the
resources that all recorded trials used. This ratio is unavailable without
a valid pass or a complete set of measurements. Check the planned count
before you compare costs.

## Budget index

The index uses total tokens per planned trial as `T` and total model turns per
planned trial as `R`. It uses all recorded trials, including invalid trials.

```text
control index   = 100
treatment index = 100 x (w x T_treatment / T_control + (1 - w) x R_treatment / R_control)
```

A lower index means less resource use. The index has no monetary unit. The
report gives the token ratio, the turn ratio, the correlation of the two
measures across the lesson trials, and the index at weights 0.25, 0.50, and
0.75.

Use the index only after a successful audit. The report suppresses the
index for an incomplete comparison. The following conditions prevent a score.

- The pair has no `C` and `T` variant, as in E-04 (`no_pair`).
- The control and treatment planned counts differ (`unmatched_sample`).
- A planned trial in the pair is unstarted or missing a record
  (`incomplete_sample`).
- A planned trial lacks a needed measurement (`missing_measurement`).
- A control total is zero (`zero_denominator`).

A planned trial with no lesson and no cell joins the `ungrouped` lesson. The
report gives it an index row too, so that no trial is silently absent. It
normally suppresses that row.

The report shows a tradeoff when the index crosses 100 between weight 0.25 and
weight 0.75. In that case the report makes no single direction claim.

## Output rules

The JSON output includes `schema_version`. Each table and each directional
statement in the Markdown output comes from the JSON document. The output
contains no host path, record path, prompt, log, or device identifier. A record
path supplies only its run id, which is the parent directory name.

## Limits

The CLI does not verify a public record against its summary. It trusts the
summary fields and reconciles them with the design plan.

The CLI reads one slice: plans and counted summaries. It does not read seeds,
weight hashes, weights, host profiles, or frozen design digests. A case hash or a
seed check belongs to a later slice.

The CLI merges plan files that share a `block_id`. It cannot prove that two such
files describe one block.

The CLI states no causal claim, no significance claim, and no claim outside the
matched block.

## Acceptance for the implementation cycle

- `audit` reconciles an E-04 design that uses `cell` and `arm`.
- An unstarted trial and a started trial with no record are separate states.
- A duplicated position, a duplicated run id, and a worker mismatch fail the
  audit.
- An invalid trial with all checks passed earns no valid pass and keeps its cost.
- A measured zero and a missing measurement give different results.
- The index is suppressed when data is absent, and a weight change that crosses
  100 gives a tradeoff.
- The Markdown report renders from the JSON document and contains no host path.
- `uv run --frozen pytest`, `uv run --frozen ruff check`, `ruff format --check`,
  and `uv run --frozen ty check` pass. The strict site build passes.
