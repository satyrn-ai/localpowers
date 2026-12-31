---
name: localpowers
description: "Required for any work in the Localpowers repository. Covers the feature-cycle workflow from brainstorm to cycle closure, the preregistration and evidence rules that decide a measured claim, the raw-evidence rule that keeps trial output out of Git, the devenv plus uv setup and prek gate, the Zensical site build, the Pax implementer and reviewer pairing under ADR 0001, and the rule against publishing personal or host detail. Use whenever the task changes a roadmap row, spec, plan, research record, lesson page, Python package or check here."
---

# 🪐 Localpowers: how measured work happens here

Load this skill before you change anything in the repository. `AGENTS.md` is the
index and it wins when this skill and it differ. Read `KICKOFF.md`, `PATHS.md` and
`ROADMAP.md` before you start work, and `docs/sdd.md` before you change a spec, plan
or roadmap row.

Localpowers is a Superpowers-compatible Pax plugin that moves workflow
responsibilities into deterministic Python capabilities, developed through measured
experiments with small models. Almost every change here either builds the plugin or
records an experiment. The record rules are the discipline of this repository: they
are what makes a measurement believable after the stack changed under it.

## Start a cycle

1. Pick one roadmap row and make it one bounded result that fits one reviewable pull
   request. The roadmap is a proposed plan, not a schedule, and it carries no due date
   unless a release needs one.
2. Brainstorm at the size of the work and retrieve the decisions and evidence that
   already exist. Get human approval before implementation.
3. Write a spec when product behaviour or a public contract changes:
   `docs/specs/YYYY-MM-DD-<topic>-design.md`. Write an ADR only for a durable decision
   that affects several cycles, never for a correction to a proposal under review.
4. Draft the user documentation from the spec, before the plan, and add the page to
   `nav` in `zensical.toml`. When nothing user-facing changes, record that fact instead
   of writing a placeholder page.
5. Write a plan when steps depend on each other, risk is substantial, or the
   implementation path is uncertain: `docs/plans/YYYY-MM-DD-<topic>.md` with
   `- Status: active`.
6. Implement one bounded cycle, apply the Testing Value Gate
   (`.agents/skills/testing-value-gate/SKILL.md`), and update the documentation to match
   what actually happened.
7. Close it: `Closes #N` in the pull request, plan status `closed` or `superseded` with a
   `## Result`, moved to `docs/plans/archive/`, and every claim linked to evidence.

Do not create GitHub issues until the user asks. Record proposed cycles, findings and
follow-ups in a research record and file them later. Do not push without user approval.

## Before you measure anything

A run that decides a product change or a comparative claim needs its preregistration
frozen before the first counted trial: arms, run count, measurements and decision rule.
Do not change those values afterward to get a preferred result. An exploratory screen
needs only a short research note and may not carry a comparative claim.

[references/experiments.md](references/experiments.md) carries the reporting rules — valid
and all-record denominators, resource measures, invalid causes, missing measurements,
the evidence admission threshold, and what to do when a slot goes invalid mid-block.
Read it before you write a results record or state a number.

## Keep raw evidence out of Git

Do not commit raw telemetry, full prompts, large trial output or private session data.
Keep the evidence store outside the repository, name its location in `PATHS.md`, and add
a manifest or a sanitized sample when a record needs the evidence behind it.

## Keep personal and host detail out of records

Never publish account names or home paths, hostnames, private addresses, ports, keys or
credential material in a repository file, a pull request, an issue, a commit message or a
comment. `PATHS.md` keeps its paths relative to the `~/projects/satyrn` root and carries no
machine absolute path; keep it that way. Report a finding by its effect, not by the value
that exposes it: say "the worker refused `/proc/self`", not the host that refused it.
Your agent may volunteer your home path, hostname, model route or a key while answering an
unrelated question. Read every output before you paste or commit it.

## Models used here

Pax is the development agent. DeepSeek Flash (`deepseek:deepseek-flash`) implements and
Kimi K3.1 reviews, under [ADR 0001](../../../docs/adr/0001-use-open-weight-models.md). Name the
weights behind a route before you claim what produced a change: a route label is not a
model name. The experiment subject model in a trial record needs its weights, provider,
worker revision and configuration, because the trial claims are about that model.

[references/model-policy.md](references/model-policy.md) states how to name a model you ran
or wrote with, and how to check the weights behind your own route.

## Checks

Enter the devenv shell before any project command, then `uv sync --frozen` and
`uv run --frozen prek install` once. Run `uv run --frozen prek run --all-files
--show-diff-on-failure` after a change, `uv run --frozen pytest` for the unit tests, and
`uv run --frozen zensical build --strict --clean` after a change to `docs/`. Windows
contributors run these inside WSL2.

[references/checks.md](references/checks.md) names each gate and what it catches.

## Read next

| Task | File |
|---|---|
| Before a trial, a results record, or any measured number | [references/experiments.md](references/experiments.md) |
| Where a record goes: spec, plan, research, lesson, ADR, site page | [references/records.md](references/records.md) |
| Setup, gates, the site build, dependency changes | [references/checks.md](references/checks.md) |
| Choosing or naming a model, adding a commit trailer | [references/model-policy.md](references/model-policy.md) |
| Failures that do not announce themselves | [references/gotchas.md](references/gotchas.md) |
