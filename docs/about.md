# What is Localpowers?

Localpowers exists to give small local models a dependable way to do
multi-step work. Small models fail in repeatable ways when a prose workflow
asks them to remember steps, follow rules, and keep context. Localpowers
tests which changes make the work reliable.

## The problem

The prior work measured a clear pattern. A small model can pass one step when
the step is small and when the next action is a fact in the tool result. A long
run multiplies the chance of a miss. Instructions in a skill or an agent rule
file do not give a reliable guarantee. Deterministic extensions help. The next
question is how far they can go.

## The goals

- Capture the prior art from the Mellum field work, the AI Dev Workshop
  extensions and sessions, and the AgentClinic work.
- Build a trusted baseline that shows how small models perform without help.
- Follow the escalation path from the Mellum work.
- Test whether deterministic extensions, Pax extensions, Pydantic AI Harness
  capabilities, and low-level ds4 mechanisms improve results.
- Prove when a mechanism does not help or is not needed.
- Keep Superpowers artifact formats and workflow so Localpowers can replace
  Superpowers later.

## The layers

Localpowers starts with the weakest intervention and adds strength only when
evidence supports it:

1. A bare small model and a trusted baseline.
2. Skills, agent rules, and context changes.
3. Deterministic Pi extension hooks and rewritten commands.
4. Pax extensions and Pydantic AI Harness workflows.
5. Low-level ds4 controls, including decode policy and snapshots.

## Relationship to Satyrn Evals

Localpowers uses Satyrn Evals for measurement. The gap analysis in the kickoff
brief lists the features that Satyrn Evals needs for this work. Each missing
feature becomes a small issue and a reviewed cycle in Satyrn Evals.

## Status

Localpowers is an early project. It does not yet provide a package or a
supported workflow.
