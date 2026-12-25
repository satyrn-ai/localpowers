# AgentClinic harvest

Date: 2026-12-25

This record lists the AgentClinic prior art, its license state, and its
destination in Localpowers or Satyrn Evals.

## Source and license

Path: `../pauleveritt/agentclinic`

Commit: `ac5de471d7eb90f331572e8f17586be4efc83f96` on branch `main`.

License: MIT License, Copyright (c) 2026 Paul Everitt.

The repository runs a shootout. It gives the same AgentClinic Phase 2 task to
Pi with local models. It pins the starter app and the Pi version and settings.
It also pins the Superpowers commit, the server binaries and arguments, the
model files and revisions, and the prompts. It turns each result into a table.

## Inventory

| Part | Contents |
| --- | --- |
| `docs/` | `analysis.md`, `decisions.md`, `metrics.md`, `results.md`, `running.md`, and `setup.md`. |
| `setups/` | 5 setup TOML files and `engines.toml`. The setups are `bonsai-prism`, `mellum-q8-llamacpp`, `qwen4-ds4`, `qwen4-ds4-ssd`, and `qwen4-llamacpp`. |
| `pi/arms/` | `ext.json` and `noext.json`. |
| `src/agentclinic/` | 15 Python modules plus `__init__.py`: batch, bench, check, cli, config, doctor, driver, install, metrics, pihome, prompts, run, server, status, and table. |
| `starter/` | The Phase 1 AgentClinic app, 13 `.ts` extension files, specs, templates, and one test. |
| `tests/` | 3 test files and 3 fixture files. |
| `.agents/skills/` | `agentclinic-analyze`, `agentclinic-run`, and `agentclinic-setup`. |
| `bench/` | `long.txt`, `short.txt`, and `ssd_streaming.py`. |
| `results/` | Result directories for the 5 setups and the SSD streaming bench. |
| `work/` | Local run workspaces. The directory is 2.0 GB. |

The local checkout also holds `.cache/` (401 MB) and `node_modules/` (188 MB).
`results/` is 27 MB. These directories stay local and do not go into
Localpowers Git.

The pinned tools in `docs/setup.md` and `package.json` are Pi `1.8.0`,
llama.cpp b12977 at commit `1579b0254`, PrismML `prism-b12335-2a9effa`, and
antirez ds4 at `68112aa`. The arms pin Superpowers at
`git:github.com/obra/superpowers@22f0b463e7a5e579904dd6211a520321035526f7`.
`install.py` reads that package string from the arm files.

The `noext` arm disables the built-in MCP, code mode, and tool search, and adds
the `find` and `grep` tools. The `ext` arm enables 11 extension paths and the
same two tools. The docs say the extensions come from workshop commit
`29d225e`. The vendored `starter/pi-extensions/` directory holds 13 `.ts`
files, including `project-search.ts`, which `ext.json` also enables.

## Port map

| Source part | What it gives Localpowers | Destination |
| --- | --- | --- |
| `pi/arms/noext.json`, `pi/arms/ext.json` | Two arm definitions with pinned tools, compaction, and Superpowers. | Satyrn Evals #60 arm policy. LP.2 arm work |
| `setups/` and `engines.toml` | Model, engine, and download pins per setup. | Satyrn Evals #47 model profiles. LP.3 model profile |
| `src/agentclinic/metrics.py` and `table.py` | Run metrics from the Pi session and the server log. | Satyrn Evals #68 trace metrics. New arm matrix and decision report cycle |
| `src/agentclinic/run.py`, `driver.py`, `batch.py`, `pihome.py` | Headless run loop, one Pi home per run, and repeat batches. | LP.3 baseline runner input. Satyrn Evals run matrix |
| `docs/decisions.md` | Task, stage, arm, and timing decisions. | LP.3 preregistration input |
| `docs/results.md`, `docs/metrics.md` | Earlier results tables and metric definitions. | LP.3 design input. LP.8 evidence record |
| `docs/running.md`, `docs/setup.md`, `docs/analysis.md` | Operator guide, setup guide, and analysis guide. | LP.8 docs |
| `starter/` and `prompts/` | Phase 1 app, starter layout, and the four stage prompts. | Satyrn Evals AgentClinic workshop cases. LP.3 fixture |
| `.agents/skills/` | Run, setup, and analyze skills. | LP.8 docs |
| `tests/` | Tests for configuration, metrics, and run logic. | LP.3 harness test prior art |
| `bench/` | SSD streaming timing inputs and script. | LP.3 throughput reference. LP.8 results note |
| `work/`, `.cache/`, `results/` | Run workspaces, engine downloads, and result tables. | Local evidence store only |

## Notes for later cycles

- The two arms are the first prior-art example of arm selection in the same
  eval. The harness that runs Localpowers must hold the case and grader
  constant while it selects the arm.
- The metrics include wall-clock stages, turns, tool calls, failed tool calls,
  output tokens, compactions, largest context, and generation rate. Step-level
  success is absent.
- The docs record earlier results from 2026-12-08 and 2026-12-09. Do not copy
  the result numbers into Localpowers as a claim. They are prior art for the
  design.
- The starter app and prompts come from the AI Dev Workshop source. Their
  license and permission state follows
  [the AI Dev Workshop harvest](2026-12-25-ai-dev-workshop-harvest.md).

Related records: [Mellum Worker harvest](2026-12-25-mellum-worker-harvest.md),
[AI Dev Workshop harvest](2026-12-25-ai-dev-workshop-harvest.md),
`PATHS.md`, [development process](../sdd.md).
