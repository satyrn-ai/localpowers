# Glossary

This file defines project-specific or potentially ambiguous terms used across
Localpowers documentation.

The [Satyrn Evals glossary](https://github.com/satyrn-ai/satyrn-evals/blob/main/docs/glossary.md)
defines case, case id, manifest, host profile, model profile, fixture proof,
prompt sequence, public record, and run capture metrics. Localpowers links to
those definitions and does not copy them.

## Acceptance check

A public test that a case declares to decide if a task workspace satisfies its
public contract. The hidden grader remains the final authority for a trial.

Related: [completion gate](#completion-gate), [false completion](#false-completion).

## Arm

A configuration under comparison on the same case and grader. The
[Satyrn Evals glossary](https://github.com/satyrn-ai/satyrn-evals/blob/main/docs/glossary.md)
owns the shared definition.

Related: [CLI arm label](#cli-arm-label), [preregistration](#preregistration).

## Baseline

A comparison point from an earlier run or fixture. Related:
[no-help model baseline](#no-help-model-baseline),
[known-good baseline](#known-good-baseline),
[known-broken baseline](#known-broken-baseline).

## Block

A fixed schedule and decision rule. Keep the runner key `block_id` for
compatibility.

Related: [campaign](#campaign), [planned trial](#planned-trial).

## Budget index

An optional resource score for one treatment against its control in a complete
matched sample. It uses total tokens per planned trial and total model turns
per planned trial, has no monetary unit, and stays outside quality and cost
limits.

Related: [control](#control), [treatment](#treatment), [reporting CLI](reporting-cli.md).

## Bundle

A set of changes that combines several remedies. Test a bundle with fresh
controls and a separate identity.

Related: [remedy](#remedy).

## Campaign

A group of blocks under one cost approval.

Related: [block](#block).

## Case

One task with its workspace, prompts, checks, and grader. The
[Satyrn Evals glossary](https://github.com/satyrn-ai/satyrn-evals/blob/main/docs/glossary.md)
owns the definition.

Related: [case manifest](#case-manifest), [trial](#trial).

## Case manifest

The approved list of cases with their hashes and metadata. The
[Satyrn Evals glossary](https://github.com/satyrn-ai/satyrn-evals/blob/main/docs/glossary.md)
owns the manifest definition.

Related: [case](#case), [evidence manifest](#evidence-manifest).

## Cell

One combination of factors in a block.

Related: [pair](#pair), [block](#block).

## CLI arm label

The `--arm` value is metadata for an arm. It cannot establish comparability.

Related: [arm](#arm), [effective configuration identity](#effective-configuration-identity).

## Command outcome

The separate observations of a tool result status and a program exit code. A
successful tool result can contain a nonzero program exit code.

Related: [intervention](#intervention), [public record](#public-record).

## Completion gate

The Satyrn Agent policy that rejects a final answer until the declared
acceptance check passes. It uses bounded retries and records accept, reject,
and exhaustion events.

Related: [acceptance check](#acceptance-check), [intervention](#intervention).

## Comparison

A design that links conditions or [experiments](#experiment) for a decision. Use
[control](#control) and [treatment](#treatment) terms only when a comparison
needs them.

## Configuration

A static selection of existing model, Pax, Agent, project, and tool settings. A
switch that starts a controller after a model action is an intervention, not
configuration. Do not use `config` as an alias in prose.

Related: [intervention](#intervention), [remedy](#remedy).

## Control

The reference condition in a comparison. A control can contain assistance.

Related: [treatment](#treatment), [comparison](#comparison).

## Cycle

One bounded research or development result. A cycle can change product
behavior, record a research verdict, or deliver an infrastructure outcome.

Related: [feature](#feature), [stage](#stage), [trial](#trial).

## Deterministic side

The part of a workflow that is code rather than model text. It performs
commands, stage changes, file checks, and other steps that do not need
judgment.

Related: [escalation path](#escalation-path).

## Effective configuration identity

A digest of the configuration that ran: arm, agent and model settings,
effective command and input digests, runtime settings, and registered
capabilities. It excludes host paths and the host profile hash.

Related: [arm](#arm), [trial](#trial).

## Escalation path

The ordered set of interventions from a bare model to stronger deterministic
controls. It starts with prompt and skill changes and ends with low-level
engine controls.

## Evidence admission threshold

A screening rule for a general lesson: two affected trials on different seeds
or workers, or a reproducible software mechanism plus a fresh affected trial.
It sets priority only, and a fresh comparison must confirm a proposed default.

Related: [pathology](#pathology), [remedy](#remedy), [trial](#trial).

## Evidence manifest

A JSON Lines list of retained files with `path`, `size`, and `sha256`. Keep raw
evidence outside Git.

Related: [raw evidence](#raw-evidence), [case manifest](#case-manifest).

## Experiment

One dataset evaluation. A [comparison](#comparison) can link several
evaluations through an explicit design.

## False completion

A trial whose [public record](#public-record) shows agent exit code 0 and one or
more failed hidden grader checks.

Related: [acceptance check](#acceptance-check), [valid trial](#valid-trial).

## Feature

A product increment, such as Add Complaint. New case editions use Feature in
place of Phase. Do not rename historical records.

Related: [cycle](#cycle), [stage](#stage).

## Fixture proof

The qualification check with a [known-good baseline](#known-good-baseline) and a
[known-broken baseline](#known-broken-baseline). The
[Satyrn Evals glossary](https://github.com/satyrn-ai/satyrn-evals/blob/main/docs/glossary.md)
owns the definition.

Related: [host qualification](#host-qualification).

## Harvest

The collection and indexing of prior work from Localpowers sources. A harvest
note records the source, the license or permission state, and the parts that
need a future port.

Related: [research and evidence rules](sdd.md#research-and-eval-evidence).

## Host qualification

The separate proof that a host meets a host profile and sandbox requirement. It
does not prove the model, case, or task result.

Related: [fixture proof](#fixture-proof), [smoke trial](#smoke-trial).

## Intervention

A deterministic guard action that changes or refuses an agent action, such as
a guard block or a timeout replacement.

Related: [trial](#trial).

## Known-broken baseline

A fixture implementation with a known fault that fails the expected check. Use
it with a [known-good baseline](#known-good-baseline) for
[fixture proof](#fixture-proof).

## Known-good baseline

A fixture implementation that passes the relevant checks. Use it for
[fixture proof](#fixture-proof).

## Localpowers

The workflow harness in this repository. It keeps Superpowers artifact formats
and workflow for small local models.

## Loop detector

A component that examines repeated actions and can send a reminder or stop
instruction. A reactive nudge is an intervention, not configuration, even when
a configuration switch enables it.

Related: [intervention](#intervention), [pathology](#pathology).

## No-help model baseline

The Localpowers starting measurement of a fixed small model with no added help.
Do not treat another case or stack as this baseline.

Related: [baseline](#baseline), [control](#control).

## Pair

Two conditions in a comparison, usually a control and a treatment.

Related: [control](#control), [treatment](#treatment), [block](#block).

## Passed

The outcome of a [valid trial](#valid-trial) when the hidden grader passes all
checks. An invalid trial earns no valid pass even when all checks pass.

Related: [false completion](#false-completion).

## Pathology

A failure shape in which a small model gets stuck, does the wrong thing, or
takes too long.

Related: [remedy](#remedy).

## Plain

The reference Easy condition without a Remedy. In a comparison, Plain is the
control, and `LPE Easy collection` stays a searchable alias.

Related: [remedy](#remedy), [control](#control).

## Planned trial

One entry in the schedule with a stable ID before execution. Keep `slot` as the
runner key for compatibility.

Related: [slot](#slot), [public record](#public-record).

## Port map

A table that assigns each part of a prior-art source to a Localpowers record,
a cycle, or a Satyrn Evals requirement.

Related: [harvest](#harvest).

## Preregistration

A written record of the arms, run count, measurements, and decision rule saved
before a decision-making eval run starts.

Related: [research and evidence rules](sdd.md#research-and-eval-evidence).

## Public record

The authoritative `result.json` for one trial. The
[Satyrn Evals glossary](https://github.com/satyrn-ai/satyrn-evals/blob/main/docs/glossary.md)
owns the definition, and `result record` and `trial record` are forbidden
aliases for `result.json`.

Related: [planned trial](#planned-trial), [valid trial](#valid-trial).

## Raw evidence

The original transcripts, prompts, trial output, and workspaces. Raw evidence
stays in a local store and does not go into Git.

Related: [evidence manifest](#evidence-manifest),
[research and evidence rules](sdd.md#research-and-eval-evidence).

## Registered capability

An agent runtime component that the agent installs for a trial, such as a
skill loader, a guardrail, or an extension capability.

Related: [effective configuration identity](#effective-configuration-identity),
[intervention](#intervention).

## Remedy

A candidate change for a measured problem. A bundle combines changes, and
Satyrn Agent `--remediations minimum` selects a different deterministic policy
that stays off for Easy.

Related: [plain](#plain), [pathology](#pathology).

## Retained evidence

The records, notes, and artifacts kept with an eval run so that another person
can inspect and trust the result.

## Skill

Instructions from a pinned skill set that an agent can load. A custom prompt
is not a skill execution.

Related: [arm](#arm), [stage](#stage).

## Slot

The runner key for one planned trial. Preserve it for runner compatibility.

Related: [planned trial](#planned-trial), [block](#block).

## Small model

A local model that fits on a developer workstation. Its limited context and
reasoning budget make workflow reliability a design problem.

## Smoke trial

A trial that exercises the live path outside the counted sample. Keep smoke
trials separate from planned trials in a counted block.

Related: [host qualification](#host-qualification), [trial](#trial).

## Stage

A workflow action, such as planning, implementation, verification, or review.

Related: [cycle](#cycle), [feature](#feature).

## Suite

A named group of related eval cases with their fixtures and checks.

Related: [case](#case).

## Treatment

The change under study in a comparison.

Related: [control](#control), [comparison](#comparison).

## Trial

One execution of one case with one configuration. A trial can have a
[public record](#public-record) or can be unstarted or missing a record.

Related: [planned trial](#planned-trial), [public record](#public-record).

## User documentation

The public pages in `docs/` that explain how to use Localpowers. A spec, plan,
research note, or ADR is not user documentation.

Related: [development process](sdd.md#user-documentation).

## Valid trial

A trial whose public record has mechanical status `valid`. An invalid trial
stays in the fixed denominator and keeps its checks and costs.

Related: [public record](#public-record), [trial](#trial).

## Worker

The execution resource assigned to a planned trial. Keep the worker identifier
separate from the physical device identity.

Related: [planned trial](#planned-trial).

## Wrap-up instruction

An added instruction that tells the model to stop tool use and give a final
answer near a limit.

Related: [intervention](#intervention), [trial](#trial).
