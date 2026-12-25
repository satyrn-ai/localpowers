# Satyrn Evals gap harvest

Date: 2026-12-25

This record lists the Satyrn Evals and Satyrn Agent state that Localpowers
depends on. It maps each gap to its issue, its requirement, and a Localpowers
cycle.

## Repository state and licenses

| Repository | Path or worktree | Branch and commit | License |
| --- | --- | --- | --- |
| Satyrn Evals | `satyrn-evals` | `docs/reconcile-local-records` at `414ed8f01613d3bdf4c03010648cebc4da515748` | MIT, Copyright 2026 Satyrn AI |
| Satyrn Evals integration | `satyrn-evals/.worktrees/integration-agentclinic` | `integration/agentclinic-bonsai9b` at `67c9442` | MIT |
| AgentClinic workshop prototype | `satyrn-evals/.worktrees/agentclinic-workshop-case` | `prototype/agentclinic-workshop-case` at `30d7436` | MIT |
| Satyrn Agent harness spike | `satyrn-evals/.worktrees/agentclinic-satyrn-agent` | `experiment/agentclinic-satyrn-agent` at `fc89980` | MIT |
| Satyrn Agent | `satyrn-agent` | `main` at `642693dc2a03264b3ef9aa77106149c20d18fe06` | MIT, Copyright 2026 Satyrn AI |
| Satyrn Agent integration | `satyrn-agent/.worktrees/integration-agentclinic` | `integration/agentclinic-bonsai9b` at `c24c392` | MIT |
| ds4-py | `ds4-py` | `main` at `fae3980952a6f0c02dc6621fab991fbf1967f888` | No license file |
| ds4-py integration | `ds4-py/.worktrees/integration-agentclinic` | `integration/agentclinic-bonsai9b` at `fb813a8` | No license file |

The local `main` ref in `satyrn-evals` is at `14192fc` and is 30 commits
behind `origin/main`. Read the integration worktree before a new evaluation
cycle. The worktree commits are local evidence. Do not push or switch branches
in these worktrees.

The `ds4-py` checkout has no project `LICENSE` file at the root or in its
integration worktree. Two test fixture files named `LICENSE` exist under
`tests/fixtures/ds4-headers/`. Its origin is `github.com/rochecompaan/ds4-py`.
Treat it as local prior art and do not redistribute it without a recorded
decision.

## Integration worktree contents

The Satyrn Evals integration worktree at `67c9442` includes:

- Merged PR #57 multi-model runs, PR #66 Darwin shell grants, PR #67 seeded
  agent environment, and PR #68 trace throughput and budget events. It also
  merges PR #56 run-evals docs and PR #70 Darwin cleanup split.
- Ordered prompt sequences for `inputs.prompts`. The loader reads sorted
  Markdown prompts. Attempts write `prompts/NN.md` artifacts. Pi uses one
  persistent session with `--session-dir` and `--session-id eval`. Satyrn
  Agent uses one process with `--prompt-sequence-file`. Commits `8107982` and
  `9ebb4c6` hold the implementation, tests, and quality fixes.
- Three AgentClinic workshop cases:
  `agentclinic-workshop-01-complaints-board`,
  `agentclinic-workshop-02-add-complaint`, and
  `agentclinic-workshop-03-resolve-complaint`. Each has a workspace, grader,
  baselines, and an approved manifest entry.
- Imported MIT AgentClinic medium and hard suites from `mellum-worker` commit
  `7d4576ec814335d333ce7acd38f1b10caf7726cb`. Medium has 4 prompts and 18
  checks. Hard has 11 prompts and 34 checks. Both have MIT provenance and a
  `SUITE-LICENSE` file.
- A Satyrn Agent spike adapted to model profiles, the `satyrn_agent_trace.py`
  trace adapter, and `sandbox/model_profile.py`. The host profile and model
  profile are separate.
- The integration lock file and record, the trial results for the Bonsai
  workshop, and the Phase 2 and Phase 3 trial records.

The Satyrn Agent integration worktree at `c24c392` adds the
`satyrn-agent acp` entrypoint through the Pax launcher and entrypoint. It
strips the `acp` token, launches Pax in ACP mode with the Satyrn extension, and
removes the incompatible `--minimal` flag. It also adds prompt sequence support
with `--prompt-sequence-file`. The ds4-py integration worktree at `fb813a8`
has no local changes.

## Gap and port map

All issues below were open on 2026-12-25. `#68` is an open pull request, not an
issue.

| Gap | Issue or PR | State | Requirement | Localpowers cycle |
| --- | --- | --- | --- | --- |
| Verifier isolation and hidden-grader protection | [satyrn-evals#29](https://github.com/satyrn-ai/satyrn-evals/issues/29) | Open | Run the agent application and hidden tests in separate processes or sandboxes. Keep the grader tree outside the agent read grants. Add hostile-application regressions. | LP.3 trusted baseline |
| Same-UID process environment reads | [satyrn-evals#33](https://github.com/satyrn-ai/satyrn-evals/issues/33) | Open | Narrow the Nono `/proc` grants and make sure that the agent cannot read `/proc/<harness-pid>/environ`. Evaluate a separate UID if narrowing fails. | LP.3 trusted baseline |
| Darwin quality gate | [satyrn-evals#64](https://github.com/satyrn-ai/satyrn-evals/issues/64) | Open | Make `prek run --all-files` pass on Darwin without hiding Linux type errors. | LP.2 gap workstream |
| Container host guide | [satyrn-evals#69](https://github.com/satyrn-ai/satyrn-evals/issues/69) | Open | Document Linux container host requirements, GPU floors, driver paths, device nodes, Nix setup, cache paths, digest steps, and the cgroup cleanup symptom. | LP.2 gap workstream |
| Satyrn Agent support and headless metadata | [satyrn-evals#59](https://github.com/satyrn-ai/satyrn-evals/issues/59), [satyrn-agent#101](https://github.com/satyrn-ai/satyrn-agent/issues/101) | Open | Add `satyrn-agent` as a selectable agent. Add `--version`, token usage, stable event kinds, and offload evidence. Define the host profile toolchain path. | LP.2 gap workstream |
| Pax agent support, host profile, trace adapter, and ACP path | New Satyrn Evals cycle, related [satyrn-agent#54](https://github.com/satyrn-ai/satyrn-agent/issues/54) | Proposed | Add a Pax host profile, sandbox contract, trace adapter, and ACP launch path. | LP.2, LP.5 |
| Prompt sequences and policy for skills, extensions, and approvals | [satyrn-evals#60](https://github.com/satyrn-ai/satyrn-evals/issues/60) | Open | Support an ordered prompt sequence or one prompt in a case. Record each prompt and response state. Define the skill, extension, approval, and timeout policy. | LP.2, LP.3 |
| Pi JSONL session converter and sanitizer | [satyrn-evals#61](https://github.com/satyrn-ai/satyrn-evals/issues/61) | Open | Convert one Pi JSONL session into a sanitized recorded-session input with hashes and redaction. Reject a remaining credential, home path, email, or IP address. | LP.2 gap workstream |
| Lazy import rule for phase graders | [satyrn-evals#62](https://github.com/satyrn-ai/satyrn-evals/issues/62) | Open | State the rule that a hidden grader imports a workspace module lazily inside the test or helper. Add a proof that a missing phase module reports failed checks, not collection code 2. | LP.2, LP.3 |
| Case license and permission state | [satyrn-evals#63](https://github.com/satyrn-ai/satyrn-evals/issues/63) | Open | Define license and permission states. Reject a published case with no evidence. Keep a local prototype local-only with pending permission. | LP.2, LP.3 |
| Suite grouping and dependency metadata | [satyrn-evals#65](https://github.com/satyrn-ai/satyrn-evals/issues/65) | Open | Decide where suite membership and a prerequisite case id live. Keep existing case ids and hashes stable. | LP.2 gap workstream |
| Multiple models and repeated arms | [satyrn-evals#47](https://github.com/satyrn-ai/satyrn-evals/issues/47) | Open | Run one unchanged case against multiple pinned model selections. Remove `metadata.model` from the case and use a neutral hardware label. | LP.2, LP.3 |
| Trace throughput and budget metrics | [satyrn-evals#68](https://github.com/satyrn-ai/satyrn-evals/pull/68) | Open PR | Add `token_rate` and `budget_peak` trace events for an agent that owns its model process. | LP.2 gap workstream |
| Arm matrix, repeat comparison, and decision report | New Satyrn Evals cycle | Proposed | Compare arms, repeats, and cases with a decision report. | LP.2, LP.3 |
| Step success, scripted-model workflow test, and snapshot replay | New Satyrn Evals cycle | Proposed | Report per-step success, test workflows against a scripted model, and replay from a snapshot. | LP.2, LP.4, LP.5 |
| Raw evidence index and retention policy | New Localpowers and Satyrn Evals cycles | Proposed | Index and retain raw evidence outside Git with hashes and a retention rule. | LP.1, LP.2 |

## Integration coverage and dependencies

- PR #57 and the model-profile work cover the model selection part of #47 on
  the integration branch. Issue #47 is still open.
- Commits `8107982` and `9ebb4c6` cover the prompt sequence part of #60 on the
  integration branch. The skill, extension, and approval policy in #60 is
  still open.
- The integration branch includes the Satyrn Agent spike and the ACP entrypoint
  in `satyrn-agent`. Issue #59 is still open because the stack is local and the
  live acceptance run is pending.
- PR #68 is merged into the integration branch at `af7294f`. The pull request
  is still open against `main`.
- The integration branch merges PR #56 run-evals docs, PR #66 Darwin shell
  grants, and PR #70 Darwin cleanup split. Issue #64 stays open until the
  Darwin gate passes. Issue #69 adds container host coverage to the same guide.
- The AgentClinic workshop cases on the integration branch use an unlicensed
  workshop source. Issue #63 records the open permission state.

## Notes for LP.2

- Open each gap as its own Satyrn Evals issue or move an existing issue through
  review. Do not close an issue from a Localpowers branch.
- Read the integration branch before a new evaluation cycle.
- Do not push any integration worktree or branch without user approval.
- Keep the raw evidence policy in Satyrn Evals and Localpowers the same.
- The Satyrn Evals gaps come from the same prior-art work. Link the Localpowers
  record in each new issue.

Related records: [Tinypowers harvest](2026-12-25-tinypowers-harvest.md),
[Pydantic and ACP harvest](2026-12-25-pydantic-acp-harvest.md),
[AgentClinic harvest](2026-12-25-agentclinic-harvest.md),
`ROADMAP.md`, `PATHS.md`, [development process](../sdd.md).
