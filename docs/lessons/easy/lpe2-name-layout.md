# Name the layout

Point the model to the layout in the project spec so it creates files at the named paths.

- **Lesson:** LPE2
- **Status:** planned experiment; no Localpowers trial yet
- **Mechanism:** persuasion
- **Easy rule:** no extensions, guards, or workflow hooks

## Problem

A small model invents its own file layout and puts working code where the grader does not look.

## Eval case

AgentClinic Phase 2 or the home-page case with a named layout; plain control without extensions.

## Evidence

Mellum Worker E1: one appended line moved Easy from 0/3 to 2/3 and beat the six-guard worker on turns. Localpowers trial pending.

## Change

Append one agnostic line to the task: read the project spec or notes for the layout and create files at exactly those paths. Do not name a path or route in the line.

## Validation

Compare plain control and layout-line arm on the same case. Measure passes, out-of-layout files, turns, tool calls, tokens, and wall.

## Interpretation

The line points at the spec; it must not carry case answers. One screen is a lead, not a rate.

### Run it yourself

Run the planned comparison after the preregistration names the case hash,
model profile, and configuration identity. Keep raw evidence outside Git.
