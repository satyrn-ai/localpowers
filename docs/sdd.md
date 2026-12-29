# Spec-driven development

This file defines how Localpowers plans, tracks, documents, and reviews work.
If this file disagrees with a spec or plan, this file governs. Use the
[glossary](glossary.md) for project-specific or potentially ambiguous terms.
Obey the documentation language rules in `AGENTS.md`
for every project document.

## Records and tracking

Each record has one purpose:

| Record | Purpose |
| --- | --- |
| Roadmap (`ROADMAP.md`) | Proposed development plan until the repository has GitHub issues and milestones |
| GitHub issues | Individual feature cycles, discussions, problem reports, or unscheduled ideas, when the user asks to file them |
| GitHub pull request | Implementation and review for one feature cycle |
| `docs/specs/` | Designs for product behavior and public contracts |
| User documentation in `docs/` | Public pages that explain how to use Localpowers |
| `docs/plans/` | Implementation plans for work that needs them |
| `docs/research/` | Investigations, screens, harvest notes, and verdicts |
| [Architecture decision records](adr/README.md) | Durable cross-cycle decisions |
| [Glossary](glossary.md) | Project-specific or potentially ambiguous terms |

Link each feature-cycle pull request to its GitHub issue with `Closes #N`.
Link supporting specs, user documentation, plans, research, and ADRs from the
issue or pull request. When the repository has a GitHub remote, move roadmap
tracking to GitHub Milestones and use the root roadmap as a proposed plan only.

## Deferred issue filing

Do not create GitHub issues until the user asks. Record proposed cycles,
findings, and follow-ups in the Localpowers research record or plan. Keep the
proposed title, problem, required result, and related records there. File the
issues later when the user requests it.

## Roadmap and feature cycles

The roadmap (`ROADMAP.md`) groups related feature cycles. Do not treat it as a
schedule or add a due date unless a release needs one.

A feature cycle is one GitHub issue that delivers one bounded result. The
result can be a product change, research verdict, infrastructure change, or
housekeeping outcome. One cycle must fit one reviewable pull request.

Standalone GitHub issues without a milestone are permitted for unscheduled
ideas or one-off work that does not need a group.

Use native GitHub state instead of custom status labels:

- An open issue without a linked pull request is proposed work.
- An open issue with a linked pull request is work in flight.
- Merging a pull request with `Closes #N` closes the issue and the cycle.
- Close a GitHub milestone when all its issues close.

Do not duplicate GitHub issue or milestone state in repository files.

## Feature-cycle workflow

Every feature cycle uses the
[Superpowers](https://github.com/obra/superpowers) brainstorm, spec, plan, and
implement workflow:

1. Brainstorm at a level that matches the work. Retrieve existing decisions
   and evidence. Get human approval before implementation.
2. Write a spec when product behavior or a public contract changes. Put it in
   `docs/specs/YYYY-MM-DD-<topic>-design.md`. Write an ADR for a durable
   decision that affects several cycles. Put it in
   `docs/adr/NNNN-short-title.md`. Do not create an ADR for a correction to a
   proposal that is under review.
3. Write or draft the user documentation from the spec. Put it in `docs/` and
   add it to `nav` in `zensical.toml`. When the cycle changes no user-facing
   behavior, record that fact in the spec or the issue.
4. Write a plan when the work has dependent steps, substantial risk, external
   effects, or an uncertain implementation path. Put it in
   `docs/plans/YYYY-MM-DD-<topic>.md`. The plan includes the user documentation
   work.
5. Implement one bounded cycle, apply the
   Testing Value Gate (`.agents/skills/testing-value-gate/SKILL.md`), and
   update the user documentation to match the result.
6. Review the result, the user documentation, and the evidence before cycle
   closure. Before human review, use the
   [PR review loop](https://github.com/rochecompaan/pi-config/tree/main/skills/pr-review-loop).
   Use it again after pushing changes to a reviewed pull request. Record every
   finding and its outcome in the pull request description.

Small housekeeping work needs no spec or plan. It still needs proportionate
brainstorming, human approval before implementation, and review. The GitHub
issue and pull request can carry its record. If the work changes user-facing
behavior, it also needs the user documentation step.

## User documentation

User documentation is the public material in `docs/` that explains how to use
Localpowers. It is not a spec, plan, research note, or ADR.

Write or draft the user documentation after the spec and before the plan. Use
the spec to state the behavior the user will see. The draft makes the proposed
behavior concrete before the plan divides it into tasks.

After implementation, update the user documentation to match the result. Make
sure that every new public page is in `nav` in `zensical.toml` and that the
strict site build passes.

When a cycle changes no user-facing behavior, record that fact in the spec, the
plan, or the GitHub issue. Do not write a placeholder page.

Related: [user documentation in each feature cycle](adr/0002-user-documentation-in-each-cycle.md).

## Research and eval evidence

Store research notes and verdicts in
`docs/research/YYYY-MM-DD-<topic>.md`. Store harvest notes in the same
directory. Link them from the relevant GitHub issue, pull request, spec, plan,
or ADR. If research finds promising unscheduled work, record it in the
research note. File a GitHub issue later when the user asks.

An exploratory screen needs a short research note. Record the inputs, what the
run showed, and the run count. It needs no spec, plan, or preregistration. Do
not use an exploratory screen for a comparative claim or product decision.

A run that decides a product change or comparative claim needs preregistration
before the run starts. Record the arms, run count, measurements, and decision
rule. Do not change these values afterward to get a preferred result.

Use the terms in the [glossary](glossary.md). Write learner text with case,
trial, Plain, Remedy, and passed. Introduce control only when a comparison
needs it. A public record is the authoritative `result.json` for one trial. Do
not use `result record` or `trial record` when you mean `result.json`.

Include these items in each applicable eval record:

- Dataset or suite name, version, source, and license.
- Model, provider, worker revision, prompts, and relevant configuration.
- Harness and grader revisions.
- Run count, seeds when applicable, and environment.
- Baseline, comparison arms, metrics, and decision rule.
- Links to raw run artifacts and their retention location.
- Cost and latency when they affect the decision.

Report the following for every comparison:

- Quality for all planned trials and for valid trials. Show fixed-sample and
  valid-only passes, check fractions, per-check outcomes, earlier regressions,
  invalid causes, missing records, and unstarted trials. Keep an unobserved
  check separate from a failed check.
- Resources for all recorded trials and for valid trials. State the median,
  total, maximum, and coverage. Include the cost of invalid trials and the
  largest failure contributors. At eight trials, show ordered values or the
  range. Do not make precise tail percentile claims with a small sample.
- Typical behavior and expensive failures together. A table with only medians
  is incomplete. A faster failed trial cannot earn an efficiency verdict.
- Total resources across all attempts per valid pass. When there are zero
  passes, report this ratio as undefined. Report the actual total expenditure.
  Keep initialization, idle time, billing, and parallel campaign elapsed time
  separate from summed trial seconds.
- Peak context occupancy separately from cumulative tokens. Keep truncation,
  overflow, timeouts, and context loss visible as reliability outcomes.
- A missing measurement as missing. A measured zero is a value. Keep these two
  results apart. Omit or mark unavailable measures that the evidence cannot
  supply.

Use total tokens and model turns as the primary resource measures for the same
model and tokenizer. Define the turn counter for both frontends. Distinguish
model turns, requests, and prompt boundaries. Report both values even when
they correlate. Use elapsed time as a secondary measure for comparisons across
hosts. Treat an explicit latency goal, wall timeout, or dollar cap as binding.

An optional budget index compares resource use for a complete matched sample.
Let T be total tokens per planned trial and R be total model turns per planned
trial. Use all trials, including invalid trials. Require complete measurements
and positive control values.

```text
control = 100
treatment = 100 × (w × T_treatment / T_control + (1 − w) × R_treatment / R_control)
```

Lower values mean less resource use. Start with equal weights for exploration
only. Report the two components, their correlation, and sensitivity to weights
of 0.25, 0.50, and 0.75. If the conclusion changes, report a tradeoff. Suppress
the index for missing data, zero denominators, or incompatible metrics. Do not
reward missing work. Keep quality, invalid rate, context safety, and cost
limits outside the index. Preregister the weights, quality tolerance, minimum
resource benefit, and failure limits before a deciding comparison. Retain the
original decision rule.

Do not use optional stopping. Fix the sample size before the first counted
trial. Do not stop on an interim result, add slots, replace a slot, or change
the order. If a cost cap or host stop prevents remaining slots, report the
block as incomplete and keep the started records. A regrade stays separate
from the original scores. A regrade keeps the original public record, original
validity, and original costs. Do not count a regrade as a new trial.

Use the [evidence admission threshold](glossary.md#evidence-admission-threshold)
before a retrospective signal justifies a general lesson or a new default.
Record independent affected trials by worker and condition, opportunity counts,
false positives, and missing opportunities. Do not pool hosts. Count a trial
once for incidence when a call repeats inside that trial. Require two affected
trials on different seeds or workers, or a reproducible software mechanism plus
a fresh affected trial. The threshold sets priority only. A fresh comparison
must confirm a proposed default. If the control never shows the behavior,
report insufficient evidence.

Classify a candidate by what it changes. A static selection of existing model,
Pax, Agent, project, and tool settings is
[configuration](glossary.md#configuration) in Easy. A switch that starts a
controller after a model action is an [intervention](glossary.md#intervention)
in Medium. A broken environment or a misleading measurement belongs to the
infrastructure owner. One observed problem can lead to work in more than one
category.

Before you add suites or transcripts, make sure that the dataset license
permits redistribution. Review the sensitive-content requirements too. Raw Pi
telemetry and large evidence directories stay in the local evidence store and
do not go into Git.

## Glossary maintenance

Keep [the glossary](glossary.md) as the single reader-facing glossary for
project-specific or potentially ambiguous terms. Keep each definition to one
or two sentences. Link other glossary terms inside a definition, and list
forbidden aliases when that prevents confusion. Link the
[Satyrn Evals glossary](https://github.com/satyrn-ai/satyrn-evals/blob/main/docs/glossary.md)
for shared evaluation terms instead of copying their definitions. Surface
conflicts with existing definitions, compare terms against current code and
records, and update the glossary as soon as a term is resolved. Do not put
specs, plans, or implementation details in the glossary.

## Archive behavior

Give each plan a `- Status: active` line at creation. Keep the plan in
`docs/plans/` during implementation. When implementation is completed for the
cycle pull request, change the plan status to `closed` or `superseded`. Add a
short `## Result` section and move the plan to `docs/plans/archive/`. If review
changes the cycle before merge, update the `## Result` section in place
instead of appending a commit log. Keep research and ADRs in their normal
locations.

Update every link that points to a moved file. Make sure that the relative
links inside it still resolve.

## Close a feature cycle

At branch completion, use the Superpowers `finishing-a-development-branch`
skill. Link the cycle pull request to its GitHub issue with `Closes #N` so
merge closes the cycle automatically.

Before you merge the pull request:

1. Include `Closes #N` and links to supporting evidence in the pull request
   description.
2. Update the user documentation, the process records, and the glossary terms
   introduced by the cycle.
3. Write or update the plan `## Result` and move the completed plan to
   `docs/plans/archive/` when a plan exists.
4. Make sure that every claim has supporting evidence.
5. Apply the
   Testing Value Gate (`.agents/skills/testing-value-gate/SKILL.md`) and do
   the project checks that apply to the change.

Close the GitHub milestone when all its issues close. Cycle closure does not
publish a package or prove release readiness. A release cycle must define and
finish its own publication checks.

## Process retrospective

Hold a process retrospective after the first three closed cycles. Review
milestone accuracy, cycle size, document usefulness, evidence links, and
process overhead. Record decisions and adjust the process through a reviewed
change.
