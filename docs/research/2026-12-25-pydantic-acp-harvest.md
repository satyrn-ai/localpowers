# Pydantic and ACP harvest

Date: 2026-12-25

This record lists the Pydantic and ACP source parts, their licenses, and their
destination in Localpowers or Satyrn Evals.

## Sources and licenses

| Source | Path | Commit | Version | License |
| --- | --- | --- | --- | --- |
| Pydantic AI | `../../PycharmProjects/pydantic-ai` | `971331e62e91fa75b4111652b5042691df94ca00` | Git-derived | MIT |
| Pydantic AI Harness | inside Pydantic AI at `src/pydantic_ai_harness` | same commit | Git-derived | MIT |
| Pax | inside Pydantic AI at `src/pydantic_ai_pax` | same commit | Git-derived | MIT |
| Pydantic Deep Agents | `../../PycharmProjects/pydantic-deepagents` | `5c19bf2b5ca7c0679e3f78ed2cc5443e03b5ffb4` | `0.2.21` | MIT |
| ACP SDK | `../../PycharmProjects/python-acp-sdk` | `8cd8391e4e5031d734044d8120a89f988a62b54b` | `0.10.1` | Apache 2.0 |

The Pydantic AI packages take their version from Git. The checkout also holds
`pydantic_clai2`. The Harness license is MIT, Copyright (c) 2026 Pydantic
Services Inc. The Pax license is MIT, Copyright (c) Pydantic Services Inc.
2024 to present. The ACP SDK package name is `agent-client-protocol`.

## Relevant parts

`pydantic_ai_harness` supplies a capability primitive and more than 100
capabilities. The main parts for Localpowers are:

- `Coder`, a combined capability with file and shell tools, repo context,
  sub-agents, compaction, and tool output limits.
- Workspaces and sandboxes, including `LocalWorkspace` and hosted sandbox
  capabilities.
- File and shell tools, `RepoContext`, `SubAgents`, `ClearToolResults`,
  `ToolOutputLimits`, skills, guardrails, dynamic workflow, and memory with
  `FileMemoryStore`.
- Session and durable step state, history, and event helpers in the package.

`pydantic_ai_pax` supplies a terminal interface. It has a plugin system for
commands, menus, status-bar segments, capabilities, and sandboxes. It holds
sessions, resume and fork, rewind, sandboxes, code mode, and `--agent
module:attr`. `PLUGINS.md` and `docs/reference.md` describe the extension
surface.

`pydantic_deep` supplies a deep-agent pattern with middleware hooks. It has
processors for eviction, history archive, and patches, and toolsets for
checkpointing, context, memory, teams, and web. It also has 11 bundled skills,
plan mode, sub-agents, and human-in-the-loop. It is prior art and not a
Localpowers dependency.

`agent-client-protocol` supplies Python agent and client roles, connection,
router, stdio transport, other transports, schema, task, telemetry, and helper
modules. Satyrn Agent already uses it for the `acp` entrypoint in the
integration worktree.

## Port map

| Source part | What it gives Localpowers | Destination |
| --- | --- | --- |
| `pydantic_ai_harness` capabilities and `Coder` | Building blocks for narrow toolsets, typed results, state-keyed hooks, and scripted-model runs. | LP.5 agent-level candidates from `satyrn-agent#44` |
| Harness edit and file tools | Input for edits that cannot go stale and for edit results as data. | LP.5, `satyrn-agent#44` item 3 |
| Harness step persistence and history | Input for step snapshots, task isolation, and replay. | LP.5, `satyrn-agent#44` item 5, `satyrn-agent#45` item 7 |
| Harness compaction and output limits | Input for context control and quiet test output. | LP.5, `satyrn-agent#41` items 2 and 11 |
| Harness skills and guardrails | Input for skill and policy arms. | Satyrn Evals #60 |
| Pax plugin surface and sessions | Input for Pax extensions and the terminal path. | LP.5, new Satyrn Evals Pax cycle |
| Pax session and model-call behavior | Risks for the KV cache, compaction, and extra requests. | `satyrn-agent#54` spike list |
| `pydantic_deep` middleware, toolsets, and skills | Prior art for hooks, checkpointing, and workflow controls. | LP.5 design input |
| `agent-client-protocol` | ACP agent and client transport for the Satyrn Agent path. | New Satyrn Evals Pax cycle, `satyrn-agent#54` |

## Notes for later cycles

- The Pydantic AI checkout is local. Pin a commit or a release before a
  workflow depends on a capability.
- The Pax entrypoint in the Satyrn Agent integration worktree strips the
  incompatible `--minimal` flag. Record that as integration state, not as a
  product decision.
- The Harness version in the Satyrn integration stack is below the version
  shown in the Pax screenshots in `satyrn-agent#54`. A Pax move includes a
  Harness version change.
- The ACP SDK is Apache 2.0. Keep the license notice with any copied code.
- Do not copy a model call or session default from Pax without a test. Pax
  makes extra model calls by default.

Related records: [Tinypowers harvest](2026-12-25-tinypowers-harvest.md),
[Satyrn Evals gap harvest](2026-12-25-satyrn-evals-gap-harvest.md),
`PATHS.md`, [development process](../sdd.md).
