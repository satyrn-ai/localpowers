# Glossary

This file defines project-specific or potentially ambiguous terms used across
Localpowers documentation.

## Acceptance check

A public test that a case declares to decide if a task workspace satisfies its
public contract. The hidden grader remains the final authority for a trial.

Related: [completion gate](#completion-gate), [false completion](#false-completion).

## Arm

A variant of an evaluation run that changes one factor, such as a skill, an
extension, or a workflow. All arms use the same case and grader.

Related: [preregistration](#preregistration), [suite](#suite).

## Baseline

A recorded run of a fixed small model with no added help. The baseline is the
comparison point for every later intervention.

Related: [evidence rules](sdd.md#research-and-eval-evidence).

## Completion gate

The Satyrn Agent policy that rejects a final answer until the declared
acceptance check passes. It uses bounded retries and records accept, reject,
and exhaustion events.

Related: [acceptance check](#acceptance-check), [intervention](#intervention).

## Cycle

One bounded research or development result. A cycle can change product
behavior, record a research verdict, or deliver an infrastructure outcome.

Related: [feature](#feature), [stage](#stage), [trial](#trial).

## Deterministic side

The part of a workflow that is code rather than model text. It performs
commands, stage changes, file checks, and other steps that do not need
judgment.

Related: [escalation path](#escalation-path).

## False completion

A trial where the agent ends with exit code 0 while the hidden grader finds
one or more failed checks.

Related: [acceptance check](#acceptance-check), [trial](#trial).

## Effective configuration identity

A digest of the configuration that ran: arm, agent and model settings,
effective command and input digests, runtime settings, and registered
capabilities. It excludes host paths and the host profile hash.

Related: [arm](#arm), [trial](#trial).

## Intervention

A deterministic guard action that changes or refuses an agent action, such as
a guard block or a timeout replacement.

Related: [trial](#trial).

## Escalation path

The ordered set of interventions from a bare model to stronger deterministic
controls. It starts with prompt and skill changes and ends with low-level
engine controls.

## Feature

A product increment, such as Add Complaint. New case editions use Feature in
place of Phase. Do not rename historical records.

Related: [cycle](#cycle), [stage](#stage).

## Harvest

The collection and indexing of prior work from Localpowers sources. A harvest
note records the source, the license or permission state, and the parts that
need a future port.

Related: [research and evidence rules](sdd.md#research-and-eval-evidence).

## Localpowers

The workflow harness in this repository. It keeps Superpowers artifact formats
and workflow for small local models.

## Pathology

A failure shape in which a small model gets stuck, does the wrong thing, or
takes too long.

## Port map

A table that assigns each part of a prior-art source to a Localpowers record,
a cycle, or a Satyrn Evals requirement.

Related: [harvest](#harvest).

## Preregistration

A written record of the arms, run count, measurements, and decision rule saved
before a decision-making eval run starts.

Related: [research and evidence rules](sdd.md#research-and-eval-evidence).

## Registered capability

An agent runtime component that the agent installs for a trial, such as a
skill loader, a guardrail, or an extension capability.

Related: [effective configuration identity](#effective-configuration-identity),
[intervention](#intervention).

## Raw evidence

The original transcripts, prompts, trial output, and workspaces. Raw evidence
stays in a local store and does not go into Git.

Related: [research and evidence rules](sdd.md#research-and-eval-evidence).

## Retained evidence

The records, notes, and artifacts kept with an eval run so that another person
can inspect and trust the result.

## Skill

Instructions from a pinned skill set that an agent can load. A custom prompt
is not a skill execution.

Related: [arm](#arm), [stage](#stage).

## Small model

A local model that fits on a developer workstation. Its limited context and
reasoning budget make workflow reliability a design problem.

## Stage

A workflow action, such as planning, implementation, verification, or review.

Related: [cycle](#cycle), [feature](#feature).

## Suite

A named group of related eval cases with their fixtures and checks.

Related: [arm](#arm).

## Trial

One recorded run of one [arm](#arm) on one case. A trial record names the
model, configuration, outputs, and metrics.

Related: [retained evidence](#retained-evidence).

## User documentation

The public pages in `docs/` that explain how to use Localpowers. A spec, plan,
research note, or ADR is not user documentation.

Related: [development process](sdd.md#user-documentation).
