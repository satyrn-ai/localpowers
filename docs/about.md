# What is Localpowers?

Localpowers is Superpowers for smaller models. The plan is for Localpowers to
be a drop-in replacement for Superpowers. It uses the same workflow, artifacts,
and structure, so you can switch between the two.

## The problem

Spec-driven development (SDD) is both a smart engineering practice and a way to
tell the agent how to please you. The agent sees the spec, the plan, the
acceptance tests, and the checks. SDD makes the work clear and the result easy
to review.

Superpowers works through skills and guidance. A larger model can follow that
guidance. A smaller model cannot follow it with enough reliability. You cannot
trust persuasion in a skills-based approach that hopes the model follows
guidance. A skill can ask the model to follow the workflow, but the model can
ignore it.

The prior work measured this pattern. A small model can pass one step when the
step is small and when the next action is a fact in the tool result. A long run
multiplies the chance of a miss. Instructions in a skill or an agent rule file
do not give a reliable guarantee. Deterministic extensions help. The next
question is how far they can go.

## What Localpowers changes

Localpowers takes the basic Superpowers workflow and moves its shape to the
deterministic side. The model does the judgment steps. Deterministic code does
the steps that do not need judgment. The code acts as guardrails that keep the
small model on track and make sure that the agent follows SDD.

The workflow stays the same: design, plan, implement, review, and finish. The
artifacts and structure stay the same. You can move a project between
Superpowers and Localpowers.

## The goals

- Capture the prior art from the Mellum field work, the AI Dev Workshop
  extensions and sessions, and the AgentClinic work.
- Build a trusted baseline that shows how small models perform without help.
- Follow the escalation path from the Mellum work.
- Test whether deterministic extensions, Pax extensions, Pydantic AI Harness
  capabilities, and low-level ds4 mechanisms improve results.
- Prove when a mechanism does not help or is not needed.
- Keep the Superpowers workflow, artifacts, and structure for a drop-in
  replacement. Make it possible to switch between Superpowers and Localpowers.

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

Localpowers is an early project. The bootstrap and the first harvest cycle are
complete. It does not yet provide a package or a supported workflow.
