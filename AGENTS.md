# Localpowers agent notes

This file is the agent instruction index. Read the [SDD rules](docs/sdd.md)
before you change a spec, plan, or roadmap. Read the
[kickoff brief](KICKOFF.md), [paths and assumptions](PATHS.md), and
[roadmap](ROADMAP.md) before you start work.

## Project records

- [Kickoff brief](KICKOFF.md): bootstrap decisions, harvest inputs, and gap
  analysis.
- [Paths and assumptions](PATHS.md): local worktree paths and setup values
  relative to the `~/projects/satyrn` root.
- [Roadmap](ROADMAP.md): proposed development plan until GitHub issues and
  milestones exist.
- [SDD rules](docs/sdd.md): feature cycles, evidence, glossary rules, and
  closure.
- [Glossary](docs/glossary.md): project-specific or potentially ambiguous terms.
- [Architecture decision records](docs/adr/README.md): durable cross-cycle
  decisions.
- [Contribution guide](CONTRIBUTING.md): tool setup and AI-use policy.
- [Open-weight model policy](docs/adr/0001-use-open-weight-models.md): model
  limits for development, eval, and review.

Keep each record within its stated purpose. Do not copy project state into
several records. Link the related records instead.

## Skills

Load [Localpowers](.agents/skills/localpowers/SKILL.md) before you change anything in this
repository, including a one-line fix. It carries the feature-cycle workflow, the
preregistration and evidence rules that decide a measured claim, the raw-evidence rule that
keeps trial output out of Git, the devenv plus uv setup and prek gate, and the model pairing
under ADR 0001.

- [Experiments](.agents/skills/localpowers/references/experiments.md) — preregistration,
  denominators, resource measures, invalid slots and the evidence admission threshold.
- [Records](.agents/skills/localpowers/references/records.md) — which file a spec, plan,
  research note, lesson or public page belongs in.
- [Checks](.agents/skills/localpowers/references/checks.md) — each gate, what it catches and
  the dependency-refresh command.
- [Model policy](.agents/skills/localpowers/references/model-policy.md) — name the weights
  behind a route, and how to check them.
- [Gotchas](.agents/skills/localpowers/references/gotchas.md) — failures that do not announce
  themselves.

The 🪐 marker in your harness means the project skill loaded and your agent is working with
this repository as intended. No marker means it did not load: check before you trust the work.
Do not add other skills to this repository. Contributor skills install into your own skill
directory. The [Testing Value Gate](.agents/skills/testing-value-gate/SKILL.md) carries no
marker; it is a separate gate, not the project skill.

## Operating rules

- Obey the workflow in the [SDD rules](docs/sdd.md) with
  [Superpowers](https://github.com/obra/superpowers). Use the
  [PR review loop](https://github.com/rochecompaan/patchmill/tree/main/skills/pr-review-loop)
  before human review and after changes to a reviewed pull request.
- Write or draft user documentation between the spec and the plan in each
  cycle, then update it after implementation. Do not move from the spec to the
  plan without it.
- Do not create GitHub issues until the user asks. Record proposed cycles,
  findings, and follow-ups in the local report or research record. File them
  later when the user requests it.
- When an upstream ticket cites Localpowers or a local change, link the public
  Localpowers record and the pushed upstream branch and commit. Do not use a
  local-only hash or branch as the only source.
- Use Pax as the development agent. DeepSeek Flash
  (`deepseek:deepseek-flash`) is the implementer. Kimi K3.1 is the reviewer.
- Use only models permitted by the
  [open-weight model ADR](docs/adr/0001-use-open-weight-models.md).
- Use the project-local
  [Testing Value Gate](.agents/skills/testing-value-gate/SKILL.md) before you
  add an automated test or choose direct verification.
- Keep raw telemetry, full prompts, and large trial output outside Git. Use
  the local evidence rule in [PATHS.md](PATHS.md). Keep personal, network and credential detail out
  of every record.
- Do not push without user approval.

## Development environment

Install [devenv](https://devenv.sh/getting-started/) before you install project tooling,
enter the shell before you run a project command, and synchronize the locked dependencies.

```bash
devenv shell
uv sync --frozen
uv run --frozen prek install   # once
```

`devenv.lock` pins the Nix inputs and the Python 3.14 interpreter; `uv.lock` pins the Python
tools, and `UV_PYTHON_DOWNLOADS=never` stops uv downloading another interpreter. Do not
install a second hook runner or a second Python environment.

## Documentation site

The public site is built with Zensical from `docs/`, configured in `zensical.toml`, with the
copied theme in `docs/stylesheets/`, `docs/assets/` and `overrides/`.

Zensical publishes every Markdown file in `docs/` as a public page. Internal material stays
outside `docs/` or in `exclude_docs`. Add each public page to `nav` in `zensical.toml`.
Review every new record for credentials, tokens, host paths and personal data before merge:
a published page cannot be unsent.

[Checks](.agents/skills/localpowers/references/checks.md) gives the build and serve commands
and what each gate catches.

## Quality gate

Run the complete gate after a change and the unit tests after a Python change:

```bash
uv run --frozen prek run --all-files --show-diff-on-failure
uv run --frozen pytest
```

After a change to `docs/`, also run `uv run --frozen zensical build --strict --clean`. Add a
test only when it obeys the [Testing Value Gate](.agents/skills/testing-value-gate/SKILL.md).

## Documentation language

Use ASD-STE100 Simplified Technical English, Issue 9, in Strict mode for all
project documentation. This rule applies to repository documents, GitHub
issues, and pull requests.

Before you write or edit documentation, make sure that the upstream
[`simple-english` skill](https://github.com/AminBlg/SimpleEnglish/tree/main/skills/simple-english)
is installed and available through your agent skill system. If the skill is
unavailable, ask the user to install it from that repository. Do not install,
copy, or vendor the skill without user consent.

Do not change code, identifiers, commands, file paths, quoted errors, or
verbatim evidence to satisfy language rules. No tool guarantees compliance or
certification. The [official ASD-STE100 standard](https://www.asd-ste100.org/)
supplies the approved dictionary.
