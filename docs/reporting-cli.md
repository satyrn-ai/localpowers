# Evaluation reporting CLI

The evaluation reporting CLI compares a frozen trial schedule with the worker
summaries. It reports quality, resource use, and expensive failures together. It
is read-only. It reads summary files and design plans, and it writes no file.

The CLI uses the Python standard library only.

## Terms

A **design plan** is the frozen schedule. It holds one block and its planned
trials. The `slot` number identifies one planned trial.
The `arm` label identifies its configuration. Eight trials can share a label.

A **worker summary** is the file that one worker writes after its scheduled
trials. Each entry refers to one planned trial.

A **public record** is the authoritative result of one trial. A summary entry
links to its public record by a record path.

Use one **arm** for each configuration on the same case and grader.
A **lesson** asks a question about a comparison. The CLI can also read
the historical E-04 cell labels in the `arm` field. The **variant** is `C` for the control and `T` for the
treatment.

## Command

Set `DESIGN` and `RUN_ROOT` to the input paths. Run these commands from the repository root.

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

`--run-root` accepts a directory that holds `worker-*/counted-summary.json`, a
directory that holds one `counted-summary.json`, or one summary file.

`--format` is `json` or `markdown`. The default is `json`.

The JSON output includes a `schema_version` field. The Markdown output is
generated from the JSON document. Use the JSON for the full list of measurements.

### Exit codes

| Command | Exit code 0 | Exit code 1 |
| --- | --- | --- |
| `audit` | The reconciliation is clean. | One error finding exists, or an input cannot be read. |
| `report` | The CLI wrote the report. Check the findings. | An input cannot be read. |

A warning finding changes no exit code. The report states each finding in its
output.

## What the CLI reads

The CLI reads the design plans and the worker summaries. It does not read
public records, prompts, logs, or raw evidence.

A design plan holds `block_id` and `slots`. Each slot holds `slot`, `arm`, `run`,
and the group fields. The case id is the value after `--case` in the `run` list.

The E-04 plans and summaries hold `cell` in place of `lesson`. The CLI accepts
both schemas. It reads the group from `lesson` and uses `cell` when `lesson` is
absent. It reads the variant from `variant`, and it uses `arm` when that value
is `C` or `T`.

Plan files that share a `block_id` merge into one block. Each worker plan holds
one column of the schedule. A slot number that two plan slots share is an
error.

The output holds no host path, record path, prompt, or device identifier. A
record path gives only its run id, which is the name of its parent directory.

## States of a planned trial

The CLI matches a planned trial to a summary entry by block id and slot number.
Each planned trial has one state.

| State | Meaning |
| --- | --- |
| `recorded` | The summary holds this position and a record path. |
| `missing_record` | The summary holds this position and no record path. |
| `unstarted` | No summary entry holds this position. |

These states describe the available summaries. Check the runner logs to confirm
whether a trial started. Keep both states in the planned count.

A recorded trial is `valid` when its `mechanical_status` is `valid`. A valid
pass needs a valid trial and the outcome `passed`. An invalid trial earns no
valid pass, even when all its checks passed. It keeps its cost and its checks.

A measurement that the summary omits is `missing`. A measured zero is a value.
The CLI keeps these two results apart.

## Findings

An error finding makes `audit` fail. The audit reports an error when:

- The schedule is empty or a planned trial has no record.
- A design plan or a summary is not valid JSON, or has no usable `block_id` or
  `slots`.
- Two slots in one block share a slot number.
- Two summary entries claim one scheduled position.
- One run id appears in two records.
- A summary names a block or a slot that the design does not declare.
- The worker that holds a summary differs from the worker in the design.
- A case, an arm, or a group field differs from the design for one position.
- A valid trial claims a pass without a complete set of successful checks.
- A comparison label identifies more than one case or group in the same block.
- A check count is invalid or a recorded trial has no known validity.

A warning finding changes no exit code. The CLI warns when:

- A design slot has no case id.
- An invalid trial has the outcome `passed`.
- A recorded trial lacks a measurement that the report needs.

A suppressed budget index is not a finding. Its own row gives the status and
the reason.

## Statistics for each arm

`report` gives each arm of each block one row. A row holds:

- The count of each state, and the valid and invalid counts.
- Fixed-sample passes: valid passes of all planned trials.
- Valid-only passes: valid passes of the valid trials.
- Two check rates: one over all recorded trials and one over valid trials.

Each rate states its numerator, its denominator, the population, the unit, the
missing count, the aggregation, and the metric direction. Each resource measure
states the median, the total, the minimum, the maximum, the coverage, and the
total for invalid trials. The measures are input tokens, output tokens, total tokens,
turns, tool calls, failed tool calls, completion follow-ups, compactions, and
trial seconds.

The CLI reports no tail percentile. Eight trials cannot support that claim.

For each resource, read the median and the largest failed trial together.
The latter includes invalid trials. The total per valid pass includes the
resources that all recorded trials used. This ratio is unavailable without
a valid pass or a complete set of measurements. Check the planned count
before you compare costs.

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
- The treatment index at weights 0.25, 0.50, and 0.75.

Use the index only after a successful audit. The report suppresses the
index for an incomplete comparison. The following conditions prevent a score.

- The pair has no `C` and `T` variant, as in E-04 (`no_pair`).
- The control and treatment planned counts differ (`unmatched_sample`).
- A planned trial in the pair is `unstarted` or `missing_record`
  (`incomplete_sample`).
- A planned trial lacks a needed measurement (`missing_measurement`).
- A control total is zero (`zero_denominator`).

A planned trial with no lesson and no cell joins the `ungrouped` lesson. The
report gives that lesson an index row, so no trial is silently absent.

The report shows a **tradeoff** when the index is below 100 at weight 0.25 and
above 100 at weight 0.75, or the reverse. A tradeoff makes no single direction
claim.

## Limits

The CLI does not open a public record. It trusts the summary fields and
reconciles them with the design plan.

The CLI reads plans and counted summaries only. It does not read seeds, weight
hashes, model profiles, host profiles, or frozen design digests. Those checks
belong to a later slice.

The CLI ranks no arm across blocks. It gives no causal claim, no significance
claim, and no claim outside the matched block.

The examples in the tests use small sample fixtures. The results of a live block
depend on the block that you supply.
