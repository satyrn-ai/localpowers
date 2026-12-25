# Contributing

Read the [development process](docs/sdd.md) and all
[architecture decision records](docs/adr/README.md) before you start work.
Coding agents must also read the [agent instructions](AGENTS.md).

## Why devenv

Localpowers uses the same pinned development setup as Satyrn Evals. It needs
Python 3.14, uv, prek, Ruff, ty, and Zensical. [devenv](https://devenv.sh/)
declares the full environment in versioned files, so every contributor gets
the same setup.

## Human setup

Install [Nix](https://nixos.org/download/) and
[devenv](https://devenv.sh/getting-started/). Windows users must use WSL2 and
run the development commands in the WSL2 environment.

Install [Git](https://git-scm.com/downloads/) and the
[GitHub CLI](https://cli.github.com/). Run `gh auth login` to authenticate. The
PR review loop uses the GitHub CLI.

Enter the devenv shell, synchronize the locked dependencies, and install the
Git hooks:

```bash
devenv shell
uv sync --frozen
uv run --frozen prek install
```

Read the [development environment rules](AGENTS.md#development-environment)
for the pinned interpreter and lock files. Read the
[quality gate](AGENTS.md#quality-gate) for the gate commands. Read the
[documentation site rules](AGENTS.md#documentation-site) for the site build
commands.

## Coding-agent setup

Localpowers uses Pax as its development agent. DeepSeek Flash
(`deepseek:deepseek-flash`) is the implementer. Kimi K3.1 is the reviewer. Use
only models permitted by the
[open-weight model policy](docs/adr/0001-use-open-weight-models.md).

Install Superpowers in the agent environment. Superpowers supplies the
brainstorm, spec, plan, and implement workflow.

Install the upstream skills in your user skill directory:

```bash
npx skills add AminBlg/SimpleEnglish --global --agent pi --skill simple-english --yes
npx skills add rochecompaan/patchmill --global --agent pi --skill pr-review-loop --yes
```

`simple-english` supplies the documentation language skill. `pr-review-loop`
supplies fresh review before human review and after changes to a reviewed pull
request. Do not copy these skills into this repository.

The project-local
[Testing Value Gate](.agents/skills/testing-value-gate/SKILL.md) needs no
install.

## Contributor workflow

Follow the [feature-cycle workflow](docs/sdd.md#feature-cycle-workflow) for
brainstorming, specs, user documentation, plans, implementation, checks, and
the PR review loop. Use one GitHub issue and one branch or Git worktree for each
cycle. Link the pull request to the issue with `Closes #N`.

If you change the Python dependencies in `pyproject.toml`, run
`devenv shell -- uv lock`.

## Policies

### AI-assisted contributions

AI use is permitted. Review all generated changes. You must understand them and
take responsibility for their correctness and maintenance. Do not submit work
that you cannot explain.

This policy applies to code, documentation, tests, and review responses. Use
only models permitted by the
[open-weight model policy](docs/adr/0001-use-open-weight-models.md).

### Raw evidence

Do not commit raw telemetry, full prompts, large trial output, or private
session data. Keep the local evidence store outside Git and add a manifest or
a sanitized sample when a record needs evidence.

### Documentation language

Use ASD-STE100 Simplified Technical English, Issue 9, in Strict mode for
repository documents, GitHub issues, and pull requests. See the
[documentation language rules](AGENTS.md#documentation-language).
