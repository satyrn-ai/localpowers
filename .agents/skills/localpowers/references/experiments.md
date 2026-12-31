# Experiments and evidence

Load this before you run a counted trial, write a results record, or state a measured
number. `docs/sdd.md` is the authority; this file states the parts that are easiest to get
wrong under pressure.

## Preregister before the first counted trial

Record the arms, run count, measurements and decision rule in a frozen preregistration,
`docs/research/YYYY-MM-DD-<topic>-preregistration.md`, before the first slot runs. Freeze
it again after any repair that changes what the run measures, and say which frozen version
a result belongs to.

No optional stopping. Fix the sample size before the first counted trial. Do not stop on an
interim result, add a slot, replace a slot, or change the order. If a cost cap or host stop
prevents the remaining slots, report the block as incomplete and keep the started records.

## Keep denominators honest

- Report quality for all planned trials and for valid trials: fixed-sample passes,
  valid-only passes, check fractions for both, per-check outcomes, invalid causes, missing
  records and unstarted trials.
- An invalid slot stays in the planned denominator. Say so plainly.
- Keep an unobserved check separate from a failed check. A missing measurement is missing;
  a measured zero is a value.
- Count a regression only when the same check passed earlier and failed later on comparable
  evidence.
- Separate skipped features from attempted failures, and prompt entry from successful prompt
  end and final grader checks.

## Report resources without flattering them

Use total tokens and model turns as the primary resource measures for the same model and
tokenizer; define the turn counter for both frontends and report both values even when they
correlate. Use elapsed time as a secondary measure across hosts. State median, total,
maximum and coverage, and include the cost of invalid trials and the largest failure
contributors. At eight trials show ordered values or the range; do not make tail percentile
claims with a small sample.

A faster failed trial cannot earn an efficiency verdict. Report total resources across all
attempts per valid pass, and report that ratio as undefined when there are zero passes. Keep
initialisation, idle time, billing and parallel campaign elapsed time separate from summed
trial seconds. Report peak context occupancy separately from cumulative tokens, and keep
truncation, overflow, timeouts and context loss visible as reliability outcomes.

The optional budget index in `docs/sdd.md` needs preregistered weights, quality tolerance,
minimum resource benefit and failure limits. Suppress it for missing data or zero
denominators. Do not reward missing work.

## Regrades

A regrade stays separate from the original scores, keeps the original public record,
original validity and original costs, and is never counted as a new trial.

## When one observation justifies a general lesson

Apply the [evidence admission threshold](../../../../docs/glossary.md#evidence-admission-threshold)
before a retrospective signal becomes a lesson or a new default. Record independent affected
trials by worker and condition, opportunity counts, false positives and missing
opportunities. Do not pool hosts. Require two affected trials on different seeds or workers,
or a reproducible software mechanism plus a fresh affected trial. The threshold sets
priority only: a fresh comparison must confirm the proposed default. If the control never
shows the behaviour, report insufficient evidence.

## What a trial record must carry

Dataset or suite name, version, source and licence; model, provider, worker revision,
prompts and relevant configuration; harness and grader revisions; run count and seeds;
baseline, arms, metrics and decision rule; links to raw artifacts and their retention
location; cost and latency when they affect the decision. A change to a shared dependency
gives the stack a new identity and needs a new block: never compare across identities
without saying so.
