# Satyrn local integration fixes

Date: 2026-12-26

This record lists the local fixes in the Satyrn Evals, Satyrn Agent, and
ds4-py integration branches that were needed to run the AgentClinic and
Ternary Bonsai 2 9B work and the Localpowers baseline. The branches are
local. No branch or pull request was pushed.

## Branch state

| Repository | Worktree | Branch and commit | Local state |
| --- | --- | --- | --- |
| Satyrn Evals | `satyrn-evals/.worktrees/integration-agentclinic` | `integration/agentclinic-bonsai9b` at `7b8c13d` | Clean. Ahead of `origin/main` by the local fixes below. |
| Satyrn Agent | `satyrn-agent/.worktrees/integration-agentclinic` | `integration/agentclinic-bonsai9b` at `2cf74a3` | Clean. Ahead of `origin/main` by the Bonsai stack and local integration fixes. |
| ds4-py | `ds4-py/.worktrees/integration-agentclinic` | `integration/agentclinic-bonsai9b` at `fb813a8` | Clean. Matches the pinned commit used by Satyrn Agent. |

Related worktrees hold the individual cycles and prototypes. All Satyrn Evals
cycle work is merged into the integration branch. The original Satyrn Agent
spike stays on `experiment/agentclinic-satyrn-agent` at `fc89980` and was
adapted into the integration branch.

## Satyrn Evals integration fixes

### Integration stack before LP.2

| Area | Problem | Fix | Commit |
| --- | --- | --- | --- |
| Model profiles and multi-model runs (#47, PR #57) | One case could not run against a second model. Host and model state were mixed. | Split host and model profiles, thread the selected model profile through trials, retain model evidence, revalidate weights before each attempt, verify retained profile bytes, reject overflowing trace integers, and use model-neutral labels. Merged at `75221e7`. | `57f57fb`, `a0bb422`, `9545344`, `4114974`, `cc878e0`, `f26256a`, `65315fb`, `6e82654`, `e027e52`, `4a211b1`, `4a07649` |
| Darwin agent shell grants (PR #66) | The Nono Darwin sandbox did not grant the agent shell paths. | Grant the Darwin agent shell paths and add tests and path explanations. Merged at `1eec004`. | `e1c66a8`, `900307b` |
| Seeded agent environment (PR #67) | The seeded environment was not visible to agent shells. | Expose the seeded environment to agent shells. Merged at `4bcb9e3`. | `ece72aa` |
| Trace throughput and budget metrics (PR #68) | An agent that owns its model process had no throughput or budget trace events. | Accept `token_rate` and `budget_peak` events, harden trace metric events, reject overflowing integers, and document the contract. Merged at `af7294f`. | `82db32e`, `a393cc6`, `4a07649` |
| AgentClinic workshop cases | The integration branch needed the Phase 1 to Phase 4 app cases. | Add the complaints board, Add Complaint, and Resolve Complaint cases and the Phase 2 prompt fix. | `3813352`, `805cbd5`, `30d7436`, `c69b592` |
| Satyrn Agent harness spike | The harness had no `satyrn-agent` agent selection or model-profile adaptation. | Add the spike, adapt it to model profiles, update the workshop case, record the lock, and raise the trial request limit to 200 with a 1200 second timeout. | `25c5482`, `00439f1`, `2e7203a`, `99ac7e5`, `44d298b` |
| Ordered prompt sequences | Multi-phase cases need ordered prompts in one persistent session. | Support `inputs.prompts`, one persistent Pi session, one Satyrn Agent prompt-sequence file, prompt artifacts, and the quality fixes. | `8107982`, `9ebb4c6` |
| AgentClinic medium and hard suites | The two larger MIT suites were not on the integration branch. | Import both suites from `mellum-worker` commit `7d4576ec814335d333ce7acd38f1b10caf7726cb`. The hard migration check uses an offline `Migrations` shim over a temporary copy of `data.db`. | `67d101f` |
| ACP and trial records | The ACP entrypoint and trial results were not recorded on the integration branch. | Record the trial results, the ACP entrypoint state, and the Phase 2 and Phase 3 results. | `9944fc7`, `5f82015`, `67c9442` |

### LP.2 and LP.3 fixes

| Area | Problem | Fix | Commit |
| --- | --- | --- | --- |
| Verifier isolation (#29) | The hidden grader ran in the same process as the agent application. | Add an application sandbox and HTTP test interface. Keep the hidden grader outside the application grants. Migrate the first AgentClinic grader. Merge the branch and refresh the integration cases and manifest hashes. | `da2a443`, `e11cd8a` |
| Legacy AgentClinic graders | Five integration-only cases still imported `app` or `models` in the grader. | Migrate the workshop, medium, and hard graders to HTTP and static source checks. Read workspace files as data only. Approve the changed case hashes. | `48f6aec` |
| Same-UID `/proc` isolation (#33) | The base profile granted all of `/proc`, including same-UID environment data. | Replace the whole `/proc` grant with named runtime entries and use `/proc/driver` for Linux hardware grants. Add the profile test and the opt-in real Nono environment-read row. | `ddb6b9d` |
| Darwin quality gate (#64) | The Darwin `ty` check failed on Linux-only pidfd members. | Add explicit `Callable` type boundaries, centralize the test helper, and keep narrow `noqa` comments. Darwin and Linux checks pass. | `bcbea8f` |
| Pi JSONL converter (#61) | A raw Pi session could not become a sanitized recorded-session input. | Add `pi-session`, prompt extraction, provenance redaction, hash output, and private-data rejection. | `67af268` |
| DeepSeek review round 1 (#61, #29) | Quoted JSON credentials were not redacted. The session writer was duplicated. The request timeout was misleading. The pidfd boundary was repeated. The case schema missed interface constraints. | Redact quoted JSON credentials and share the writer. Fix the three minor items. Set aside the Linux-only real Nono row as Not graded. | `beb20a5`, `d60322f` |
| DeepSeek review round 2 (#61, #29) | Single-quoted credential placeholders were rejected as remaining credentials. The interface validation tests were incomplete. | Ignore placeholders in all quote styles and add the three negative interface tests. Set aside the Linux-only real Nono row as Not graded. | `61978aa`, `eb9b30e` |
| DeepSeek review round 3 (#61) | Quoted credentials with embedded quotes could leak. A stop failure was not a structured fault. IPv4 redaction accepted leading-zero octets. | Reject unmatched or mixed-quote sensitive keys. Wrap stop failures as provider faults. Reject leading-zero IPv4 octets and still redact `0.0.0.0`. Document the dotted-number limit. | `694322f`, `80ea082` |
| Lazy grader imports (#62) | A missing phase module caused pytest collection exit code 2 instead of a failed check. | State the lazy-import rule in the design and contributor guide and add the proof test. | `8063761` |
| Container host guide (#69) | Linux container requirements were not documented. | Document cgroup v2, GPU, driver, device-node, Nix, cache, and model-digest requirements. Add the RunPod note and the cgroup cleanup race row. | `c3814f8`, `fe8e652` |
| License and permission state (#63) | A published case could have no license or permission evidence. | Add structured license records and manifest publication state. Reject published cases without evidence. Mark the workshop cases `local-only` with `permission-pending`. Add ADR 0005. | `a42a60c` |
| Suite and prerequisite metadata (#65) | Cases had no suite grouping or prerequisite validation. | Add optional `suite` and `requires` metadata, prerequisite validation, `Registry.suite`, and `list-cases --suite`. Add ADR 0006. | `a4d98a6` |
| Model-neutral case contract (#47) | Workshop cases still used the `local-qwen` label. | Replace it with `local-gpu`, approve the hashes, and reject an inference-package revision mismatch in preflight. | `9b20727` |
| Prompt-sequence policy (#60) | The policy for skills, extensions, approvals, and timeouts was not recorded. | Add the specification, ADR 0007, authoring guide, artifact paths, disabled features, fixed Pi tool list, and timeout rules. | `ec60e48`, `a79a5a8` |
| Linux cgroup cleanup race (#71) | A cgroup could be removed while `cgroup.events` still reported `populated 1`. | Wait for both an empty `cgroup.procs` and `populated 0` before removal. Add regressions. | `6c81447` |
| Cleanup naming (#54) | Shared cleanup code used cgroup-specific names for both backends. | Use cleanup-neutral names and document the `CommandCleanup` contract. Linux and Darwin behavior is unchanged. | `2482ab8` |
| Satyrn Agent eval contract (#59) | The harness had no pinned Satyrn Agent version, version probe validation, or usage and offload trace mapping. | Pin `satyrn-agent` `0.1.0`, add optional host-profile toolchain paths, require the version probe in preflight, map usage and offload events, and qualify hardware from offload evidence. | `210cb6a` |
| Arm comparison report (#72) | There was no read-only comparison of arms, repeats, and cases. | Add `report --run-root`, grouping, aggregation, ranking, invalid-record rejection, and the report contract. | `5beb545` |
| Raw evidence index (#73) | Raw evidence had no hash index or retention record. | Add `evidence-index` with JSON Lines manifests, retention rules, ADR 0008, and the matching Localpowers policy. | `37771f8` |
| Step results and replay (#74) | Trials did not write step outcomes or support snapshot re-grading. | Write `steps.json`, run scripted prompt sequences with the substitute agent, and add `replay` with case-hash and model-profile checks. | `288026a` |
| Pax agent selection (#75) | The harness had no Pax selection path. | Add `run --agent pax` through the headless Satyrn Agent frontend, with shared sandbox, version, and trace handling. Prompt sequences stay unsupported with a clear error. | `85a146e` |
| Satyrn Agent telemetry (#101) | The harness needed `model_usage` and `offload_state` evidence. | Map `model_usage` to message usage, support `offload_state`, and update the trace contract and guide. | `ee9d896`, `0a18e00`, `527f313` |
| PrismML inference (#76) | Upstream llama.cpp `b9190` cannot load `Ternary-Bonsai-2-9B-PQ2_0.gguf`. | Add the `prism_llama_cpp` pin, accept either pinned inference revision, add `host-profile --inference-executable`, and document PrismML. Add ADR 0009. | `54f5476` |
| Inference preflight (deferred issue) | `qualify` does not load weights. Readiness waited about 300 seconds after the server had exited at model load. | Add `check-inference` to start the selected server and model in the inference sandbox, wait for health and offload evidence, then stop them. Detect an early server exit in the readiness loop and report the runtime diagnostic at once. Keep `qualify` model-free. Add the spec, plan, tests, glossary term, and operator guide. | `7141bb5` |

### Satyrn Evals verification

On the integration branch at `7b8c13d`:

- `pytest -q`: 655 passed, 21 skipped, 34 subtests passed.
- `prek run --all-files --show-diff-on-failure`: passed.
- `ty check --python-platform linux`: passed.
- `zensical build --strict --clean`: passed.

The Linux-only Nono enforcement rows were skipped on the Mac host as requested.
They still need a Linux host with `SATYRN_REAL_NONO=1` and a host profile.

## Satyrn Agent integration fixes

The integration branch merges the Bonsai 2.5 stack, the Bonsai 2 9B stack, the
TMPDIR session fix, and local integration work. The local branch is ahead of
`origin/main` by 199 commits, including merges and review fixes.

| Area | Problem | Fix | Commit |
| --- | --- | --- | --- |
| Bonsai 2.5 Metal and CUDA stack | The pinned agent and ds4 runtime did not support the Bonsai 2.5 Metal and CUDA graphs, native MTP, or the patch series. | Merge the Bonsai 2.5 Metal and CUDA stack that includes PRs #51, #52, and #90, with the review fixes and the kernel, sampling, identity, and memory fixes. Merged into the integration branch at `87d0926`. | Stack spans `a58c089` through `aabc228`; merge `87d0926` |
| Bonsai 2 9B support | The 9B PQ2_0 Metal checkpoint and PTQ1_0 CUDA checkpoint had no exact host profile, sampling profile, corpus, or live fixture. | Add the 9B design, baseline, corpus contract, exact host profile, PQ2_0 Metal path, serial-decode family, sampling profile, 64-token presence-penalty limit, CUDA PTQ1_0 support, and the Metal and CUDA review fixes. Merged into the integration branch at `87d0926`. | `0653cf3`, `3666cd8`, `930e8af`, `936621e`, `81f8ed9`, `086fcf9`, `5f9eec2`, `fef368b`, `273018d`, `ea7dbb5`, `6db5bcd`, `199f299`, `21c1b17`, `95ba862`, `aabc228` |
| Bonsai 2 9B memory and sampling fixes | Unified-memory accounting overestimated the 9B workspace. The sampling profile was stale after a think change. Test helpers missed short and excess generations. | Reduce the default 9B prefill workspace to 256 tokens, validate MPP fit with bounded pread blocks, recompute the sampling profile after think changes, and fix the test mismatch accounting. | `21c1b17`, `6aee5b8`, `0056b75`, `208d2b9` |
| TMPDIR session staging (PR #108) | Session payloads could exceed the default temporary directory limit. | Stage session payloads under `TMPDIR`, merge the fix, and renumber its patch to `patches/qwen35/0122-...` after the Bonsai patch stack. | `891818c`, `41a4a60`, `c523b3b` |
| Satyrn Agent ACP entrypoint | Pax ACP could not start through `satyrn-agent`. | Add `satyrn-agent acp`, launch Pax with the Satyrn extension, and remove the incompatible `--minimal` flag. | `31c7482` |
| Ordered prompt sequence | Satyrn Agent could not run a case prompt sequence in one process. | Add `--prompt-sequence-file`, validate the non-empty prompt list, stop on the first failure, and reject incompatible options. | `c24c392` |
| Version probe (#101) | The harness could not validate the pinned Satyrn Agent version. | Add `--version`, printing the package semantic version with empty stderr. | `f9d13fb` |
| Model usage trace (#101) | Eval traces had no per-request token usage from Satyrn Agent. | Emit `model_usage` events with `input`, `output`, and `totalTokens` after each model request. | `ff88b27` |
| Offload evidence (#101) | Eval traces had no accelerator offload evidence from Satyrn Agent. | Emit `offload_evidence` with backend, GPU name, model identity, and offload state for Metal and CUDA. | `def6d35` |
| Test-driver pax child cleanup (no issue) | The model-free pax banner test hung on macOS. `PaxTerminal.close()` killed only the pty child and then waited without a bound, so the pax child it started kept writing to a pty nothing read. | Kill the child process group with `killpg`, bound the wait with `WNOHANG` and a five second deadline, and document why. Test helper only, no production code. | `2cf74a3` |

The targeted Satyrn Agent tests for the version probe, usage events, and
offload events passed. The commit hooks passed. With the test-driver fix at
`2cf74a3`, the model-free suite completed with 646 passed in 25 seconds on
macOS; without it the pax banner test hung on `origin/main` at `f481b46`. The
live Linux CUDA trial was not run as requested.

## pydantic-ai

Fixes made while running Pax through ACP, which is how T3 runs the agent. They
live in the pydantic-ai fork line rather than in a Satyrn repository: Satyrn
Agent pins only `pydantic-ai-slim` at `rochecompaan/pydantic-ai@396e93f27`, so it
gets neither the harness shell change nor the ACP change; ds4-py pins
`pydantic-ai-harness[cli]`, `pydantic-ai-pax` and `pydantic-ai-slim` at the same
fork, so it gets both only after a pin bump or an upstream merge.

Local branch `fix/pax-acp-fixes` in the pydantic-ai worktree
`~/PycharmProjects/pydantic-ai/.worktrees/pax-acp-fixes`, two commits above
`origin/main` at `4d81a9c27e` (fetched 2026-12-26), nothing pushed, no PR open.

| Area | Problem | Fix | Commit |
| --- | --- | --- | --- |
| Shell command that removes the session workspace (no issue) | A shell command can delete the directory every command in the session starts in. The host workspace backend then reports the workspace gone, the shell tools let that end the run, and the ACP client shows only `Internal error`. Seen in the T3 thread "Multi-prompt PR", where the model ran `git worktree remove` on the worktree it was running in. | Refuse a command whose operands remove the workspace itself, as a `ModelRetry` naming the alternative. New check in `shell/_policy.py`, called from the three `ShellToolset` command paths, with tests and a `docs/harness/shell.md` line. Best-effort: `sh -c` gets past it. | `008ce2e227` |
| Missing workspace named in ACP (no issue) | The turn ended with `WorkspaceUnavailableError` out of the ACP v1 adapter, which the wire sends as JSON-RPC `-32603 Internal error`, so the client showed no cause. | Answer the turn with the workspace's own message, as the v2 adapter already does. One `except` clause and one helper in `experimental/acp/_common.py`. | `c2ad4c5593` |

Scheduled onto the same branch, not implemented: `pax acp` passes no
`session_store` to the ACP harness adapters (`cli/acp.py` has no occurrence of
it), so `sessions.db` holds no ACP conversation and `session/load` is never
advertised. The harness supports a `SessionStore` already; the in-process step
is `InMemorySessionStore()`, and durability needs schema for `StoredSession`
against `sessions.db`. Note that pax already has a different `SqliteSessionStore`
(`step_persistence.conversations`) over the same file.

No upstream pydantic-ai issue is open for either item. Per
[ADR 0004](../adr/0004-defer-github-issue-filing.md) no issue is filed until the
user asks; the gate answers live in the submission queue record.

## ds4-py

The integration worktree `ds4-py/.worktrees/integration-agentclinic` is at
`fb813a8`, the same commit pinned by Satyrn Agent. It has no local changes.
The ds4-py checkout has no license file at the root. Treat it as local prior
art and do not redistribute it without a recorded decision.

## Deferred issue records

No GitHub issue is open for these items. Record the issue here and file it
later when the user asks.

### Qualify model load before trials and fail fast on early server exit

- Repository: `satyrn-ai/satyrn-evals`
- Proposed title: `fix(harness): qualify model load before trials and fail fast on early server exit`
- Implemented on the local integration branch at `7141bb5`.
- Problem: `qualify` does not load model weights. The readiness loop waited
  about 300 seconds after the server had exited during model load.
- Required result: add `check-inference` to start the selected server and model
  in the inference sandbox, wait for health and offload evidence, then stop
  them. Detect an early server exit and report the runtime diagnostic at once.
  Keep `qualify` model-free. Add tests and operator documentation.
- Evidence: Satyrn Evals specification
  `docs/specs/2026-12-26-inference-preflight-design.md`, archived plan
  `docs/plans/archive/2026-12-26-inference-preflight.md`, and Localpowers
  [LP.3 baseline result](2026-12-25-lp3-baseline-results.md#harness-follow-up).
- Project rules: Satyrn Evals commit `7b8c13d` and Localpowers
  [ADR 0004](../adr/0004-defer-github-issue-filing.md) defer GitHub issue
  filing until the user asks. Satyrn Evals ADR 0010 requires user
  documentation between the spec and the plan.

### Give each verifier check a fresh application filesystem

- Repository: `satyrn-ai/satyrn-evals`
- Proposed title: `fix(verifier): give each check a fresh application filesystem`
- Raised by review round 2 on PR #85 (verifier isolation, #29) and declined
  for that PR.
- Problem: the application workspace copy and the application temporary
  directory are made once per proof or trial and reused by every check, so one
  check can change the state a later check sees and the outcomes can depend on
  order. The per-check restart removes process memory only.
- Required result: copy the pristine application workspace again, and empty the
  application temporary directory, before each application start, in the proof
  and in the trial. Change `verifier_paths()` and both lifecycles, and add a
  two-check regression that fails when state leaks between checks.
- Evidence: PR #85 review round 2, item R2-2, ruled decline-for-this-PR because
  PR #85 does not make the sharing worse and the spec does not ask for a fresh
  copy; the rule keeps a pre-existing problem out of the fix step.

## Open items and limits


- Upstream llama.cpp `b9190` does not load the Bonsai PQ2_0 checkpoint. The
  PrismML pin and host-profile override work around this. An unsupported model
  format is now caught by `check-inference`, and an early server exit fails
  fast with the runtime diagnostic. An upstream llama.cpp patch remains
  external work.
- One PrismML baseline trial ended `invalid` with `agent_exit_code: 125` and
  no error block. The trial is retained in the LP.3 result. The cause is not
  yet diagnosed.
- The Linux-only Nono verification rows and the live Linux CUDA Satyrn Agent
  trial were skipped. Docker is not part of the workflow.
- The three workshop cases are `local-only` with `permission-pending` state.
  The medium and hard suites record MIT provenance.
- The Satyrn Evals files `integration/agentclinic-bonsai9b.md` and
  `integration/agentclinic-bonsai9b.lock.json` still show older commits and
  test counts. Update them in the next Satyrn Evals record cycle.

## How to inspect the full history

From the integration worktrees:

```bash
git log --oneline --reverse origin/main..HEAD
```

The range contains 81 non-merge commits in Satyrn Evals and 173 non-merge
commits in Satyrn Agent. The Satyrn Agent range includes the Bonsai stack and
the local integration work.

Related records: [Satyrn Evals gap harvest](2026-12-25-satyrn-evals-gap-harvest.md),
[LP.3 baseline PrismML result](2026-12-25-lp3-baseline-prism-results.md),
`PATHS.md`, [development process](../sdd.md).
