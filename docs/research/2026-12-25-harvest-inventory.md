# Harvest inventory

Date: 2026-12-25

Cycle: LP.1 harvest inventory

This record is the index for the Localpowers harvest. It lists each source,
its revision or hash, its license or permission state, its evidence handling,
and its destination. The source notes hold the part-by-part port maps.

## Method

The harvest used read-only inspection of the local checkouts, worktrees, and
GitHub issues. It ran `git show` on the stated branches. It did not change a
source checkout or worktree. It did not push. It did not copy raw telemetry,
full prompts, or large trial output into Git. It recorded source commits,
directory counts, file hashes, and issue numbers.

## Source register

| Source | Path | Revision or hash | License or permission | Evidence handling | Harvest record |
| --- | --- | --- | --- | --- | --- |
| Mellum Worker | `../pauleveritt/mellum-worker` | `7d4576ec814335d333ce7acd38f1b10caf7726cb` on `docs/sft-tunes-easy-screen` | MIT, Copyright 2026 Paul Everitt | `runs/` 15 GB stays local. `evals/` 13 MB is prior art. | [Mellum Worker harvest](2026-12-25-mellum-worker-harvest.md) |
| Mellum snapshot | `mellum-source` | Linked worktree at detached HEAD `0e4a9b6859cbe447adbca537c5738f24a862d214`. Tree SHA-256 `ea99e258b23d6324d572a740fb36c909504c79ddb75cb829c08c0048271e11ec` | MIT (same source) | `runs/` 41 MB stays local. | [Mellum Worker harvest](2026-12-25-mellum-worker-harvest.md) |
| AI Dev Workshop | `../jetbrains/ai-dev-workshop` | `dev` `6364f8f06d38fa9ff89417d1e964917d0b3bf134`. `phase-4-run` `0442e265d1569cc96d93f1c6fbdbc0d7a955c567` | No `LICENSE` file. Permission: Paul Everitt, JetBrains. Case state: Satyrn Evals #63. | Raw evidence stays local. | [AI Dev Workshop harvest](2026-12-25-ai-dev-workshop-harvest.md) |
| AI Dev Workshop evidence | `../jetbrains/ai-dev-workshop-mellum-evidence` | JSONL manifest SHA-256 `2cf8c997e2d172b26d0226901bf0a43322c4e56074008941f97221d458f075f3` | Same permission. Raw data stays local. | 16,823,501,875 bytes. 800,739 files. 974 JSONL files. Local manifest in `raw-evidence/`. | [Evidence index](2026-12-25-ai-dev-workshop-evidence-index.md) |
| AgentClinic | `../pauleveritt/agentclinic` | `ac5de471d7eb90f331572e8f17586be4efc83f96` on `main` | MIT, Copyright 2026 Paul Everitt | `work/`, `.cache/`, `node_modules/`, and `results/` stay local. | [AgentClinic harvest](2026-12-25-agentclinic-harvest.md) |
| Superpowers | `../../PycharmProjects/superpowers` | `522986dabe61efd8bee711a6ffe30df679cf6195` on `main`, version `7.1.0` | MIT, Copyright 2025 Jesse Vincent | No raw telemetry. | [Superpowers harvest](2026-12-25-superpowers-harvest.md) |
| Pydantic AI | `../../PycharmProjects/pydantic-ai` | `971331e62e91fa75b4111652b5042691df94ca00` on `main` | MIT. Harness and Pax are MIT. | No raw telemetry. | [Pydantic and ACP harvest](2026-12-25-pydantic-acp-harvest.md) |
| Pydantic Deep Agents | `../../PycharmProjects/pydantic-deepagents` | `5c19bf2b5ca7c0679e3f78ed2cc5443e03b5ffb4` on `main`, version `0.2.21` | MIT | No raw telemetry. | [Pydantic and ACP harvest](2026-12-25-pydantic-acp-harvest.md) |
| ACP SDK | `../../PycharmProjects/python-acp-sdk` | `8cd8391e4e5031d734044d8120a89f988a62b54b` on `main`, version `0.10.1` | Apache 2.0 | No raw telemetry. | [Pydantic and ACP harvest](2026-12-25-pydantic-acp-harvest.md) |
| Tinypowers tickets | `satyrn-ai/satyrn-agent` #41 to #45, #54, #101 | Open on 2026-12-25 | GitHub issue text | Do not copy the secret gist or prompts. | [Tinypowers harvest](2026-12-25-tinypowers-harvest.md) |
| Satyrn Evals and worktrees | `satyrn-evals` and `.worktrees/` | Checkout `414ed8f01613d3bdf4c03010648cebc4da515748`. Integration `67c9442`. Prototype `30d7436`. Spike `fc89980` | MIT, Copyright 2026 Satyrn AI | Worktrees stay local. Do not push. | [Satyrn Evals gap harvest](2026-12-25-satyrn-evals-gap-harvest.md) |
| Satyrn Agent and worktree | `satyrn-agent` and `.worktrees/` | `main` `642693dc2a03264b3ef9aa77106149c20d18fe06`. Integration `c24c392` | MIT, Copyright 2026 Satyrn AI | Worktrees stay local. Do not push. | [Satyrn Evals gap harvest](2026-12-25-satyrn-evals-gap-harvest.md) |
| ds4-py and worktree | `ds4-py` and `.worktrees/` | `main` `fae3980952a6f0c02dc6621fab991fbf1967f888`. Integration `fb813a8` | No project license file. Two fixture license files under `tests/fixtures/ds4-headers/`. Origin `github.com/rochecompaan/ds4-py`. | Worktrees stay local. Do not redistribute. | [Satyrn Evals gap harvest](2026-12-25-satyrn-evals-gap-harvest.md) |

## License and permission notes

- The AI Dev Workshop repository has no `LICENSE` file, and GitHub reports no
  license. Paul Everitt confirmed that the code is his work, and he is with
  JetBrains. This is a permission statement, not an open-source license. The
  license and permission state for an eval case belongs to Satyrn Evals #63.
- The AI Dev Workshop raw evidence stays local. It holds full prompts, host
  paths, and private data. A future committed sample must remove those values
  and carry a hash and source note.
- `ds4-py` has no project license file in the local checkout or its
  integration worktree. Only two test fixture license files exist under
  `tests/fixtures/ds4-headers/`. Treat it as local prior art and do not
  redistribute it without a recorded decision.
- Mellum Worker, AgentClinic, Superpowers, Pydantic AI, Pydantic AI Harness,
  Pax, Pydantic Deep Agents, Satyrn Evals, and Satyrn Agent use MIT.
- The ACP SDK uses Apache 2.0. Keep the license notice with any copied code.
- Localpowers uses MIT. See `LICENSE`.

## Raw evidence summary

| Evidence | Size or count | Rule |
| --- | --- | --- |
| AI Dev Workshop evidence | 16,823,501,875 regular bytes. 800,739 files. 974 JSONL files of 3,052,792,632 bytes. | Local only. The local manifest has one hash per JSONL file. |
| Mellum Worker `runs/` | 15 GB. | Local only. |
| Mellum Worker `evals/` | 13 MB in 55 trial directories. | Prior-art evidence. Keep raw records out of Localpowers Git. |
| Mellum snapshot `runs/` | 41 MB in 2,242 files. | Local only. |
| AgentClinic `work/`, `.cache/`, `node_modules/`, `results/` | 2.0 GB, 401 MB, 188 MB, and 27 MB. | Local only. |
| Satyrn Evals, Satyrn Agent, ds4-py worktrees | Local checkouts. | Do not push or copy raw trial output. |

No raw telemetry, full prompt, or transcript is committed in this cycle. The
local manifest path is `raw-evidence/ai-dev-workshop-evidence-jsonl-manifest.jsonl`
and is in `.gitignore`.

## Summary port map

| Source group | Main destination |
| --- | --- |
| Mellum Worker ladder and suites | LP.3 trusted baseline. Satyrn Evals #65 and #69 |
| Mellum Worker remedies and extensions | LP.4 deterministic Pi extensions. LP.5 state-keyed hooks |
| Mellum Worker flow harness and learnings | LP.5 workflow candidates. LP.3 design input |
| Mellum Worker learning center and pathologies | LP.8 learning center. LP.3 pathology list |
| AI Dev Workshop extensions and scripted tests | LP.4. LP.5 hooks. Satyrn Evals #60 tool and skill policy |
| AI Dev Workshop app, grader, and prompts | LP.3 fixture and grading reference. Satyrn Evals #29, #33, and #63 |
| AI Dev Workshop raw evidence | Local evidence store. LP.3 and LP.4 analysis |
| AgentClinic arms, setups, and metrics | LP.2 arm work. LP.3 baseline. Satyrn Evals #47, #60, and #68 |
| Superpowers skills, workflow, and artifact paths | LP.7 compatibility. Localpowers cycle process |
| Pydantic AI Harness and Coder | LP.5 agent-level candidates from `satyrn-agent#44` |
| Pax and ACP SDK | LP.5 Pax extensions. New Satyrn Evals Pax cycle. `satyrn-agent#54` |
| Pydantic Deep Agents | LP.5 design input |
| Tinypowers patterns and requirements | LP.3 to LP.6. Satyrn Evals gaps and the new measurement cycles |
| Satyrn Evals issues and integration worktree | LP.2 gap workstream. LP.3 trusted baseline |

## Open questions for LP.2 and LP.3

- Issue #45 says the first experiment is a larger phase run on the current
  setup. The LP.3 design must decide whether that run comes before the baseline
  or as part of it.
- The prior art measured Mellum 2.1, Qwen3.8-27B, Qwen4, and Bonsai 2.5.
  Localpowers uses Ternary Bonsai 2 9B. Do not transfer a rate without a new
  run.
- The AI Dev Workshop source has permission and no license file. Satyrn Evals
  #63 must define the license and permission state for a workshop case.
- The `ds4-py` checkout has no license file. Decide its use before a port or a
  distribution step.
- Localpowers has no GitHub remote. Cycles stay on local branches until a
  remote exists, and the roadmap carries the status.
- The port of the Mellum docs and learning center needs a decision and a
  sanitized copy in a reviewed cycle.
- LP.7 must decide how Superpowers artifact paths (`docs/superpowers/specs/`
  and `docs/superpowers/plans/`) map to `docs/specs/`, `docs/plans/`, and
  `docs/research/`.
- Raw evidence retention needs a policy in a new Localpowers and Satyrn Evals
  cycle.

Related records: `KICKOFF.md`, `ROADMAP.md`, `PATHS.md`,
[development process](../sdd.md), [research and eval evidence rules](../sdd.md#research-and-eval-evidence).
