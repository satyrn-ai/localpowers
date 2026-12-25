# Localpowers kickoff brief

Status: initial bootstrap, 2026-12-25. This file is the kickoff brief and
design record for the bootstrap cycle. Read [PATHS.md](PATHS.md),
[ROADMAP.md](ROADMAP.md), and [docs/sdd.md](docs/sdd.md) before you change the
project.

## Intent

Localpowers is a Satyrn project that turns the prior work on small local models
into a reusable, testable workflow harness. It keeps the Superpowers artifact
formats and workflow while moving deterministic work into code. The goal is
to give small local models a dependable path through design, planning,
implementation, review, and finish.

The project starts with a trusted baseline. It follows the escalation path
from the Mellum work. It tests or disproves the claim that a small model can
do the work with a better prose policy. Then it tests whether deterministic
extensions, Pax extensions, Pydantic AI Harness workflows, and low-level ds4
controls improve the result. A mechanism that does not help is a valid result.

The word "Littlepowers" in the first request is read as "Localpowers".

## Goals

- Capture all prior art from Mellum Worker, AI Dev Workshop, AgentClinic,
  Satyrn Evals, Satyrn Agent, Superpowers, and the local Pydantic repositories.
- Create a baseline that shows how small models behave with no help.
- Follow the escalation path from Mellum Worker.
- Prove or disprove the AI Dev Workshop thesis: persuasion in skills and agent
  rules does not make a small model reliable.
- Test the deterministic side in this order: prompt and context changes,
  deterministic Pi extensions, Pax extensions and Pydantic AI Harness
  workflows, then low-level ds4 controls.
- Keep Superpowers artifact formats and workflow so Localpowers can replace
  Superpowers later.
- Drive Satyrn Evals development from the gaps found in this work.

## Non-goals and anti-goals

- Do not start with a new model or a model fine-tune.
- Do not hide a failed run or a null result.
- Do not present a claim without a preregistered run and retained evidence.
- Do not put raw telemetry or large evidence directories into Git.
- Do not copy an old layout without a harvest note and a port decision.
- Do not break Superpowers artifact compatibility without a recorded decision.
- Do not make a product claim from a proxy pass. The hidden grade is the
  oracle.

## Constraints and decisions

- Localpowers uses the Satyrn Evals development rules: Superpowers SDD,
  devenv with locked Python 3.14, uv, prek, Ruff, ty, pytest, and Zensical.
- The Zensical site uses the Satyrn theme from Satyrn Evals, including the
  copied stylesheet, assets, fonts, and logo override.
- Open-weight models only, under
  [ADR 0001](docs/adr/0001-use-open-weight-models.md).
- Localpowers uses Pax as the development agent. DeepSeek Flash
  (`deepseek:deepseek-flash`) is the implementer. Kimi K3.1 is the reviewer.
- The current small-model target is Ternary Bonsai 2 9B. Its artifact digest,
  context window, and sampling values are in [PATHS.md](PATHS.md).
- The local integration worktrees and prior-art paths are in [PATHS.md](PATHS.md).
- The AI Dev Workshop code belongs to Paul Everitt, and he is with JetBrains.
  The harvest record must state that permission. Raw telemetry still stays in
  the local evidence store because of its size and private data.
- The repository is local at bootstrap. Do not push without user approval.
- The chosen approach is "Bootstrap and harvest first". The first cycle creates
  the clean base, records, docs site, kickoff brief, path assumptions, and
  roadmap. The runtime implementation and broad content porting follow in
  reviewed cycles from [ROADMAP.md](ROADMAP.md).

## Harvest inputs

### Tinypowers tickets

The Tinypowers series is in `satyrn-ai/satyrn-agent`:

- `#41` Field report: Mellum 2.1, Pi, and Superpowers failure patterns from
  108 sessions. It gives 11 failure patterns, counts, worked fixes, and the
  data provenance. Use it as the pathology source.
- `#42` Tinypowers tracking issue: a workflow package for small models from
  the Mellum field telemetry. It records 61 later runs, the evidence table, the
  requirements table, and the caveat that a larger-phase run comes first.
- `#43` Tinypowers low level: in-process engine opportunities. The verdict is
  that this is the least necessary layer. Start with think-until-first-write.
- `#44` Tinypowers agent level: narrow tools, typed results, non-stale edits,
  state-keyed hooks, step snapshots, and scripted-model tests with Pydantic AI
  Harness. Syntax-anchored edits are the first candidate.
- `#45` Tinypowers workflow level: Python workflows, task isolation, red-green
  by construction, a repair ratchet, acceptance tests as the human gate, and
  replay. The first experiment is a larger phase on the current setup.

Related open tickets: `satyrn-agent#54` records the Pax capability risks and
the proposed spike list. `satyrn-agent#101` records the eval metadata contract
for headless runs.

### Mellum Worker

Source: `../pauleveritt/mellum-worker` and the local snapshot `mellum-source`.
The repository is MIT licensed. It contains the learning center, ladder,
evals, remedies, extensions, flow harness, suites, and research records. The
harvest must map each part to a Localpowers document, a Satyrn Evals
requirement, or a proposed cycle. The 15 GB `runs/` directory stays out of
Git.

### AI Dev Workshop

Source: `../jetbrains/ai-dev-workshop`. Use the actual branches `dev` and
`phase-4-run`. `pi-extension.md` is on `phase-4-run`. That branch also has the
Phase 4 `pi-extensions/` and the scripted tests. The default branch `dev` has
the Phase 1 application and the `pi-extensions` directory.

The 17 GB evidence directory is `../jetbrains/ai-dev-workshop-mellum-evidence`.
It has 974 JSONL files that total about 2.8 GB, plus proxy traces and trial
records. Keep it local. Build an index and selected sanitized samples.

### Other prior art

- AgentClinic prior art: `../pauleveritt/agentclinic`.
- Superpowers checkout: `../../PycharmProjects/superpowers`.
- Pydantic AI and Pydantic Deep Agents:
  `../../PycharmProjects/pydantic-ai` and
  `../../PycharmProjects/pydantic-deepagents`.
- ACP SDK: `../../PycharmProjects/python-acp-sdk`.
- Satyrn Evals integration worktree and Satyrn Agent integration worktree:
  see [PATHS.md](PATHS.md).

## Gap analysis for Satyrn Evals

The Localpowers work depends on these gaps in Satyrn Evals:

- Pax is not a selectable agent. There is no Pax host-profile entry, sandbox
  contract, trace adapter, or ACP launch path. See `satyrn-evals#59`,
  `satyrn-agent#54`, and `satyrn-agent#101`.
- Evaluation arms are not first-class. Pi runs with extensions, skills,
  context files, approvals, and MCP disabled. The harness needs to vary a bare
  baseline, skills and rules, deterministic Pi extensions, Pax extensions and
  workflows, and low-level engine policies while it holds the case and grader
  constant. See `satyrn-evals#60`.
- Trusted grading has open blockers. See `satyrn-evals#29` for verifier
  isolation, `#33` for same-user environment reads, `#64` for the Darwin
  quality gate, and `#69` for container host setup.
- Telemetry and case inputs are incomplete. See `satyrn-evals#61` for the Pi
  JSONL converter and sanitizer, `#65` for suite grouping and dependency
  metadata, `#62` for the lazy import rule, and `#63` for license and
  permission evidence.
- The measurement layer lacks arm comparison. The harness has per-trial
  records, but no arm matrix, repeat comparison, per-step success rate,
  scripted-model workflow test, snapshot replay, or decision report. Token
  usage for an agent-owned model is missing in `#59` and `#101`.
- The Mellum content has no port map yet. Its docs, learning center, ladder,
  evals, remedies, extensions, and flow harness need a source inventory. The
  AgentClinic prior art needs the same treatment.

Each gap becomes a Satyrn Evals issue and a small Localpowers cycle. The
roadmap workstream table lists the links.

## First steps for the next cycle

1. Read [KICKOFF.md](KICKOFF.md), [PATHS.md](PATHS.md), [ROADMAP.md](ROADMAP.md),
   [docs/sdd.md](docs/sdd.md), and the open Tinypowers tickets.
2. Start LP.1 harvest records in `docs/research/`. Use source hashes, path
   notes, permission notes, and a port map. Do not commit raw evidence.
3. Open the Satyrn Evals issues from the gap analysis as the human directs.
4. Refine the LP.2 and LP.3 cycles with a design record before code work.
5. Use Pax with DeepSeek Flash as the implementer and Kimi K3.1 as the
   reviewer. Follow the PR review loop before human review.
6. Do not push without user approval. Do not switch branches or run destructive
   Git commands in the integration worktrees.
