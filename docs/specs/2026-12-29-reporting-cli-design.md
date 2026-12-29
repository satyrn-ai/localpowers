# Evaluation reporting CLI design

- Status: approved
- Date: 2026-12-30
- Cycle: Evaluation reporting CLI
- Related records: [glossary](../glossary.md), [LP.8b scorecard page design](2026-12-27-lp8b-scorecard-page-design.md), [plan](../plans/2026-12-30-reporting-public-records.md), [earlier plan](../plans/2026-12-29-reporting-cli.md).

## Purpose

The E-04 and E-05 corrections need a reader that reconciles a frozen schedule
with the public records and the runner state. The summary-only reader from
2026-12-29 trusts summary fields. This extension reads Satyrn Evals public
records and runner state directly and applies the identity, comparison and
publication checks.

The CLI is read-only. It compares each planned trial with the worker summaries,
the runner state and the public records. It reports quality, resource use and
expensive failures together.

## Scope

In scope:

- `python -m localpowers audit` and `python -m localpowers report`.
- A design plan or a directory of `plan-worker-*.json` files as the schedule.
- A run root of `worker-*/counted-summary.json`, one `counted-summary.json`,
  `runs/*/result.json`, or a runner state root with `*/slot-*.json` files.
- Direct public record validation with the standard library only.
- Distinct unstarted, started-without-record, incomplete, invalid and recorded
  public record states.
- Identity matching for comparison, block, position, case id and hash, grading
  contract, configuration, worker, seed, weights, profiles, native library,
  installed sources, instruction, inputs, effective tools and command.
- Approved cross-case comparisons with one qualified task and one grading
  contract.
- Runner schedule freeze, design digest verification, dated proof exceptions
  and extended preflight identity checks.
- Versioned JSON output, and Markdown generated from that JSON.
- Per-arm statistics, directional statements, worker breakdown, mechanism
  checks, automatic rankings for complete comparisons, and a per-lesson budget
  index with suppress and qualify rules.
- Scorecard entries from the same validated record data.
- User documentation and acceptance tests for the handoff failure cases.

Out of scope:

- New model trials, paid runs and raw evidence archives.
- Case composition studies and recipes.
- Editing Satyrn Evals. This cycle proposes a reusable contract in the final
  report.
- Rewriting historical E-04 and E-05 reports or records.
- Ranking arms across blocks, and any significance or causal claim.

## Command surface

```text
python -m localpowers audit  --design DESIGN --run-root ROOT [--format json|markdown]
python -m localpowers report --design DESIGN --run-root ROOT [--format json|markdown]
```

`--design` accepts one plan file or a directory. A directory supplies each
`plan-worker-*.json` file. `--run-root` accepts these inputs:

- A directory with `worker-*/counted-summary.json`, or one
  `counted-summary.json` file. If the run root has no public record and no
  runner state, the CLI uses legacy summary mode.
- A Satyrn Evals run root with `runs/*/result.json`, or a worker run root with
  `worker-*/runs/*/result.json`.
- A runner state root with `<block_id>/slot-NNN.json` and
  `<block_id>/design-freeze.json`.

The CLI is read-only. It uses the Python standard library only. The default
format is `json`.

`audit` prints the reconciliation and the findings. It returns exit code 1 when
one error-severity finding exists, and exit code 0 when the reconciliation is
clean. `report` prints the same reconciliation, the findings, the statistics,
the directional statements and the budget index. It returns exit code 0 when it
writes the report, and exit code 1 when an input cannot be read.

The JSON document has `schema_version` 2. Schema version 1 documents remain
readable as historical output. The migration changes the state names and adds
the public record fields, as described in [Output rules](#output-rules).

## Design model

A design plan carries `block_id` and `slots`. A plan slot carries `slot`, `arm`,
`run` and the group fields. The case id comes from the value after `--case` in
the `run` list. The E-04 plans and summaries use `cell` in place of `lesson`
and `arm` in place of `variant`. The reader accepts both schemas. It reads the
group from `lesson` and falls back to `cell`. It reads the comparison variant
from `variant`, and falls back to `arm` only when that value is `C` or `T`.

A plan slot can also carry these frozen identity fields. The fields can be
direct slot fields or members of an `expected` object in the slot:

- `comparison`, `qualified_task`, `grading_contract`.
- `case_sha256`, `instruction_sha256`.
- `arm`, `command_sha256`, `inputs_sha256`, `effective_sha256`.
- `worker`, `run_id`, `model`, `agent`.
- `weights_sha256` or `model_sha256`.
- `host_profile_sha256`, `model_profile_sha256`.
- `native_library_sha256`, `installed_sources_sha256`.
- `effective_tools` and `sampling`. `sampling` carries `seed`, `temperature`,
  `top_p`, `top_k`, `min_p`, `presence_penalty`, `thinking`,
  `context_window` and `max_output_tokens`.
- `mechanisms`, a list of configured mechanism records. A record names `name`
  and `metric`.

A plan can carry an approved `comparisons` list. Each entry names `id`,
`qualified_task` and `grading_contract`. A plan slot cites the comparison with
its `comparison` field. If the comparison field is absent, the CLI uses the
lesson or cell as the comparison id.

The `grading_contract` value is the SHA-256 digest of the sorted check ids, or
an object with `check_ids` or `sha256`. The public record supplies the observed
contract through the sorted keys of its `checks` object.

Plan files that share a `block_id` merge into one block, because each worker
plan holds one column of the schedule. A slot number that two plan slots share
is an error. Two plan files that share a `block_id` must agree on the block
identity fields. Two blocks must not share a non-empty `block_label`.

A plan can carry a dated `proof_exception` object with `date` and `reason`.
The CLI records this object in the output. The CLI uses it only when a frozen
schedule digest or required historical evidence is unavailable. The date uses
the `YYYY-MM-DD` form. The reason must be non-empty.

## Public record model

The CLI validates a Satyrn Evals public record with the standard library. The
validation follows the schema version 4 and 5 fields of `PublicRecord`:

- The record has `schema_version`, `case`, `case_sha256`, `engine`, `run_id`,
  `status`, `mechanical_status`, `check_status`, `agent`, `model`,
  `model_sha256`, `checks`, `layout`, `sandbox`, `artifacts`, `timing`,
  `metrics` and `configuration`.
- The status values and the mechanical status values match the Evals schema.
- The check status agrees with the checks. An empty check set has
  `check_status` `incomplete`. A full passed set has `passed`. A check set with
  one failed check has `failed`.
- A valid record that claims `passed` has a non-empty check set and every check
  passed.
- A mechanical invalid record can claim `passed` only as an invalid claim. It
  earns no valid pass, and it keeps its checks and costs.
- The metric values are non-negative integers, objects or the string `missing`.
  The string `missing` is not a measured zero.

The CLI derives the measurements from the public record. It does not trust
summary metric fields when a public record exists. It reads tokens, turns, tool
calls, failed tool calls, follow-ups, compactions and duration from the public
record. The CLI keeps the summary fields for legacy summary mode.

The CLI reads the trial artifacts next to the public record. It hashes
`instruction.md` and compares the digest with `instruction_sha256`. It hashes
`model-profile.json` and compares the digest with the record
`sandbox.model_profile_sha256`. It reads observed native library and installed
source digests from `identity-evidence.json` when those keys are not in the
public record. The proposed Evals contract moves these observed fields into the
public record.

The CLI never calls a declared value an observed value. The expected values
come from the design plan and the runner state. The observed values come from
the public record and the trial artifacts.

## States of a planned trial

The CLI matches a planned trial to a link by the stable pair `(block_id, slot)`.
A link comes from the runner state, a worker summary or the plan `run_id`. Each
planned trial has one state.

| State | Meaning |
| --- | --- |
| `recorded` | The public record is valid, complete and matched to the design. |
| `invalid` | The public record is valid and complete, and `mechanical_status` is `invalid`. |
| `incomplete` | A linked record exists, but its schema, evidence, identity or checks are incomplete or contradictory. |
| `started_without_record` | A runner state or summary entry exists, and the public record file is absent. |
| `unstarted` | No runner state, summary entry or linked public record holds this position. |

A legacy summary with `mechanical_status` `valid` maps to `recorded`. A legacy
summary with `mechanical_status` `invalid` maps to `invalid`. A legacy summary
with no record path maps to `started_without_record`. The legacy summary mode
publishes a limitation that the CLI did not examine public records.

A recorded trial is `valid` only in the `recorded` state. A valid pass needs
the `recorded` state and the outcome `passed`. An invalid trial earns no valid
pass, even when all checks passed. It keeps its cost and its checks. An
incomplete trial stays out of the recorded population and out of automatic
rankings.

A measurement that the record omits is `missing`. A measured zero is a value.
The CLI keeps these two results apart.

## Findings

An error finding makes `audit` fail. The audit reports an error when:

- The schedule is empty.
- A planned trial is `unstarted` or `started_without_record`.
- A design plan or a summary is not valid JSON, or has no usable `block_id` or
  `slots`.
- A public record is not valid JSON, fails validation, or contradicts its
  checks, status or metrics.
- Two slots in one block share a slot number.
- Two summary entries or runner states claim one scheduled position.
- One run id appears in two records or links.
- A summary or runner state names a block or slot that the design does not
  declare.
- A public record has no planned link, or a link run id disagrees with the
  record run id or its parent directory name.
- The worker that holds a summary or runner state differs from the worker in
  the design.
- A case, arm, lesson, variant or comparison differs from the design for one
  position.
- A required design identity field is absent in public record mode.
- An observed identity field is absent, or it differs from the frozen expected
  value. This covers case id, case hash, instruction hash, inputs, command,
  configuration, weights digest, host profile, model profile, native library,
  installed sources, effective tools, sampling, seed, model and agent.
- The observed grading contract differs from the design contract.
- Two case ids share a comparison without an approved comparison declaration
  with one qualified task and one grading contract.
- One comparison has more than one grading contract.
- A valid trial claims a pass without a complete set of successful checks.
- A comparison label identifies more than one case or group in the same block.
- A check count is invalid, or a recorded trial has no known validity.
- A runner state records a runner error or a configuration mismatch.
- The design digest differs from the runner freeze digest, or a recorded trial
  has no schedule freeze and no dated proof exception.
- Two block plans use one block label with conflicting block identity fields,
  or two blocks share a non-empty `block_label`.

A warning finding changes no exit code. The CLI warns when:

- A design slot has no case id.
- An invalid trial has the outcome `passed`.
- A recorded trial lacks a measurement that the report needs.
- A configured mechanism has missing telemetry.
- A configured mechanism has measured zero activity.
- One worker holds most failed or invalid observations.
- Two blocks use the same arm label. The arms stay separate.
- The CLI records a dated proof exception.

A suppressed budget index is not a finding. Its own row gives the status and
the reason.

## Identity checks for the runner

The runner requires one preflight identity object for each slot. The identity
must carry the expected case, case hash, instruction hash, arm, command digest,
input digest, model, agent, weights digest, host profile digest, model profile
digest, native library digest, installed source digest, effective tools and
sampling settings. If a required field is absent, the preflight fails before
the runner marks the slot started.

The runner compares the observed public record and trial artifacts with the
expected identity. It checks the actual weights digest, host profile, model
profile, native library, installed sources, case, instruction, inputs,
effective tools, sampling, seed and command. A missing required observed
evidence field is a configuration mismatch. The runner halts the block and does
not count the slot.

Before the first counted trial, the runner writes
`<state-dir>/<block_id>/design-freeze.json`. The file holds the canonical
`design_sha256`, the freeze time and a dated exception when proof was not
available. The digest covers the block schedule and excludes
`working_directory` and `proof_exception`. A later run with a different digest
halts before it starts a slot. A runner state with started slots and no freeze
file fails unless the plan supplies a dated `proof_exception`.

## Statistics for each arm

`report` gives each arm of each block one row. A row holds:

- The count of each state, and the valid and invalid counts.
- Fixed-sample passes: valid passes of all planned trials.
- Valid-only passes: valid passes of the valid trials.
- Two check rates: one over recorded and invalid public records, and one over
  valid trials. Legacy summary mode uses recorded summaries for the first rate.
- A worker breakdown with every observation, including unstarted,
  started-without-record and incomplete positions.
- A mechanism summary for each configured mechanism.

Each rate states its numerator, its denominator, the population, the unit, the
missing count, the aggregation and the metric direction. Each resource measure
states the median, the total, the minimum, the maximum, the coverage, the
missing count, the total for invalid trials and the largest failure. The
measures are input tokens, output tokens, total tokens, turns, tool calls,
failed tool calls, completion follow-ups, compactions and trial seconds.

The CLI reports no tail percentile. Eight trials cannot support that claim.

For each resource, read the median and the largest failed trial together. The
latter includes invalid trials. The total per valid pass includes the resources
that all recorded trials used. This ratio is unavailable without a valid pass
or a complete set of measurements. Make sure that the planned count agrees
before you compare costs.

## Directional statements

`report` emits directional statements in the JSON document. Each statement
compares two arms in one block, comparison and case for one metric. The
statement includes the two arm labels, the metric, the two values, the metric
direction, the unit, the aggregation, the population, the numerator and
denominator when the metric is a rate, and the missing count.

The Markdown output renders each statement from the JSON. It does not
recalculate the direction. The audit fails when a statement contradicts the
arm data or the record checks.

## Mechanism checks

A configured mechanism comes from the plan slot `mechanisms` list or the
`--completion-followups` flag in the plan `run` list. The completion follow-up
mechanism maps to the `followups` measurement.

A configured mechanism has one of three results:

- `acted`, when the measured value is more than zero.
- `measured_zero`, when the measured value is zero.
- `missing_telemetry`, when the measurement is missing or the telemetry state
  is missing or corrupt.

The CLI reports `measured_zero` as `mechanism_not_observed` and it reports
`missing_telemetry` as `missing_mechanism_telemetry`. The two findings stay
separate. The budget index does not give credit for a mechanism that did not
act.

## Budget index

The index compares the resource use of one treatment against its control. It
uses total tokens per planned trial as `T` and total model turns per planned
trial as `R`. It uses all recorded trials, including invalid trials.

```text
control index   = 100
treatment index = 100 x (w x T_treatment / T_control + (1 - w) x R_treatment / R_control)
```

A lower index means less resource use. The index has no monetary unit. `w` is
the weight of tokens, and `1 - w` is the weight of turns.

For each lesson the report gives:

- The token ratio and the turn ratio.
- The correlation of tokens and turns across the lesson trials.
- The treatment index at weights 0.25, 0.50 and 0.75.

Use the index only after a successful audit. The report suppresses the index
for an incomplete comparison. The following conditions prevent a score:

- The pair has no `C` and `T` variant, as in E-04 (`no_pair`).
- The control and treatment planned counts differ (`unmatched_sample`).
- A planned trial in the pair is `unstarted`, `started_without_record` or
  `incomplete` (`incomplete_sample`).
- A planned trial lacks a needed measurement (`missing_measurement`).
- A control total is zero (`zero_denominator`).
- The audit has an error (`audit_error`).

A planned trial with no lesson and no cell joins the `ungrouped` lesson. The
report gives that lesson an index row, so no trial is silently absent.

The report shows a **tradeoff** when the index is below 100 at weight 0.25 and
above 100 at weight 0.75, or the reverse. A tradeoff makes no single direction
claim. It is a qualified score, not an automatic ranking entry.

An index entry names its `eligible_for_ranking` flag and its
`adoption_blockers`. A tradeoff, an incomplete pair, an audit error, a missing
measurement, a missing mechanism telemetry field or a mechanism that did not
act prevents automatic adoption. The top-level `automatic_rankings` list
contains only complete comparisons that meet the rules. It never joins two
blocks by an arm label.

## Scorecard entries

The scorecard exporter uses the same public record validation, validity rule,
check counts and measurement extraction as the reporting CLI. The scorecard
CLI accepts a report JSON document with `--report-json` and builds scorecard
entries from the reconciled rows. The entries keep the sanitized fields and do
not include host paths, prompts, logs or device identifiers.

## Output rules

The JSON output includes `schema_version` 2. Each table and each directional
statement in the Markdown output comes from the JSON document. The Markdown
output includes metric metadata with numerator, denominator, population, unit,
missing count, aggregation and metric direction.

The output contains no host path, record path, prompt, log or device
identifier. A record path supplies only its run id, which is the parent
directory name. The output does not publish GPU UUIDs.

The schema version 2 migration keeps the old input files. It changes the state
names to the five states, moves the missing record count to
`started_without_record`, adds `incomplete` and `invalid` totals, and adds the
record, identity, comparison, statement, mechanism, ranking and exception
fields. Consumers of schema version 1 must read the new state names and the new
`totals` keys. Legacy summary-only input is still accepted and reports its
limit.

## Limits

The CLI validates the public record fields that the Satyrn Evals schema
defines. The native library and installed source digests use the local sidecar
`identity-evidence.json` until Satyrn Evals records them. The CLI does not
authenticate any artifact with a cryptographic signature.

The CLI reads one model and one host per comparison unless the design declares
separate blocks. It does not infer a missing plan from observed results. It
does not supply declared values for missing observed settings.

The historical E-04 and E-05 summaries remain readable in legacy summary mode.
A public record audit of a historical archive needs the extracted public
records and the frozen identity evidence. If the evidence is absent, the report
needs a dated proof exception or it stays in summary-only mode with its limit.
A historical plan that puts more than one case id in one lesson needs an
approved comparison declaration with one qualified task and one grading
contract.

The CLI states no causal claim, no significance claim, and no claim outside the
matched block.

## Acceptance for the implementation cycle

- `audit` reconciles legacy E-04 and E-05 summaries with the documented schema
  migration.
- `audit` reads Evals public records and runner state directly.
- The five states are distinct: `recorded`, `invalid`, `incomplete`,
  `started_without_record` and `unstarted`.
- Public record validation rejects a contradictory record and an invalid pass
  claim.
- Duplicate positions, duplicate run ids, unexpected records and link
  mismatches fail the audit.
- An approved cross-case comparison with one qualified task and one grading
  contract passes. An undeclared cross-case comparison or a grader change fails.
- Identity mismatches for seed, weights, profiles, native library, installed
  sources, tools, sampling, instruction, inputs and command fail the audit and
  the runner.
- The runner freezes the schedule digest before the first slot. A changed
  digest fails. A missing freeze needs a dated exception.
- A configured mechanism with measured zero differs from missing telemetry.
- The worker breakdown includes every observation and flags concentration.
- Generated Markdown states the direction from the JSON and does not reverse
  E-04 failed tool call counts.
- The budget index suppresses or qualifies a score without a usable denominator,
  with a lost metric, or with a weight-dependent direction.
- Scorecard entries use the same validity and measurement data.
- The output contains no host path, GPU UUID, prompt or raw log.
- The handoff failure cases 1 through 12 have automated acceptance checks that
  invoke the real CLI with small public-record fixtures.
- `uv run --frozen pytest`, the complete quality gate and the strict site build
  pass.
