# Local setup paths and assumptions

This file records local paths and setup assumptions for Localpowers. Keep the
path values relative to the `~/projects/satyrn` root. Do not add a machine
absolute path to this file. Review every change for credentials, tokens, and
personal data.

## Local repositories and worktrees

The table lists the local paths that the current integration work uses. The
three integration worktrees are local only. Do not assume that a remote branch
exists.

| Role | Path from `~/projects/satyrn` | Branch and commit |
| --- | --- | --- |
| Localpowers | `localpowers` | `main`, current local repository |
| Satyrn Evals integration | `satyrn-evals/.worktrees/integration-agentclinic` | `integration/agentclinic-bonsai9b` at `67c9442` |
| Satyrn Agent integration | `satyrn-agent/.worktrees/integration-agentclinic` | `integration/agentclinic-bonsai9b` at `c24c392` |
| ds4-py integration | `ds4-py/.worktrees/integration-agentclinic` | `integration/agentclinic-bonsai9b` at `fb813a8` |
| AgentClinic workshop prototype | `satyrn-evals/.worktrees/agentclinic-workshop-case` | `prototype/agentclinic-workshop-case` at `30d7436` |
| Satyrn Agent harness spike | `satyrn-evals/.worktrees/agentclinic-satyrn-agent` | `experiment/agentclinic-satyrn-agent` at `fc89980` |
| Integration helper assets | `satyrn-evals/.worktrees/agentclinic-satyrn-agent-aux` | local helper worktree |
| Mellum prior work | `../pauleveritt/mellum-worker` | local checkout |
| Other Mellum snapshot | `mellum-source` | local snapshot |
| AgentClinic prior art | `../pauleveritt/agentclinic` | local checkout |
| AI Dev Workshop | `../jetbrains/ai-dev-workshop` | branches `dev` and `phase-4-run` |
| AI Dev Workshop evidence | `../jetbrains/ai-dev-workshop-mellum-evidence` | local evidence directory, about 17 GB |
| Superpowers | `../../PycharmProjects/superpowers` | local checkout |
| Pydantic AI | `../../PycharmProjects/pydantic-ai` | local checkout |
| Pydantic Deep Agents | `../../PycharmProjects/pydantic-deepagents` | local checkout |
| ACP SDK | `../../PycharmProjects/python-acp-sdk` | local checkout |

Other local paths:

- `satyrn-evals` main checkout: `satyrn-evals`
- `satyrn-agent` main checkout: `satyrn-agent`
- `ds4-py` main checkout: `ds4-py`
- Model artifact: `../../models/Ternary-Bonsai-2-9B-PQ2_0.gguf`

Before a trial or a port, run `git status` in the named checkout and confirm
the branch and commit. The integration worktree commits are local evidence of
the current stack. They can change during later cycles.

## AI Dev Workshop source correction

The repository does not use `main` or `phase4-main` branch names. Use these
branches:

- `dev` is the default workshop branch. It has the Phase 1 application and the
  `pi-extensions` directory.
- `phase-4-run` is the Phase 4 rehearsal branch. It has `pi-extension.md` and
  the Phase 4 extensions.

The current checkout of `../jetbrains/ai-dev-workshop` is on `satyrn-accept`.
Read an explicit branch with `git show` or create a separate worktree before
you copy material.

The 17 GB evidence directory is adjacent to the repository at
`../jetbrains/ai-dev-workshop-mellum-evidence`. It is not inside the Git
checkout. It holds 974 JSONL files that total about 2.8 GB, plus other proxy
and trial output. Keep this raw evidence outside Git. Use a manifest and
small selected samples in the repository.

The AI Dev Workshop code is the work of Paul Everitt, and he is with JetBrains.
Record that permission in the harvest record. The raw telemetry still stays
outside Git because of its size and because transcripts can contain private
data.

## Development environment assumptions

- Localpowers uses the Satyrn Evals development pattern: `devenv`, locked
  Python 3.14, `uv`, `prek`, Ruff, `ty`, pytest, and Zensical with the Satyrn
  theme.
- The pinned Pi version is `1.10.0`.
- The pinned llama.cpp source is `b9190` at commit
  `b64739ea393b3c9d07cc9907e0a611f707838051`.
- Nono is pinned at `0.16.0`.
- Do not install a second Python environment or a second hook runner.
- Enter `devenv shell` before project commands. Use `uv sync --frozen` and
  `uv run --frozen prek install` once.
- The Zensical theme, font files, logo override, and stylesheet come from
  Satyrn Evals.

## Model and agent assumptions

- Eval and development models follow
  [ADR 0001](docs/adr/0001-use-open-weight-models.md).
- The current small-model target is Ternary Bonsai 2 9B, model id
  `ternary-bonsai-2-9b`.
- The current model profile uses the `Ternary-Bonsai-2-9B-PQ2_0.gguf` artifact
  with SHA-256
  `7a89ab48f5038c704480f60781f9b8d4035351f5f6beb7d11fad80001fde23f9`.
- The model profile uses context window `20480`, maximum output tokens `4096`,
  seed `1`, temperature `0`, and top_p `1`.
- The host profile and model profile files are local run inputs. Do not commit
  them. Generate or select them with the Satyrn Evals integration worktree.
- The integration stack includes the Satyrn Agent `acp` entrypoint. The entry
  point launches Pax through the Satyrn extension with the incompatible
  `--minimal` flag removed.
- Localpowers uses Pax as its development agent. DeepSeek Flash
  (`deepseek:deepseek-flash`) is the implementer. Kimi K3.1 is the reviewer.
- The Satyrn Evals integration branch adds prompt sequences, model profiles,
  seeded agent environments, Darwin shell grants, and trace throughput and
  budget metrics. Read that branch before you start a new evaluation cycle.

## Raw evidence rule

The raw evidence directory stays local. Do not copy raw transcripts, full
prompts, or large trial output into Git. Track each selected piece with a hash
and a source note. Remove home paths, email addresses, credentials, and other
private data from any committed excerpt.
