# Glossary

This file defines project-specific or potentially ambiguous terms used across
Localpowers documentation.

## Baseline

A recorded run of a fixed small model with no added help. The baseline is the
comparison point for every later intervention.

Related: [evidence rules](sdd.md#research-and-eval-evidence).

## Deterministic side

The part of a workflow that is code rather than model text. It performs
commands, stage changes, file checks, and other steps that do not need
judgment.

Related: [escalation path](#escalation-path).

## Escalation path

The ordered set of interventions from a bare model to stronger deterministic
controls. It starts with prompt and skill changes and ends with low-level
engine controls.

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

## Preregistration

A written record of the arms, run count, measurements, and decision rule saved
before a decision-making eval run starts.

Related: [research and evidence rules](sdd.md#research-and-eval-evidence).

## Retained evidence

The records, notes, and artifacts kept with an eval run so that another person
can inspect and trust the result.

## Small model

A local model that fits on a developer workstation. Its limited context and
reasoning budget make workflow reliability a design problem.
