---
title: Contributing
---

# Contributing

Read the [development process](sdd.md) and all
[architecture decision records](adr/README.md) before you start work. Coding
agents must also read the repository instruction index in `AGENTS.md`.

## Setup

Localpowers uses the Satyrn Evals development setup. Install
[Nix](https://nixos.org/download/) and
[devenv](https://devenv.sh/getting-started/). Windows users must use WSL2.

Enter the devenv shell, synchronize the locked dependencies, and install the
Git hooks:

```bash
devenv shell
uv sync --frozen
uv run --frozen prek install
```

Read `AGENTS.md` for the pinned interpreter, quality gate, documentation site
rules, and raw evidence rule. Read the [development process](sdd.md) for the
feature-cycle workflow.

## Models and agents

Localpowers uses Pax as its development agent. DeepSeek Flash
(`deepseek:deepseek-flash`) is the implementer. Kimi K3.1 is the reviewer. Use
only models permitted by the
[open-weight model policy](adr/0001-use-open-weight-models.md).

Install Superpowers and the upstream `simple-english` and `pr-review-loop`
skills in the agent environment. Do not copy those skills into this
repository. The project-local Testing Value Gate
(`.agents/skills/testing-value-gate/SKILL.md`) needs no install.

## Policies

AI use is permitted. Review all generated changes. You must understand them
and take responsibility for their correctness and maintenance. Do not submit
work that you cannot explain.

Do not commit raw telemetry, full prompts, large trial output, or private
session data. Keep the local evidence store outside Git and add a manifest or
a sanitized sample when a record needs evidence.

Use ASD-STE100 Simplified Technical English, Issue 9, in Strict mode for
repository documents, GitHub issues, and pull requests.
