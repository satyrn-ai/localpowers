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
| Satyrn Evals integration | `satyrn-evals/.worktrees/integration-agentclinic` | `integration/agentclinic-bonsai9b` at `4b25636` (code `f7124bd`; origin/main `4ce4474` merged at `ede74b9`; M-01 smoke used `cf452f0`) |
| Satyrn Evals Medium qualification branch | `satyrn-evals` (local branch, no worktree) | `feat/m01-medium-qualification` at `0edb9f0` (historical; corrected r2 integrated at `a515d85`) |
| Satyrn Agent integration | `satyrn-agent/.worktrees/integration-agentclinic` | `integration/agentclinic-bonsai9b` at `3a7a775` (origin/main `300f782` merged at `3350f15`; Bonsai 2 9B presence-window patch `0123`) |
| ds4-py integration | `ds4-py/.worktrees/integration-agentclinic` | `integration/agentclinic-bonsai9b` at `4f89b08` (origin/main `e5fa3f2` merged at `baed864`; compaction tail fix at `0f17468`; compaction-vision fix at `4f89b08`) |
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

- Install the reviewed local ds4-py worktree into the Satyrn Agent
  environment from Localpowers inside `devenv shell`:
  `./scripts/install-local-ds4py.sh`. The script requires the pins above,
  verifies the installed source files against the reviewed worktree, and runs
  a model-free four-prompt Pax check.
- `satyrn-evals` main checkout: `satyrn-evals`
- `satyrn-agent` main checkout: `satyrn-agent`
- `ds4-py` main checkout: `ds4-py`
- Model artifact: `../../models/Ternary-Bonsai-2-9B-PQ2_0.gguf`

Before a trial or a port, run `git status` in the named checkout and confirm
the branch and commit. The integration worktree commits are local evidence of
the current stack. They can change during later cycles.

## Worktree contents

### Satyrn Evals integration worktree

Branch `integration/agentclinic-bonsai9b` at `4b25636` (code `f7124bd`;
origin/main `4ce4474` merged at `ede74b9`, after `06d9e92` at `c9ae111`;
M-01 smoke used `cf452f0`).
This worktree combines the macOS harness fixes, prompt sequences, workshop
cases, imported AgentClinic suites, and the LP.2 and LP.3 gap work. The
2026-12-29 sync merged `origin/main` `d41d763` (PRs #66-#68, #79-#81, #83, #85,
#89-#95, #106, and #108) into `411220b`, adopted the Nono supervisor and
`nono-py==0.16.0+satyrn.1`, and kept the local contract, case, evidence, and
launcher deltas. The later sync merged `origin/main` `4b4e9bd` (PR #110 GPU
targets and PR #112 closing #101) at `a760b0c` and reconciled local cleanup
mapping to the upstream timeout contract; `45b601b` aligned new GPU docs with
local ADR 0008. `7e2f888` made the `/dev/nvidia-caps` grant conditional after
the fresh-worker validation found that path absent. The later sync merged
`origin/main` `06d9e92` (PR #113) at `c9ae111` and kept the local
configuration-block docs. The local adapted case `agentclinic-medium-r2-easy`
is added at `00fc1ef` with hash
`a6846d538e378e400787c6fc15d6df1d276185208fe865ff031c2ab6caba9f43`.
The latest sync merged `origin/main` `4ce4474` (PR #114, closes #73) at
`ede74b9`, adopted the upstream hardened `evidence.py` and `test_evidence.py`,
and kept local ADR numbering with ADR 0017 for the raw evidence retention
policy and ADR 0008 for the index command. Full suite: 908 passed, 28 skipped,
98 subtests; static gate and strict site build passed. `cf452f0`
restored Linux launcher-process sandbox capability application after the first
M-01 fresh-stack smoke failed. Test-only repair `8b0e869` and environment
refactor `0f36ff5` followed the smoke. The fresh-worker M-01 smoke passed
qualification and validation and both smoke trials were mechanically valid; see
[M-01 Medium smoke fresh-worker results](docs/research/2026-12-29-m01-medium-smoke-fresh-results.md).
The lock and markdown were refreshed at `c9efad2`. The full fix record is in
[the local integration fixes record](docs/research/2026-12-26-satyrn-local-integration-fixes.md).

- Merged PR #57 multi-model runs, PR #66 Darwin shell grants, PR #67 seeded agent
  environment, and PR #68 trace throughput and budget events.
- Added ordered prompt sequences for `inputs.prompts`. The loader reads sorted
  Markdown prompts. Attempts write `prompts/NN.md` artifacts. Pi uses one
  persistent session with `--session-dir` and `--session-id eval`. Satyrn
  Agent uses one process with `--prompt-sequence-file`. Commits `8107982` and
  `9ebb4c6` contain the implementation, tests, and quality fixes.
- Added the three AgentClinic workshop cases:
  `agentclinic-workshop-01-complaints-board`,
  `agentclinic-workshop-02-add-complaint`, and
  `agentclinic-workshop-03-resolve-complaint`. Each has a workspace, grader,
  baselines, and approved manifest entry.
- Imported the MIT AgentClinic medium and hard suites from `mellum-worker`
  commit `7d4576ec814335d333ce7acd38f1b10caf7726cb`. Medium has 4 prompts and
  18 checks. Hard has 11 prompts and 34 checks. Both have MIT provenance and
  `SUITE-LICENSE`. The hard migration idempotence check uses an offline
  `Migrations` shim over a temporary copy of `data.db` because the verifier
  workspace is read-only and offline.
- Added `integration/agentclinic-bonsai9b.lock.json` and
  `integration/agentclinic-bonsai9b.md`. They record the exact stack, model
  choices, prompt-sequence contract, ACP state, and trial results. Both were
  refreshed at `4b25636` after recording the ds4-py compaction repairs and the
  Bonsai 2 9B presence-window repair; the earlier records were `c9efad2`,
  `3f62485`, `61e3986`, and `b572e59`.
- Adapted the Satyrn Agent harness spike to the model profile design.
- Recorded the initial Bonsai workshop trial, the second trial, and the Phase 2
  and Phase 3 trial results. All branches and commits remain local.
- Added verifier isolation, `/proc` narrowing, the Darwin type gate, the Pi
  session converter, lazy-import and license rules, suite metadata, prompt
  sequence policy, cleanup fixes, the Satyrn Agent contract, arm reporting,
  evidence indexing, step replay, Pax selection, trace updates, and the
  PrismML inference pin. The final branch has no unpushed review findings.

- Added Phase 2 grader regression fixtures at `d92eb36` and the effective
  configuration evidence at `3021b39`: `--arm`, the `configuration` record
  block, input and command digests, capability and timeout metrics, and report
  grouping by configuration.
- Added the explicit `satyrn-evals run --tool-allowlist` option for Satyrn Agent
  at `1c37de8`, with Pi refusal, command and config identity, and record
  runtime `tool_allowlist` evidence.
- Added the explicit `satyrn-evals run --compaction-keep-recent-tokens` option
  for Satyrn Agent at `4a9f507`, with Pi refusal, context-window validation,
  command and config identity, and record runtime
  `compaction_keep_recent_tokens` evidence.
- Added the explicit `satyrn-evals run --apply-model-profile` option and
  optional model profile `top_k` and `thinking` fields at `04f1b01`, with Pi
  refusal, Satyrn Agent command flags, runtime effective model profile
  evidence, and record runtime `model_profile`.
- Added the explicit `satyrn-evals run --completion-followups` option at
  `dd1c6a3`, with Pi refusal, Satyrn Agent command flag, runtime
  `completion_followups` caps, trace events, and record metrics. The experiment
  branch `experiment/lpe12-completion-followups` points at `dd1c6a3`.
- Added scripted mixed-retry public-record tests at `06f38fd` for the Goal
  exhaustion attribution repair.
- At `ba7e284`, isolated the complaints-board graders from evaluated Python and
  corrected the Medium r2 contract. At `168c304` and `7e90951`, repaired the
  Easy static contract checks for retained valid forms and timedelta dates. All
  derived complaints-board cases and `agentclinic-medium-r2` are updated.
- Added the LP.5c acceptance declaration, arm flags, runtime block, trace
  metrics, and valid-failed Goal exhaustion handling at `82db4d9`, and the
  local-only `agentclinic-workshop-01-complaints-board-lp5c-acceptance` case on
  branch `experiment/lp5c-acceptance-case` at `599f145`. Both are merged into
  `integration/agentclinic-bonsai9b` at `599f145`.
- The local-only case `agentclinic-workshop-01-complaints-board-lpe-collection`
  was added on branch `experiment/lpe-easy-collection` at `79a6155` from
  `4b8d012`. The branch is merged into the integration branch and was removed
  in the 2026-12-29 cleanup. The n=4 comparison result is in the
  [LPE Easy collection results](docs/research/2026-12-28-lpe-easy-collection-results.md).
  Raw evidence is in `localpowers-evidence/lpe-easy-collection-n4`, with the
  manifest at `localpowers-evidence/lpe-easy-collection-n4.manifest.jsonl`.
  The n=8 confirmation result is in the
  [LPE Easy collection n=8 results](docs/research/2026-12-28-lpe-easy-collection-n8-results.md).
  Raw evidence is in `localpowers-evidence/lpe-easy-collection-n8`, with the
  manifest at `localpowers-evidence/lpe-easy-collection-n8.manifest.jsonl`.
  Preflight logs, analysis scripts, and stack snapshots for both blocks stay
  outside Git in their `-preflight` directories.
- The LP.5c acceptance n=8 result is in the
  [LP.5c results](docs/research/2026-12-28-lp5c-acceptance-verification-results.md).
  Raw evidence is in `localpowers-evidence/lp5c-acceptance-n8`, with the
  manifest at `localpowers-evidence/lp5c-acceptance-n8.manifest.jsonl` (76,440
  files, SHA-256 `5a850e44130420c7f83856bb04b60820319e2863f1baffd4ad29f0cd6529d576`).
  Preflight logs, the identity file, the analysis script, the false-halt record,
  and stack snapshots stay outside Git in
  `localpowers-evidence/lp5c-acceptance-n8-preflight`. The LP.5c support
  commits are Satyrn Evals `82db4d9` and Satyrn Agent `63427f7`, and the case
  commit is Satyrn Evals `599f145`. Future preflight identity files must be
  generated from qualified case manifests and loaded case data, not
  hand-entered.

### Satyrn Agent integration worktree

Branch `integration/agentclinic-bonsai9b` at `3a7a775`. This worktree holds
the current Satyrn Agent stack for the integration. The 2026-12-29 sync merged
upstream `526070f` at `040b65a`, adopted PR #112 stock prompt sequence routing
through `ds4py.agent_cli`, kept local Pax sequence support, and removed the
canonical qwen35 series at `f6edbd6` after upstream patch `0075`. `faf06ea`
requires in-process Pax sequence support and delegates sequences without child
processes. The later sync merged upstream `300f782` at `3350f15`, including PR
#111 Pax test-terminal cleanup and PR #120 closing #118 with child-shell TMPDIR
and leading-slash workspace path handling. `caaaadd` adds a Darwin `mktemp`
template in the workspace test. `3a7a775` adds qwen35 patch `0123`, which fixes
the Bonsai 2 9B presence-window seed at `ds4_session_begin_sampling`. The
materialized tree hash is `e9704d1ec3c76f383533d1b73f179a543406e5d8`; the
canonical CUDA library is SHA-256
`6451555ddf64adf1aa9ba38ee310d4e6bb6026a929bc37e78484b192176c972d` with ABI
manifest SHA-256
`d9af52db69a15712231d1fce8fbb6c622196f5934718ecccbcf048d5f25b79ce`. The full
suite passed 895 tests with 35 skipped using the reviewed local ds4-py
`0f17468` overlay; `prek run --all-files` passed. See the
[presence-window repair record](docs/research/2026-12-30-bonsai-presence-window-repair.md).

- Latest main merged with Bonsai 2.5 Metal stack PRs #51, #52, and #90.
- Merged Bonsai 2 9B Metal and CUDA PRs #106 and #107.
- Merged PR #108 TMPDIR session payload staging. Upstream patch `0075` carries
  the change; the series was canonically re-exported at `f6edbd6` after the
  merge.
- The Agent lock pins public ds4-py `8b382dc`. Local Pax sequence support uses
  the reviewed overlay `4f89b08` installed by
  `scripts/install-local-ds4py.sh`; a launcher without in-process sequence
  support is refused.
- Added the `satyrn-agent acp` entrypoint through the Pax launcher and
  entrypoint. It strips the `acp` token, launches Pax in ACP mode with the
  Satyrn extension, and removes the incompatible `--minimal` flag.
- Stock ordered prompt sequences use upstream `ds4py.agent_cli` through
  `--prompt-sequence-file` after the #112 merge. The local Pax command runs
  every prompt in the sandboxed launcher process with one saved session,
  requires a ds4-py launcher with in-process sequence support, and stops on the
  first non-zero prompt result. Tests cover the prompt file, the sequence
  controller, the old-launcher refusal, and banner behavior. PR #120 also adds
  `SatyrnLocalWorkspace` with `TMPDIR` propagation and leading-slash path
  normalization for workspace tools and spill handles.
- Added the eval telemetry contract: `--version`, `model_usage` events, and
  `offload_evidence` events for Metal and CUDA.
- Added the explicit input policy (`--no-context-files`, `--no-skills`,
  `--skill`, `--extension`), the 60-second explicit shell timeout cap, and
  `guardrail_block`/`guardrail_replace` events.
- Added the explicit `--tool-allowlist NAMES` policy for Satyrn Agent eval
  arms, default-off, with `ToolAllowlist` capability and runtime evidence.
- Added the explicit `--compaction-keep-recent-tokens N` policy for Satyrn
  Agent eval arms, default-off, with a `RecentContextCompaction` owner and
  runtime evidence. It keeps the ds4-py trigger, summary, and commit behavior
  and changes only the retained compaction tail budget.
- Added the explicit default-off `--record-model-profile` flag at `0cd25b0`.
  When set, `configuration_effective` includes the effective context window,
  output limit, seed, sampling values, presence penalty, min-p, and thinking
  level. The default payload is unchanged.
- Added the explicit default-off `--completion-followups` rule at `d6a232c`.
  It sends capped `Continue.` prompts after an empty reply or refused finish
  and one skip-questions prompt after a question. It records the caps and
  completion events, and the default reply behavior is unchanged.
- Added the default-off acceptance verification gate at `63427f7`. The
  `--require-verification`, `--acceptance-goal`, `--acceptance-file`,
  `--acceptance-sha256`, and repeatable `--acceptance-command` flags compose
  Harness `RequireVerification` and `Goal` from a case acceptance declaration.
  It emits configuration, capability, redirect, unverified, acceptance-check,
  Goal accept, Goal reject, and Goal exhaustion events. The pinned ds4-py
  binding maps the redirect to a conversation-scope system prompt part because
  it rejects capability instruction parts.
- Added `configuration_effective`, `capability_registered`, and marked
  timeout replacements at `69678b8`. The composition seam uses the ds4-py
  `CapabilityAgentExtension` hook. The lock pins public ds4-py `8b382dc`, and
  local runs overlay the reviewed worktree `baed864`.
- Fixed Goal exhaustion attribution at `be15c7b`. Every consumed output retry
  is attributed to its source. `goal_exhausted` is emitted only when Goal
  accounts for every retry. Mixed and non-Goal causes stay agent failures.
- Local worktree setup note: the repository root `.git/config` had `bare = true`.
  It was corrected to `false` so the worktree status worked. The worktree has a
  local `.venv` built offline.

### ds4-py integration worktree

Branch `integration/agentclinic-bonsai9b` at `baed864`. This worktree merges
upstream `main` `b3a7dcc` (PR #98, after `8b382dc` at `05137c3`) at `93e3a8b`,
then upstream `main` `e5fa3f2` (PR #99 test-only) at `baed864`
and keeps the local `CapabilityAgentExtension` protocol,
`compose_capabilities()` hook, capability instruction rendering, and Pax
prompt sequence support. `65584c7` runs all prompts of a Pax sequence in the
sandboxed launcher process through one saved conversation, with no child
process for the narrowed Linux `/proc/self` grant. `93e3a8b` adds the upstream
`RecursionError` guard for deep prompt-sequence JSON. The upstream parser owns
stock prompt-sequence validation; the local Pax launcher accepts sequences
when in-process sequence support is present. Full suite: 3,357 passed, 23
skipped with a temporary HOME; `prek run --all-files` passed. The Satyrn Agent
lock pins public `8b382dc`; local runs overlay this worktree at `4f89b08`.
The compaction tail fix at `0f17468` recovers request-scoped tail messages when adopting canonical history; full suite: 3,358 passed, 23 skipped; `prek run --all-files` passed.

The upstream `e5fa3f2` merge changes only `tests/bench/test_bakeoff_restore.py`
and does not change valid runs. The installer snapshot pin is `4f89b08`.
Historical prototype and spike branches were removed or detached during the
2026-12-29 fork cleanup. Their integrated content lives in the Satyrn Evals
integration worktree. The unregistered helper directory
`satyrn-evals/.worktrees/agentclinic-satyrn-agent-aux` remains local helper
evidence.

### Integration helper assets worktree

`satyrn-evals/.worktrees/agentclinic-satyrn-agent-aux` is a local helper
worktree, not product source. It holds the original case, manifest, and source
files, the `run-bonsai-workshop.sh` runner, `bin/` wrappers including
`satyrn-agent-ternary`, the `ternary-lib-21c1b17/libds4.dylib` library, a
Satyrn Agent source snapshot, and local evidence. The helper files support the
Bonsai workshop trials.

## Prior-art checkouts

- `mellum-source` is a local snapshot of an older Mellum Worker checkout used
  for prior-art comparison.
- `../pauleveritt/mellum-worker` is the current MIT Mellum Worker checkout. It
  holds the learning center, ladder, evals, remedies, extensions, flow harness,
  and suites. Its 15 GB `runs/` directory stays outside Git.
- `../pauleveritt/agentclinic` is the AgentClinic prior-art checkout. It is MIT
  licensed and holds the app, prompts, setups, bench, and early results.
- `../jetbrains/ai-dev-workshop` holds the workshop material on branches `dev`
  and `phase-4-run`. `phase-4-run` has `pi-extension.md`, the Phase 4
  extensions, and scripted tests.
- `../jetbrains/ai-dev-workshop-mellum-evidence` holds the raw evidence
  directory. Keep it outside Git.
- `../../PycharmProjects/superpowers` is the local Superpowers checkout used for
  artifact compatibility and workflow alignment.
- `../../PycharmProjects/pydantic-ai`, `../../PycharmProjects/pydantic-deepagents`,
  and `../../PycharmProjects/python-acp-sdk` are local checkouts for the Pax and
  Pydantic AI Harness layer.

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
On 2026-12-25, Paul stated in the Localpowers kickoff conversation that the AI
Dev Workshop code is his work and that he is with JetBrains. The permission
state is `permission-granted` for the Localpowers harvest and the Satyrn Evals
AgentClinic workshop cases, including their derived workspace, prompts, and
graders. The Satyrn Evals permission record is
`satyrn-evals/.worktrees/integration-agentclinic/docs/research/2026-12-26-ai-dev-workshop-permission.md`
from the `~/projects/satyrn` root. The raw telemetry still stays outside Git
because of its size and because transcripts can contain private data.

## Development environment assumptions

- Localpowers uses the Satyrn Evals development pattern: `devenv`, locked
  Python 3.14, `uv`, `prek`, Ruff, `ty`, pytest, and Zensical with the Satyrn
  theme.
- The pinned Pi version is `1.10.0`.
- The pinned llama.cpp source is `b9190` at commit
  `b64739ea393b3c9d07cc9907e0a611f707838051`. That build cannot load the
  Bonsai PQ2_0 checkpoint. The integration also accepts the pinned PrismML
  server `prism-b12335-2a9effa` at commit `2a9effa08`, selected with
  `host-profile --inference-executable`.
- Nono is pinned at `0.16.0+satyrn.1` for the integration stack.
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
  seed `1`, temperature `0`, top_p `1`, top_k `0`, and thinking `off` by
  default. The LPE11 profiles vary only the sampling values: model-card
  (`temperature 0.7`, `top_p 0.8`, `top_k 20`) and greedy (`temperature 0.0`,
  `top_p 1.0`, `top_k 0`).
- The host profile and model profile files are local run inputs. Do not commit
  them. Generate or select them with the Satyrn Evals integration worktree.
- The integration stack includes the Satyrn Agent `acp` entrypoint. The entry
  point launches Pax through the Satyrn extension with the incompatible
  `--minimal` flag removed.
- Localpowers uses Pax as its development agent. DeepSeek Flash
  (`deepseek:deepseek-flash`) is the implementer. Kimi K3.1 is the reviewer.
  The local review rounds used DeepSeek V4 Pro because the Kimi K3.1 quota
  failed.
- The Satyrn Evals integration branch adds prompt sequences, model profiles,
  seeded agent environments, Darwin shell grants, and trace throughput and
  budget metrics. Read that branch before you start a new evaluation cycle.

## Raw evidence rule

The raw evidence directory stays local. Do not copy raw transcripts, full
prompts, or large trial output into Git. Track each selected piece with a hash
and a source note. Remove home paths, email addresses, credentials, and other
private data from any committed excerpt.

Use a JSON Lines manifest with `path`, `size`, and `sha256` for each regular
file below a raw evidence root. Keep the raw root while its research record is
open. When the record is published or superseded, keep the record and selected
sanitized hashed excerpts, and remove a raw root that no record names. The
full rule is in [ADR 0003](docs/adr/0003-raw-evidence-outside-git.md) and
[the evidence page](docs/evidence.md).

- Easy-to-Medium transfer raw evidence: `easy-to-medium-transfer-2026-12-30`, manifest SHA-256 `b361f4dbc3083fd661837c62905b02dcc530977ce0bce2b27797a3fb1feacca5`.
- M-03 Feature edition raw evidence: `m03-feature-edition-2026-12-30`, manifest SHA-256 `1bc57b1f7d5da7d88a3a08eebb60550b4231c2d0808bee7a0f6315ea4dbed71a`.
- Bonsai 2 9B presence-window repair evidence: `presence-repair-2026-12-30`, manifest SHA-256 `1b59923bfc8ae922ffc72fcd99d932eeeb38f0432ae913870cc10cbc1849feb8`.
- M-03 quality-arm raw evidence: `m03-repaired-control-2026-12-30`, manifest SHA-256 `c45b9573eb5dee52418d23a3b65843a56ab51420efbed24ae9e1828996377410`.
- M-03 presence-repaired control raw evidence: `m03-presence-repaired-control-2026-12-30`, manifest SHA-256 `9336e9a7d813cdb61118e0fe595b6e0ebd6e997ba75f5e9429b268d9aa2f460f`.
- M-03 post-fix control raw evidence: `m03-presence2-control-2026-12-30`, manifest SHA-256 `f71e71f16f732fccc91279e276b4d3443034d620ac42609ad3e27a522b0889f9`.
- M-03a Superpowers reference raw evidence: `m03a-superpowers-reference-2026-12-30`, manifest SHA-256 `78d7136f3f64eee178584c45bfde24239da67bf4814b48544eb22a930afcada1`.
- M-03a validation speedup raw evidence: `m03a-validation-speedup-2026-12-31`, manifest SHA-256 `f75ad775a19525550411aa647346fef5448688f6a871239ba54758d5796c2c37`.
- M-04 MR-1 acceptance screen raw evidence: `m04-mr1-acceptance-screen-2026-12-31`, manifest SHA-256 `b38acd0ca555fc4ac51b422e486e7a67a6da9770b1207188fd74c7d17bb19e7c`.
- M-04 MR-1 acceptance rerun raw evidence: `m04-mr1-acceptance-rerun-2026-12-31`, manifest SHA-256 `53eb73640346faf5fb37226c9071009308f57403cd5621eb9b734ee4ec14d64e`.
- M-04 MR-1 acceptance fixed-stack screen raw evidence: `m04-mr1-acceptance-fixed-2026-12-31`, manifest SHA-256 `aa7afd6d153e7ef1656332553eff8082f6d57e8e18bca5c53d19d50362981764`.
- MR-2 loop detector replay raw evidence: `mr2-loop-replay-2026-12-31`, manifest SHA-256 `28ae0875f696dd62d8f688888d8f15d16bca4ca34602694cb0a0ce00489fd528`.
- M-04 cleared-note aborted preflight evidence: `m04-mr1-acceptance-cleared-note-2026-12-31`.
- M-04 cleared-note screen 2 raw evidence: `m04-mr1-acceptance-cleared-note-screen2-2026-12-31`, manifest SHA-256 `fa2f028c28504171ec50538606cd82b9d6e2365090cddc1af424b31823a93971`.
- M-04 cleared-note screen 3 raw evidence: `m04-mr1-acceptance-cleared-note-screen3-2026-12-31`, manifest SHA-256 `e8ffacb4b98e3387cac128e6724e561d09a1c6de8109d6dd7f74d4f4c08c370a`.
- M-04 MR-1 acceptance larger-n confirmation raw evidence: `m04-mr1-acceptance-confirmation-2026-12-31`, manifest SHA-256 `dac99873cb63420c4f2be7d49ed74cec27ad237fe6479597133f2d876174d3a6`.
- MR-2 loop detector screen 3 raw evidence: `mr2-loop-detector-screen3-2026-12-31`, manifest SHA-256 `c7f4159ed67fbd70b6171191406760c105049d85955afefd7a4635ab7b283ef8`.
- MR-2 loop detector screen 4 raw evidence: `mr2-loop-detector-screen4-2026-12-31`, manifest SHA-256 `9dc12dc36dbac769f5b4df0467401c37899a66661cda32865b476f833e0a171a`.
- MR-2 loop detector screen 5 raw evidence: `mr2-loop-detector-screen5-2026-12-31`, manifest SHA-256 `eeb2006b761508e69d587e5bb95d7519ef5704943c41f0d314b138b9720f89eb`.
- MR-2 loop detector screen 6 raw evidence: `mr2-loop-detector-screen6-2026-12-31`, manifest SHA-256 `a91f6cd92b927644933e8e5fc3228e43c3a3674462ae4509da47e986d1200700`.
