# Evaluation reporting CLI

The evaluation reporting CLI compares a frozen trial schedule with the worker
summaries, the runner state and the Satyrn Evals public records. It reports
quality, resource use and expensive failures together. It is read-only. It
reads design plans, summaries, runner state and public record artifacts, and it
writes no file.

The CLI uses the Python standard library only.

## Terms

A **design plan** is the frozen schedule. It holds one block and its planned
trials. The `slot` number identifies one planned trial. The `arm` label
identifies its configuration. Eight trials can share a label.

A **worker summary** is the file that one worker writes after its scheduled
trials. Each entry refers to one planned trial.

A **runner state** is the file that the runner writes for one slot. It records
the expected identity, the start status, the run id and the public record path.
The runner also writes a design freeze file before the first counted trial.

A **public record** is the authoritative result of one trial. It is the
`result.json` file that Satyrn Evals writes. It holds the checks, the metrics,
the sandbox identity and the configuration.

Use one **arm** for each configuration on the same case and grader. A
**lesson** asks a question about a comparison. The CLI can also read the
historical E-04 cell labels in the `arm` field. The **variant** is `C` for the
control and `T` for the treatment.

A **comparison** is a declared comparison of two or more arms. It names one
qualified task and one grading contract. A **grading contract** is the
SHA-256 digest of the sorted check ids, or an object with `check_ids` or
`sha256`.

## Command

Set `DESIGN` and `RUN_ROOT` to the input paths. Run these commands from the
repository root.

```bash
uv run --frozen python -m localpowers audit \
  --design "$DESIGN" \
  --run-root "$RUN_ROOT"

uv run --frozen python -m localpowers report \
  --design "$DESIGN" \
  --run-root "$RUN_ROOT" \
  --format markdown
```

`--design` accepts one plan file or a directory. A directory supplies each
`plan-worker-*.json` file in it.

`--run-root` accepts one of these inputs:

- A directory with `worker-*/counted-summary.json`.
- A directory with one `counted-summary.json`.
- One summary file.
- A Satyrn Evals run root with `runs/*/result.json`.
- A worker run root with `worker-*/runs/*/result.json`.
- A runner state root with `<block_id>/slot-NNN.json` and
  `<block_id>/design-freeze.json`.

`--format` is `json` or `markdown`. The default is `json`.

The JSON output includes `schema_version` 2. The Markdown output is generated
from the JSON document. Use the JSON for the full list of measurements,
findings, statements and rankings.

### Exit codes

| Command | Exit code 0 | Exit code 1 |
| --- | --- | --- |
| `audit` | The reconciliation is clean. | One error finding exists, or an input cannot be read. |
| `report` | The CLI wrote the report. Examine the findings. | An input cannot be read. |

A warning finding changes no exit code. The report states each finding in its
output.

## What the CLI reads

The CLI reads the design plans and the available record inputs.

In public record mode, the CLI reads the public records and the adjacent trial
artifacts. It reads `instruction.md` and `model-profile.json` from the trial
directory. It reads `identity-evidence.json` for the observed native library
and installed source digests when the public record does not hold them. It
does not read prompts, logs or raw telemetry.

In legacy summary mode, the CLI reads the design plans and worker summaries
only. The CLI uses this mode when the run root has no public record and no
runner state. The report states that it did not examine public records.

A design plan holds `block_id` and `slots`. Each slot holds `slot`, `arm`,
`run` and the group fields. The case id is the value after `--case` in the
`run` list.

A plan slot can hold frozen expected identity fields. The fields can be direct
slot fields or members of an `expected` object:

- `comparison`, `qualified_task`, `grading_contract`.
- `case_sha256`, `instruction_sha256`.
- `arm`, `command_sha256`, `inputs_sha256`, `effective_sha256`.
- `worker`, `run_id`, `model`, `agent`.
- `weights_sha256` or `model_sha256`.
- `host_profile_sha256`, `model_profile_sha256`.
- `native_library_sha256`, `installed_sources_sha256`.
- `effective_tools`.
- `sampling`, with `seed`, `temperature`, `top_p`, `top_k`, `min_p`,
  `presence_penalty`, `thinking`, `context_window` and `max_output_tokens`.
- `mechanisms`, a list of objects with `name` and `metric`.

A plan can hold an approved `comparisons` list. Each entry names `id`,
`qualified_task` and `grading_contract`. A plan can hold a dated
`proof_exception` object with `date` and `reason`.

The E-04 plans and summaries hold `cell` in place of `lesson`. The CLI accepts
both schemas. It reads the group from `lesson` and uses `cell` when `lesson` is
absent. It reads the variant from `variant`, and it uses `arm` when that value
is `C` or `T`.

Plan files that share a `block_id` merge into one block. Each worker plan holds
one column of the schedule. A slot number that two plan slots share is an
error. Two plan files with one `block_id` must agree on the block identity
fields. Two blocks must not share a non-empty `block_label`.

The output holds no host path, record path, prompt, log or device identifier.
A record path gives only its run id, which is the name of its parent directory.
The output holds no GPU UUID.

## States of a planned trial

The CLI matches a planned trial to a link by block id and slot number. A link
comes from the runner state, a worker summary or the plan `run_id`. Each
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
with no record path maps to `started_without_record`. Keep both states in the
planned count.

A recorded trial is `valid` only in the `recorded` state. A valid pass needs
the `recorded` state and the outcome `passed`. An invalid trial earns no valid
pass, even when all its checks passed. It keeps its cost and its checks. An
incomplete trial stays out of the recorded population and out of automatic
rankings.

A measurement that the record omits is `missing`. A measured zero is a value.
The CLI keeps these two results apart.

## Public record checks

The CLI validates a Satyrn Evals public record with the standard library. It
checks the schema version 4 and 5 fields, the status values, the check status,
the checks, the metrics, the sandbox block and the configuration block.

The CLI rejects these contradictions:

- A valid trial claims `passed` without a non-empty full passed check set.
- The check status disagrees with the checks.
- A metric has a negative or non-finite value.
- A check count has a negative value or passed more than total.

A mechanical invalid trial can claim `passed`. The CLI reports a warning and
gives no valid pass. The trial keeps its checks and costs.

The CLI compares the expected identity with the observed identity from the
public record and the trial artifacts. The identity covers the comparison,
block, position, case id and hash, grading contract, configuration, worker,
seed, weights digest, host profile, model profile, native library, installed
sources, instruction, inputs, effective tools, sampling, model and command.

A required expected field that is absent is an error in public record mode. A
required observed field that is absent is an incomplete record. A mismatch
between expected and observed is an error. The CLI never uses a declared value
as an observed value.

The CLI permits a comparison across two case ids only when the design declares
an approved comparison with one qualified task and one grading contract. The
cases stay separate in the output. A comparison with more than one grading
contract fails the audit.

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
- A summary or runner state names a block or a slot that the design does not
  declare.
- A public record has no planned link, or a link run id disagrees with the
  record run id or its parent directory name.
- The worker that holds a summary or runner state differs from the worker in
  the design.
- A case, an arm, a comparison field or a group field differs from the
  design for one position.
- A required expected identity field is absent in public record mode.
- An observed identity field is absent, or it differs from the frozen expected
  value.
- The observed grading contract differs from the design contract.
- Two case ids share a comparison without an approved comparison declaration.
- One comparison has more than one grading contract.
- A valid trial claims a pass without a complete set of successful checks.
- A comparison label identifies more than one case or group in the same block.
- A check count is invalid, or a recorded trial has no known validity.
- A runner state records a runner error or a configuration mismatch.
- The design digest differs from the runner freeze digest, or a recorded trial
  has no schedule freeze and no dated proof exception.
- Two block plans conflict on the block identity, or two blocks share a
  non-empty `block_label`.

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

## Runner identity checks

The runner requires the full preflight identity for each slot. The identity
must carry the case, case hash, instruction hash, arm, command digest, input
digest, model, agent, weights digest, host profile digest, model profile
digest, native library digest, installed source digest, effective tools and
sampling settings. If a required field is absent, the preflight fails before
the runner marks the slot started.

The runner compares the public record and trial artifacts with the expected
identity after the run. It checks the actual weights digest, host profile,
model profile, native library, installed sources, case, instruction, inputs,
effective tools, sampling, seed and command. Missing observed evidence is a
configuration mismatch. The runner halts the block.

Before the first counted trial, the runner writes
`<state-dir>/<block_id>/design-freeze.json`. The file holds the canonical
`design_sha256`, the freeze time and any dated exception. The digest covers the
block schedule and excludes `working_directory` and `proof_exception`. A later
run with a different digest halts before it starts a slot. A runner state with
started slots and no freeze file fails unless the plan supplies a dated
`proof_exception`.

## Statistics for each arm

`report` gives each arm of each block one row. A row holds:

- The count of each state, and the valid and invalid counts.
- Fixed-sample passes: valid passes of all planned trials.
- Valid-only passes: valid passes of the valid trials.
- Two check rates: one over recorded and invalid public records, and one over
  valid trials. Legacy summary mode uses recorded summaries for the first rate.
- The resource measures for recorded and valid trials separately.
- A worker breakdown with every observation.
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
statement holds the two arm labels, the metric, the two values, the metric
direction, the unit, the aggregation, the population, the numerator and
denominator for a rate, and the missing count.

The Markdown output renders each statement from the JSON. It does not
recalculate the direction. The audit fails when a statement contradicts the arm
data or the record checks.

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
separate. The budget index gives no credit for a mechanism that did not act.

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
for an incomplete comparison. These conditions prevent a score:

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
measurement, missing mechanism telemetry or a mechanism that did not act
prevents automatic adoption. The top-level `automatic_rankings` list contains
only complete comparisons that meet the rules. It never joins two blocks by an
arm label.

## Scorecard entries

The scorecard exporter uses the same public record validation, validity rule,
check counts and measurement extraction as the reporting CLI. The exporter also
accepts a report JSON document to build scorecard entries from the reconciled
rows. The entries keep the sanitized fields and exclude host paths, prompts,
logs and device identifiers.

```bash
uv run --frozen python -m localpowers.scorecard export \
  --report-json "$REPORT_JSON" \
  --output-dir "$ENTRIES_DIR"
```

## Migration from schema version 1

The CLI still reads legacy E-04 and E-05 worker summaries. The output now uses
schema version 2. The migration changes the state names to the five states,
moves the missing record count to `started_without_record`, adds `incomplete`
and `invalid` totals, and adds the record, identity, comparison, statement,
mechanism, ranking and exception fields.

Consumers of schema version 1 must read the new state names and the new
`totals` keys. Legacy summary-only input reports a limitation because the CLI
did not verify public records.

A public record audit of a historical archive needs the extracted public
records, trial artifacts and frozen identity evidence. If the evidence is
absent, supply a dated `proof_exception` in the design plan or use legacy
summary mode with its limitation. A historical plan that puts more than one
case id in one lesson needs an approved comparison declaration with one
qualified task and one grading contract.

## Limits

The CLI validates the public record fields that the Satyrn Evals schema
defines. The native library and installed source digests use the local sidecar
`identity-evidence.json` until Satyrn Evals records them. The CLI does not
authenticate any artifact with a cryptographic signature.

The CLI reads one model and one host per comparison unless the design declares
separate blocks. It does not infer a missing plan from observed results. It
does not supply declared values for missing observed settings.

The CLI ranks no arm across blocks. It gives no causal claim, no significance
claim, and no claim outside the matched block.

The examples in the tests use small sample fixtures. The results of a live block
depend on the block that you supply.
