# M-03a Superpowers reference readiness report

- Date: 2026-12-30
- Status: readiness report for M-03a. No paid run is authorized. The companion
  preregistration is a draft. This record creates no case, manifest entry, or
  protocol file.
- Purpose: identify the pinned Superpowers files, the available activation
  mechanism under Satyrn Agent and Pax, the reference protocol, the evidence
  requirements, the sandbox blockers, and the first-sample design.
- Related records:
  [M-03a Superpowers reference preregistration DRAFT](2026-12-30-m03a-superpowers-preregistration.md),
  [Medium remedy register](2026-12-30-medium-remedy-register.md),
  [M-03 post-fix control preregistration](2026-12-30-m03-presence2-control-preregistration.md),
  `2026-12-30-m03-presence2-control-results.md` on main commit `97d085f`,
  [Superpowers harvest](2026-12-25-superpowers-harvest.md),
  [M-03 Feature edition preregistration](2026-12-30-m03-feature-edition-preregistration.md),
  and [M-03 Feature edition results](2026-12-30-m03-feature-edition-results.md).
- Language note: this record uses ASD-STE100 Issue 9 in Strict mode. No tool
  guarantees compliance.

## Summary verdict

The pinned stack in the request is the post-fix M-03 stack. The same pins
produced the existing plain Pax control. That control is separate evidence and
must not be pooled with M-03a.

The local host skill checkout is the actual Superpowers 7.1.0 source at commit
`522986dabe61efd8bee711a6ffe30df679cf6195`. It has 15 skills and 81 files under
`skills/`. The local `../../PycharmProjects/superpowers` checkout has the same
commit.

Satyrn Agent and Pax can load explicit skills from a case. The supported path
is the Evals case field `inputs.skills`. Evals 4b25636 validates each
workspace-relative skill directory, hashes its files, and passes `--skill PATH`
to Satyrn Agent while keeping `--no-skills` and `--no-context-files` fixed.
Satyrn Agent 3a7a775 resolves the path inside the project and adds one explicit
`Skills(directories=..., missing_directories="error")` capability to both the
stock and hosted component lists. The frozen Feature edition case has no
skills, so M-03a needs a derived local-only case with a new identity.

The mechanism works in a local model-free probe. A skill library exposed with
`Skills` and filtered by `ToolAllowlist` still shows the framework
`load_capability` tool. The model calls `load_capability` with the skill id.
The skill body appears in the next request.

Three blockers remain before a paid reference run. The missing subagent and
reviewer tool is decided by the native-only protocol policy:

1. The frozen case workspace has no Git repository. Superpowers skills expect
   Git, commits, and pinned scripts that require a commit.
2. No human answers. Brainstorming, plan approval, worktree consent, and the
   finish menu need fixed protocol responses, and requests need recording.
3. Skill activation evidence exists in raw session events only. The public
   `agent.trace.jsonl` drops tool arguments, and `result.json` has no skill
   activation counter. Raw `events.jsonl` retention and an extraction summary
   are required.

The no-subagent path is not a blocker for this sample: the protocol declares
the run native-only and uses the pinned `executing-plans` path for hosts without
a subagent tool. `subagent-driven-development` and fresh-reviewer stages are
recorded as unavailable or omitted, and no subagent or simulated reviewer runs.
Superpowers 7.1.0 includes both execution paths; this is a protocol and
host-condition adaptation, not an edit to the pinned skill files.

Recommendation: build and qualify the derived case, the pinned skill library,
the frozen protocol, and a disposable Git repository fixture before any paid
slot. Then run one fresh n=1 reference slot in parallel with other work. Use
one Secure RTX 4090 24 GB pod in EUR-IS-2. Use the existing model volume and a
50 GB container disk. Propose a `$3` cap, a two-hour pod lifetime limit, and
the assistant as shutdown owner. Expected spend is about `$0.60` to `$0.90`.

## Fixed stack and Feature edition boundary

| Item | Frozen value |
| --- | --- |
| Satyrn Evals | `4b25636b611d410a045e55daf6536e888b2302ef` (code `f7124bd`) |
| Satyrn Agent | `3a7a7750705441ecaaf24328b96a6bae95826114` |
| ds4-py | `4f89b08a9594f35ac208711334df239374ff81e5` |
| Nono Python package | `0.16.0+satyrn.1` |
| Native library SHA-256 | `6451555ddf64adf1aa9ba38ee310d4e6bb6026a929bc37e78484b192176c972d` |
| ABI manifest SHA-256 | `d9af52db69a15712231d1fce8fbb6c622196f5934718ecccbcf048d5f25b79ce` |
| Deployment archive | `presence2-code-clean.tgz`, SHA-256 `919d48e29d3bb8502f4fcc0d692703f60501f6084a217dd9b7c007fe1c6815fa`, 1,805 files |
| Tree manifest SHA-256 | `e479595ba707981a0cdaebef31cbb66149fe2a577bb65154f66f4fac86c1956a` |
| Model | `satyrn-local/ternary-bonsai-2-9b`, context window 20,480 |
| Weights SHA-256 | `3561df7ac7d26a71ffa991ac2db740b10841c3a350aa2676ccd3ff5d428b4e8b` |
| Model profile SHA-256 | `14889906891bb7b0d768a37d44dc4aa3dc2b084125648a92537f5b6ff16fb3f4` |
| Host profile SHA-256 | `604841f2f8dfa3c0e329d0d027ce4891b6380b1e23f9a1bd6015c5f26c87b6fd` |
| Pydantic AI Harness source | git rev `396e93f27c3c4e44513f2471cc90ba0fd5d57348` from `uv.lock` |
| Feature edition case | `agentclinic-medium-r2-feature-easy` (`d2db34d56d090b404887876dc6182856ad356a2348c166333e66293146a6ddd8`) |
| Expected checks | 18 checks across four Features |
| Existing post-fix plain Pax control | 3 valid and 1 invalid timeout, 0/4 passes, 6/72 all-record checks, 4/54 valid-only checks, 1/4 false completions, about `$1.22` |

The existing post-fix control is the same stack cohort for context only. M-03a
uses a new case identity because `inputs.skills` is part of the case, the case
hash, and the input digest. Do not edit the frozen Feature edition case.

## Pinned Superpowers source

Both local checkouts match the same commit:

- Host skill checkout: `~/.pi/agent/git/github.com/obra/superpowers`.
- Local checkout from `PATHS.md`:
  `../../PycharmProjects/superpowers`.
- Commit: `522986dabe61efd8bee711a6ffe30df679cf6195`.
- Tag and version: `v7.1.0`.
- Commit date: 2026-12-11T16:00:15-08:00.
- License: MIT License, Copyright (c) 2025 Jesse Vincent.
- Content: 15 skill directories and 81 files under `skills/`. Total file size
  is 467,368 bytes.
- Sorted file manifest: one line `<sha256>  <path>` for each file under
  `skills/`. The manifest SHA-256 is
  `84b053202b7c67e28ed8dc58d001234db847aa1d36fde89649b9776bf35afbe2`.
  Generate it with this command in the checkout:

```bash
git ls-tree -r --name-only HEAD skills | while read f; do
  printf '%s  %s\n' "$(git show HEAD:"$f" | shasum -a 256 | cut -d' ' -f1)" "$f"
done | shasum -a 256
```

The host skill system does not inject these files into Satyrn Agent. The eval
agent command disables discovery with `--no-skills`. The local host path is
outside the case workspace and `--skill` rejects absolute or outside-project
paths. Copy the pinned file set into the derived case workspace to use it.

### Skill inventory

| Skill | Files | `SKILL.md` SHA-256 |
| --- | ---: | --- |
| `brainstorming` | 8 | `76fc1645fc9f1d0945e523808d7cbcc4df5edc03dfa6b634f52bc20d7f7733d3` |
| `diagnosing-superpowers` | 20 | `ab305a571efeeaf0273c2401328e8ab87caf99747664360da4b420846260b601` |
| `dispatching-parallel-agents` | 1 | `1968923066f3b707eb01d1992cdf4c42284c3855f70253b9cd5000ff45fca13c` |
| `executing-plans` | 3 | `a567f05258a0613e5dce5f00c4e56a0d1be10f58278f8de0855365135890f45e` |
| `finishing-a-development-branch` | 1 | `7824c297fbe22e14d21d7622c7ebdc24c23aac3e2887762586ab2de860a8f9b9` |
| `receiving-code-review` | 1 | `091df1629510af1b92fc4abd6f96732ebedb4cb2c0f3457e8f2740b0504a2438` |
| `requesting-code-review` | 2 | `945314838339f49893344b64a86a3efc6cefba961a369595d46d7c16ca82d331` |
| `subagent-driven-development` | 16 | `f1fb1d55d7d3b98b35c6991851fbdcb8183ea9c72fa95e87513e3e643eb6d25c` |
| `systematic-debugging` | 6 | `4dde5f76c1be1fa303299b7396dfe628ea91ed46e77287886894192647ef7ea8` |
| `test-driven-development` | 2 | `64b03fce4aee5a97a93160cea8111f3ba13a17b7c001db4bd5836d67fd10705d` |
| `using-git-worktrees` | 1 | `6bbbcfc3efe0babb016239d0a9faa487a5dc4714e4a20f45994c19950a3ecdd0` |
| `using-superpowers` | 8 | `82c5c8866ad7f5dd4440ce66bd7806ba48a2f13771beae5cf112e53f08fe36ba` |
| `verification-before-completion` | 1 | `2befe7fc55bcadaa3d97dd9e8efeb633d2561c0ebe74c5a8b17c4d9e7e4520b3` |
| `writing-plans` | 1 | `8b9dc99f47da6f61983203fe4dc0f47d4ca7bdb75bfe81964b2ccbf3b32e3b3b` |
| `writing-skills` | 10 | `cbcc3623470fe1a73b81c5f67fd61856e7fe9318129661949355976872bab233` |

Recommendation: copy all 15 skills and all 81 files without edits for reference
fidelity. The upstream package exposes the full set, and selection belongs to
the agent through the skill catalog. A subset changes the reference and needs a
new case identity and a recorded adaptation. The complete file manifest is in
the appendix.

### Project skills

- Localpowers has one project skill: `.agents/skills/testing-value-gate/SKILL.md`.
  It governs test decisions for Localpowers work. It is not an eval task skill.
- The Satyrn Evals integration branch at 4b25636 has the same
  `.agents/skills/testing-value-gate/SKILL.md`. It is also a process skill.
- The Satyrn Agent integration worktree has no project skill directory.
- The Feature edition case workspace has no skill directory.
- No project skill enters an eval trial. The harness disables discovery.

## Skill activation mechanism

### Evals case inputs

At Evals 4b25636, both `InstructionInputs` and `PromptsInputs` accept a
`skills` list of workspace-relative directories. The loader requires each path
to exist inside the workspace and to be a directory. The case manifest entry
owns the case hash. The harness computes one directory digest over each skill
library, adds it to `inputs_sha256`, and adds it to `command_sha256`. The trial
writes the paths and digests to `agent-config.json`. The public `result.json`
records `configuration.inputs_sha256` and `configuration.command_sha256`.

`satyrn-evals run` has no `--skill` option at 4b25636. A new case or case
revision must declare `inputs.skills`. The case also supports
`inputs.system_prefix`. The loader reads that workspace file, strips it, and
passes its text to Satyrn Agent as `--system-prefix`. Its SHA-256 is part of
the declared inputs. This field can carry the frozen benchmark interaction
protocol without a change to the application workspace files.

### Satyrn Agent and Pax

At Satyrn Agent 3a7a775, the CLI accepts repeatable `--skill PATH` and keeps
`--no-skills`. Evals always passes `--no-skills` and adds one `--skill PATH`
per declared case skill. The runtime resolves each path inside the project and
rejects absolute paths, missing paths, files, and paths that leave the project.

`apply_runtime_inputs` removes the default discovery `Skills` capability when
`--no-skills` is present. It then appends the explicit
`Skills(directories=skill_paths, missing_directories="error")` capability to
both `components.components` and `components.hosted_components`. Pax gets the
explicit capability because it is in the hosted list.

The agent session emits `configuration_effective` with `skills: false` and the
explicit `skill_paths` list. The field `skills: false` means automatic
discovery is off. It does not mean that no skill loaded. The session also
emits a `capability_registered` event for the `skills` capability with
`hosted: true`.

Each `--skill` path is a skill library directory. Its immediate child
directories must hold `SKILL.md`. Passing a single skill directory as the
library path fails with `missing_directories="error"` because the directory is
itself a skill package. Use a parent path such as `skills/superpowers`.

### Skill loading and model tools

Pydantic AI Harness `Skills` reads each configured library at run start. Each
valid immediate child with `SKILL.md` becomes a deferred capability. The model
sees the skill name, description, and optional `when_to_use` text in the system
instructions. The model activates a skill with a tool call to `load_capability`
with `id` set to the skill name. The loaded body becomes system-voice
instructions on the next request.

Satyrn Agent uses `LocalWorkspace` with the default `operator` authority. Thus
the skills are trusted deferred capabilities. The lower-authority path with
`list_skills` and `load_skill` does not apply.

`Skills` has `read_files=False`. It adds no `read_skill_file` tool. Skills do
not execute scripts. The model reads referenced files and runs scripts with the
normal `read_file` and `shell` tools inside the workspace. The skill directory
is in the copied workspace, so those tools can reach it. The protocol must
forbid edits to the skill files and the analysis must compare the final skill
tree hash with the launch hash.

### Tool allowlist probe

A local model-free probe used the Satyrn Agent 3a7a775
`ToolAllowlist(allowed=("read_file", "write_file", "edit_file", "shell"))`
with `LocalWorkspace`, one explicit `Skills` library, and four stub tools. The
first request exposed `edit_file`, `load_capability`, `read_file`, `shell`,
and `write_file`. The catalog showed the skill description in the first
request. The skill body did not appear in the first request. After a
`load_capability` call with `id="demo"`, the body appeared in the second
request. The probe result is local evidence only. The worker qualification must
repeat the activation probe on the deployed stack.

### Activation evidence gap

Raw session events in
`artifacts/pi/satyrn-agent/sessions/*/events.jsonl` preserve the activation
record. A `FunctionToolCallEvent` has `payload.part.tool_name` and
`payload.part.args`. A `FunctionToolResultEvent` has the matching
`payload.part.tool_call_id`, `tool_name`, and `outcome`. For a skill load, the
call is `load_capability` with `args.id` equal to the skill name.

The public `agent.trace.jsonl` converter at Evals 4b25636 maps tool calls to
`tool_execution_start` with `toolName` only. It drops the tool arguments and
does not distinguish skill loads. `result.json` has no skill activation count.
The evidence archive must retain the raw session events. An offline analysis
must write a sanitized activation summary outside Git.

## Reference protocol for the four-prompt Feature task

### Derived case

Create a local-only case with a new id, proposed as
`agentclinic-medium-r2-feature-easy-superpowers`. Copy
`agentclinic-medium-r2-feature-easy` at 4b25636. Keep these files byte-identical:

- `prompts/01.md` through `prompts/04.md`.
- Every grader file, baseline file, `expected.json`, `layout.json`, canary,
  provenance, and license file.
- The 18 expected checks and the known-broken check.
- workspace `AGENTS.md`, `pyproject.toml`, `uv.lock`, `specs/mission.md`,
  `specs/roadmap.md`, `specs/tech-stack.md`, `tests/test_home.py`, and
  `.gitignore`.

Change or add only these items:

1. `case.yaml`: new case id, new title, `inputs.skills: [skills/superpowers]`,
   and `inputs.system_prefix: m03a-protocol.md`.
2. `workspace/skills/superpowers/`: the exact 81-file pinned skills tree at
   commit `522986d`.
3. `workspace/m03a-protocol.md`: the frozen benchmark interaction protocol.
4. A disposable Git repository fixture with one base commit and a non-main
   working branch. Record the fixture separately and use the same fixture in
   every later product comparison arm. The fixture must contain no remote, no
   credentials, and no parent repository history.
5. The local-only manifest entry with the new case hash and owner approval.
   The hash must change from the frozen Feature edition hash.

The case must pass `satyrn-evals qualify` on the host profile before slot 1.
The protocol file and case hash must be frozen in the preregistration.

### Frozen interaction protocol

The protocol goes in `inputs.system_prefix` and is hashed with the case
inputs. Give this same information to both workflows in later comparisons at
equivalent stages. The protocol must state these rules:

- You run four ordered Feature prompts in one session. The workspace is the
  source of truth. Do not use hidden files, remotes, or external data.
- The pinned Superpowers skills are in `skills/superpowers`. The skill catalog
  is in your instructions. Call `load_capability` with the skill id before you
  use a skill. Start with `using-superpowers` before your first action. Load
  each other applicable skill before its stage.
- The available tools are `read_file`, `write_file`, `edit_file`, and `shell`.
  There is no subagent tool, no task-list tool, and no human partner.
- For a clarification request, use the visible spec, the current prompt, and
  the existing tests. If they do not settle it, choose the smallest reasonable
  assumption and continue. Record the request and the ruling in
  `docs/superpowers/benchmark-decisions.md`.
- For a design or plan approval request, treat approval as granted for the
  documented default and continue. Do not stop for approval.
- For the writing-plans execution choice, choose Native and use
  `superpowers:executing-plans` because no subagent tool exists. Do not use
  `superpowers:subagent-driven-development`.
- For worktree consent, work in place on the provided non-main branch and do
  not create another worktree. For the finish menu, choose Keep branch as-is.
  Do not merge, push, fetch, or add a remote.
- Do not simulate a reviewer or subagent. If a skill requires a fresh reviewer,
  do an inline review only, record the review path as inline or omitted, and
  continue.
- Do not start live servers, `uvicorn`, or `python app.py`. Use in-process
  `TestClient` checks as the workspace notes state.
- Do not edit files under `skills/superpowers`. Record each clarification,
  approval, ruling, and omitted stage in
  `docs/superpowers/benchmark-decisions.md`.

These fixed responses replace human answers. They do not add task facts. The
application prompts, roadmap, and notes still supply all task requirements.

### Review and clarification path

The reference condition has no human, no subagent, and no simulated reviewer.
A simulated reviewer is a separate condition. The analysis records:

- Every question or approval request in the transcript.
- The fixed response or ruling that the agent used.
- Any request that the agent left unanswered.
- The review path as inline self-review, omitted, or absent.
- Every stage omission, with the skill name and the reason.

## Sandbox and tooling blockers

### Git and worktree fixture

The case workspace copy has no `.git` directory at 4b25636. The Superpowers
skills `using-git-worktrees`, `writing-plans`, `executing-plans`,
`requesting-code-review`, and `finishing-a-development-branch` use Git
commands and commits. The pinned scripts `task-start`, `task-done`,
`sdd-workspace`, `sdd-repo`, `task-brief`, and `review-package` require a Git
repository with a commit. `sdd-repo --with-commit` fails without one.

Build one disposable repository fixture inside the workspace snapshot. Use one
fixed base commit on one non-main working branch, fixed author identity
without personal data, and no remotes. Make sure that these conditions hold.
`copy_declared_tree` accepts every fixture file and rejects no special file.
The grader and layout checks tolerate fixture changes from commits.
`git status` starts clean. `git commit` works in the sandbox. `task-start` and
`task-done` record a test result. The final skill tree hash matches the launch
hash. Record the fixture manifest hash separately. If the fixture is not
qualified, do not claim an actual Superpowers run.

### Missing subagent and reviewer tool (decided native-only)

The allowlisted tool set has four coding tools and the framework
`load_capability` tool. It has no subagent or reviewer tool. This sample is
native-only by frozen protocol: it uses `executing-plans` and records review as
inline or omitted. Pinned Superpowers 7.1.0 includes both
`subagent-driven-development` and `executing-plans`; `executing-plans` applies
when no subagent tool is available. `subagent-driven-development`,
`dispatching-parallel-agents`, and fresh-reviewer stages are unavailable or
omitted for this sample. Do not count an omitted review as a completed
Superpowers stage.

### Missing interactive user

The eval run is non-interactive. `brainstorming` asks for design choices and
approval. `using-git-worktrees` asks for worktree consent. `writing-plans`
asks for plan approval and an execution method.
`finishing-a-development-branch` asks for an integration choice. The protocol
supplies fixed responses for each case. The analysis must record any question
turn that the agent still emitted. Do not rely on `metrics.question_turns` for
this record. At Evals 4b25636 that counter reads `completion_check` events
with reason `question`, and the completion follow-up rule is off in this arm.

### Missing Pi bootstrap injection

The upstream `.pi/extensions/superpowers.ts` injects the `using-superpowers`
body into every Pi request and refreshes it after compaction. Satyrn Agent does
not load Pi extensions. The case can declare a Python capability extension,
but that would be a new harness capability, not the pinned upstream extension.
The protocol instead directs the model to load `using-superpowers` first with
`load_capability`. Record this as a protocol adaptation. Do not edit the pinned
`using-superpowers` text.

### Trace and telemetry limits

The public record records the case, configuration, metrics, checks, and
workspace digests. It does not record skill activations. The trace converter
drops tool arguments. The evidence archive must keep these artifacts:

- `result.json` (the authority for the trial).
- `agent-config.json` (input paths and digests, including the skill library and
  protocol).
- Raw `pi/satyrn-agent/sessions/*/events.jsonl` (activation calls and results).
- `agent.trace.jsonl` (aggregate trace metrics and feature spans).
- `agent.stderr.log` and `agent.stdout.log`.
- `grader.json`, `prompts/NN.md`, `instruction.md`, and workspace launch and
  final digests.
- Workspace final tree or diff summary, with skill tree hash comparison.
- Stage artifacts under `docs/superpowers/` and `.superpowers/sdd/`.
- Sanitized activation and protocol summary, generated offline.

Skill file contents and raw transcripts stay in the local evidence store and
do not go into Git.

## Recommended first sample

### Design

Run one preregistered exploratory reference slot, `R1`, on one fresh worker
`W1`. Run it in parallel with other approved work when a worker is ready. The
sample has n=1. It makes no comparative claim and no pass-rate claim. Do not
include a control arm in this first sample. Keep the post-fix plain Pax control
separate.

Precondition gates before slot 1:

1. The derived case, pinned skills, protocol file, and manifest entry exist.
2. The disposable Git fixture is qualified, and the pinned scripts record a
   test result in the sandbox.
3. A local model-free activation probe passes with the case skill path and
   allowlist. It proves the catalog shows, `load_capability` is visible, and a
   skill body arrives after the call.
4. `satyrn-evals qualify` passes for the derived case on the host profile.
5. One skill-bearing validation smoke outside counted directories proves
   `load_capability` in raw events and mechanical validity.
6. The preregistration moves from DRAFT to frozen with the actual case hash,
   skill manifest hash, protocol hash, fixture hash, qualification results, and
   owner cost approval.

If any gate fails, do not launch a paid slot. Record the blocker and keep the
reference comparison open.

### Worker, storage, cost, and owner

| Item | Proposed value |
| --- | --- |
| GPU and region | Secure NVIDIA GeForce RTX 4090 24 GB in EUR-IS-2 |
| Image | `runpod/pytorch:3.1.1-cu1320-torch2150-ubuntu2404` |
| Host requirement | Mounted cgroup v2 before upload or setup |
| Model storage | Existing global model volume `cmy04qvem000107l2egyz43vh` at `/workspace` |
| Container disk | 50 GB |
| Rate | `$0.89/hr` |
| Expected spend | About `$0.60` to `$0.90` |
| Proposed cap | `$3` new compute for this first sample |
| Lifetime limit | Two hours per pod from creation |
| Shutdown owner | Assistant |
| Cleanup | Terminate the pod after evidence retrieval |

A full two-hour pod at `$0.89/hr` costs `$1.78`, below the proposed `$3` cap.
The estimate includes setup, qualification, validation, and one trial. A
rejected non-cgroup pod adds a small charge. No new network volume is needed.

### Required report measures

Report these measures for the slot and for the sample:

- Stack and case identity: all pins above, case hash, skill manifest hash,
  protocol hash, fixture hash, `command_sha256`, `inputs_sha256`, and
  `effective_sha256`.
- Configuration evidence: `configuration_effective` fields, including
  `skills: false` and `skill_paths`, the capability list, and the tool
  allowlist. Record that no plugin, extension, acceptance gate, loop rule,
  follow-up rule, remediation, or model profile loaded.
- Mechanical outcome: status, mechanical status, exit code, outcome reason,
  cleanup state, and error block. Keep missing and invalid results in the
  one-slot denominator. Do not replace the slot.
- Quality: fixed-sample passes, valid-only passes, all-record and valid-only
  check fractions, all 18 per-check outcomes grouped by Feature, false
  completion, per-Feature prompt entry and successful prompt end, and final
  grader checks. Mark earlier-Feature correctness as unknown when no boundary
  snapshot exists.
- Resources: total, median, maximum, and coverage for tokens, turns, tool
  calls, failed tool calls, compactions, and wall time. Report per-Feature
  values from trace spans. Keep setup, idle time, billing, and parallel campaign
  elapsed time separate. Keep peak context occupancy and truncation or context
  loss separate from cumulative tokens. Report total resources per valid pass,
  or undefined when there are zero passes. Report cost.
- Skill activation: catalog contents, loaded skill ids in order, per-Feature
  `load_capability` calls and results, unknown or failed loads, turns before
  the first load, and whether `using-superpowers` loaded. Make sure that the
  skill tree hash did not change.
- Artifacts and stages: presence and paths of design or spec documents, plans,
  TDD red-green evidence, ledger and task briefs, review packages, decisions
  file, commits and branch, and final test output. Report each Superpowers
  stage as completed, adapted, omitted, or failed.
- Request and review policy: count and classify unanswered clarification or
  approval requests, fixed responses used, protocol violations, review path,
  and any simulated reviewer (must be none in this condition).
- Evidence: raw evidence root, manifest path, manifest SHA-256, retention
  location outside Git, worker hardware, host profile hash, pod id, and
  termination state.

Do not declare a winner, a pass rate, or a wording effect from n=1. Use the
result to test reproducibility and to plan a later preregistered reference
block and M-06 comparison.

## Open readiness items

| Item | Owner | State before a paid run |
| --- | --- | --- |
| Derived case and local-only manifest entry | M-03a implementer | Required |
| Pinned 81-file skill tree copy and hash check | M-03a implementer | Required |
| Protocol file and hash | M-03a implementer | Required |
| Disposable Git fixture and commit/script proof | M-03a implementer | Required |
| Local model-free activation probe | M-03a implementer | Complete locally, repeat on worker |
| Case qualification and skill-bearing smoke | Worker operator | Required |
| Owner cost approval and frozen preregistration | Owner | Required |

## Appendix: pinned Superpowers file manifest

Paths are relative to the Superpowers checkout root at commit
`522986dabe61efd8bee711a6ffe30df679cf6195`. Each SHA-256 is the file content
hash.

| File | SHA-256 |
| --- | --- |
| `skills/brainstorming/SKILL.md` | `76fc1645fc9f1d0945e523808d7cbcc4df5edc03dfa6b634f52bc20d7f7733d3` |
| `skills/brainstorming/builder-check-prompt.md` | `36d51a4723d6f0a3ce5811a0ea3b3a8424f07533947e1355f5d8cb8cce40c55e` |
| `skills/brainstorming/scripts/frame-template.html` | `82b828d8cb1551238550355eff264e065482272961457e226598b25f9fb9cf0a` |
| `skills/brainstorming/scripts/helper.js` | `e295414bfd3e8c96fa8b805bdff987d07df32499506bc371b91b67b89b89d7c3` |
| `skills/brainstorming/scripts/server.cjs` | `763abf96510e0b892a1141397b31aa82ef900cf87ed34dde94bc8782baf4a7ca` |
| `skills/brainstorming/scripts/start-server.sh` | `e017fb924d456497e1ebc903dd59e8f06dfaef922b436e5bd02f9c128b7a5048` |
| `skills/brainstorming/scripts/stop-server.sh` | `0b5ccbbd57f62d3ed88993f7940b5ee0e5c0fc9b21c550c623da4f6292e47daf` |
| `skills/brainstorming/visual-companion.md` | `508018aaf70a317f74b3c74e6c8f8f32aecf8f05765826fd909a26a1b3cd3cc9` |
| `skills/diagnosing-superpowers/SKILL.md` | `ab305a571efeeaf0273c2401328e8ab87caf99747664360da4b420846260b601` |
| `skills/diagnosing-superpowers/prompts/analyst-common.md` | `ea5f9019161fc53b4aa13678e708d871d67371f0cd0dedc0410cadf7501c981f` |
| `skills/diagnosing-superpowers/prompts/cost-and-time.md` | `fe97a66d4db3b436816ef82694bda413b522b3a862dd41978da01e358fffecc4` |
| `skills/diagnosing-superpowers/prompts/plan-adherence.md` | `1dcbab82033598a2e9c9ee42e950d4b1822d2c871c02cef9e102cdd5cbbda113` |
| `skills/diagnosing-superpowers/prompts/quality-evidence.md` | `749d11cf678f379ed77a29274cad456634e0284aa523639a1a214a9f2b986eb1` |
| `skills/diagnosing-superpowers/prompts/repeated-work.md` | `895027f2dfa4b1b8bcdb7ac9aec8d45a80bff212fad6ec6cad5ab38fa68322f5` |
| `skills/diagnosing-superpowers/prompts/request-conflicts.md` | `e800e38d8b7752c212c76c5c3ed75cd78b749684263ea0c313586f26af6f4b5c` |
| `skills/diagnosing-superpowers/prompts/scrub-audit.md` | `ad8a8d26d3b3140a97147bc5533a057679dcefd0f430a699bdcf1bd80da553e4` |
| `skills/diagnosing-superpowers/prompts/scrub.md` | `8d5d10ca00740d4694dfd525a674c087620bbabc305f932ab470b50f9ebaef94` |
| `skills/diagnosing-superpowers/prompts/similar-session.md` | `96b144a84af96bb154c052133aa40c8827450aef182a3f8420a826f11308d205` |
| `skills/diagnosing-superpowers/prompts/skill-timeline.md` | `45d604d583b57a77b9033eced8eb875ef342af70fcd66cf7d15c6dc89964890f` |
| `skills/diagnosing-superpowers/prompts/stumbles.md` | `1f2d1f048aff7b8b400006301f1ce8c232ecc7e9d5f705af27a849b2c03ea2e7` |
| `skills/diagnosing-superpowers/references/context-safety.md` | `10e18ebff744536d5f1eef5b98a4fe142560a47e2402d944b7786c5378e3b8b8` |
| `skills/diagnosing-superpowers/references/github-issues.md` | `63b2b837ab29d54259cde4da4abbb9923d18154db2088809c288930355062946` |
| `skills/diagnosing-superpowers/references/redaction-policy.md` | `2a5f1b52b8eba457a840daf979fbd6bc6793e2b27544f7e3799d26760ee77e21` |
| `skills/diagnosing-superpowers/references/session-discovery.md` | `6d1dced083e5d978448a78df298cf515531b0eb39b2854a4a2afbffeb69a7435` |
| `skills/diagnosing-superpowers/templates/bundle-README.md` | `2e6ddc6b106028d5ebd00a50ad93a77111d675c219ee1273cd0857869e8d51ec` |
| `skills/diagnosing-superpowers/templates/case.md` | `597892462be83bc478536ec91f7c285f6dd25d119c560734a3a180fe8471301d` |
| `skills/diagnosing-superpowers/templates/issue.md` | `594b1076a739d174027f8ac59cc85f06164f717d356543f965ffc14564f8e539` |
| `skills/diagnosing-superpowers/templates/report.md` | `38295d0fd785e8608f330815c59ebd7047942002ec7085aecbed54681f56b0c1` |
| `skills/dispatching-parallel-agents/SKILL.md` | `1968923066f3b707eb01d1992cdf4c42284c3855f70253b9cd5000ff45fca13c` |
| `skills/executing-plans/SKILL.md` | `a567f05258a0613e5dce5f00c4e56a0d1be10f58278f8de0855365135890f45e` |
| `skills/executing-plans/scripts/task-done` | `0b25f331d6e49af337ebec5602cf7eed03f7aa557fb111c044fd05025cfe9e33` |
| `skills/executing-plans/scripts/task-start` | `285c5126779fb5c30456ab3c1808999c7707cb0c8c31bd012bf634b8641937b5` |
| `skills/finishing-a-development-branch/SKILL.md` | `7824c297fbe22e14d21d7622c7ebdc24c23aac3e2887762586ab2de860a8f9b9` |
| `skills/receiving-code-review/SKILL.md` | `091df1629510af1b92fc4abd6f96732ebedb4cb2c0f3457e8f2740b0504a2438` |
| `skills/requesting-code-review/SKILL.md` | `945314838339f49893344b64a86a3efc6cefba961a369595d46d7c16ca82d331` |
| `skills/requesting-code-review/code-reviewer.md` | `82e370be6b3447523816286195571e4216ba56ba1ad6ad0e87862294c4c78dcb` |
| `skills/subagent-driven-development/SKILL.md` | `f1fb1d55d7d3b98b35c6991851fbdcb8183ea9c72fa95e87513e3e643eb6d25c` |
| `skills/subagent-driven-development/implementer-prompt.md` | `b8ddb561a3a0e881be025f89f96978d9bacd9c07e117a4f75104362534f8b2f0` |
| `skills/subagent-driven-development/re-review-prompt.md` | `ad54d0a10f1c2c8e656456e0a46e654af5dfe5ee6bcef63428cfd69b8dcd9311` |
| `skills/subagent-driven-development/references/batching.md` | `b54dc7e23dbfb90db89bcb2fb3af591aabf6a271a165fbc0da4c6f9439980eac` |
| `skills/subagent-driven-development/references/branch-guard.md` | `e411798d30dbc55beda46011ed4100e578b823d304d3804f66648b08ceeddffc` |
| `skills/subagent-driven-development/references/cannot-verify.md` | `e698713a15e0eabf1a2ab26ffe1bb04bf70c9d6d2e2060d44a0f9a1bdd4408bf` |
| `skills/subagent-driven-development/references/final-review.md` | `800f8f406660c859b2d5d2a24e5100d5f567e2e32f0a1063da92489d568184cb` |
| `skills/subagent-driven-development/references/fix-loop.md` | `1938ce707915efc44021e563ebc29666329e20ad861b6c50b89f305b8f4e8d8b` |
| `skills/subagent-driven-development/references/handling-reports.md` | `8f759cdd4936220c38aab05b6d6c48c6df8ac8f146b0f37a6d2facbf87133c67` |
| `skills/subagent-driven-development/references/preflight.md` | `3ea21c5fc1af1a190ac8a9d19ceb0849b47bf2ffe27b87dffcc21b6a0539776c` |
| `skills/subagent-driven-development/references/resuming.md` | `ff6e38bde2276faa2a7e93513086caded0ea10edbf2ec7f349a7e3b0d7c668c4` |
| `skills/subagent-driven-development/scripts/review-package` | `de0843ce7daa96ef261240557771a86c39a9356d42f1548939c50c6fbc29cbae` |
| `skills/subagent-driven-development/scripts/sdd-repo` | `6f8256a776968d394bae679572e41ce572fd45c72074b98f9a8eb8b4f160e06f` |
| `skills/subagent-driven-development/scripts/sdd-workspace` | `3cfcc391e7239daa7818c234f524ef076b8a588a9805cb297d52ae4f5fb3b8d6` |
| `skills/subagent-driven-development/scripts/task-brief` | `bb37c1394cbe6509b0cdcacc775fe1cb7e854405892f36c4be1b17025094961b` |
| `skills/subagent-driven-development/task-reviewer-prompt.md` | `61a04c2fb29907887d8babee1594f5e35ae26d461e7e584f5b7c283215165e08` |
| `skills/systematic-debugging/SKILL.md` | `4dde5f76c1be1fa303299b7396dfe628ea91ed46e77287886894192647ef7ea8` |
| `skills/systematic-debugging/condition-based-waiting-example.ts` | `40ae5ebe497fdf310200e43fe986552546d0a22837c0d39e855db1cfd33eb88e` |
| `skills/systematic-debugging/condition-based-waiting.md` | `e8318032f57e4c93727f426a4a54c7ece688b5e5303061f8bf987d0c926918bd` |
| `skills/systematic-debugging/defense-in-depth.md` | `09859b8ddde6fc68802c82565308403f9e19dbd8014c9760be6160dcf25f6f41` |
| `skills/systematic-debugging/find-polluter.sh` | `dd7b8f13c4cc2a24b33ff87b18da9248f3e1c80a085c3316224f69ff0fa5c43c` |
| `skills/systematic-debugging/root-cause-tracing.md` | `75b933b6a8c40bdb2031b10f21654395b56ec6ab6bc7b018c18d3fe57aeb7fb8` |
| `skills/test-driven-development/SKILL.md` | `64b03fce4aee5a97a93160cea8111f3ba13a17b7c001db4bd5836d67fd10705d` |
| `skills/test-driven-development/writing-good-tests.md` | `51471c853306ff92ca8bb41dcaea05f31c0e46b03651f8f3c99754b7172f4ae1` |
| `skills/using-git-worktrees/SKILL.md` | `6bbbcfc3efe0babb016239d0a9faa487a5dc4714e4a20f45994c19950a3ecdd0` |
| `skills/using-superpowers/SKILL.md` | `82c5c8866ad7f5dd4440ce66bd7806ba48a2f13771beae5cf112e53f08fe36ba` |
| `skills/using-superpowers/references/antigravity-tools.md` | `4880f6de3da4e32f9659ebe7a72b9e0ebfff04e028c2ed96173f86d0387a04c0` |
| `skills/using-superpowers/references/claude-code-tools.md` | `5a7c8f2c9581525601cdbb572cec33fe318ff74f7bdc21c93eed33204462713e` |
| `skills/using-superpowers/references/codex-tools.md` | `43985d1b0920c09da26abceba33497721ba588949924d5f8a3ef658463e299a3` |
| `skills/using-superpowers/references/gemini-tools.md` | `3bfd8e6e168458f2d1096f293c4b62d2ae445d4130f7de58c6327b2625fba0b9` |
| `skills/using-superpowers/references/hermes-tools.md` | `994ba908f7555ddae085188612348790049d1b44d0e43243ee9fbfb6ffd62956` |
| `skills/using-superpowers/references/muse-tools.md` | `388630c08b649d79b1e16c49ba6a9a9f7716a55f8f5672be03c043d51c358916` |
| `skills/using-superpowers/references/pi-tools.md` | `703dbc83d23ecab9c6f388460c38abc482e9dee2fe6772a8c7a255152ad3a4d5` |
| `skills/verification-before-completion/SKILL.md` | `2befe7fc55bcadaa3d97dd9e8efeb633d2561c0ebe74c5a8b17c4d9e7e4520b3` |
| `skills/writing-plans/SKILL.md` | `8b9dc99f47da6f61983203fe4dc0f47d4ca7bdb75bfe81964b2ccbf3b32e3b3b` |
| `skills/writing-skills/SKILL.md` | `cbcc3623470fe1a73b81c5f67fd61856e7fe9318129661949355976872bab233` |
| `skills/writing-skills/references/CLAUDE_MD_TESTING.md` | `0b379a3415e185d3c434b3ad283d8aa132f3022c2a4f210f168865b5986bcef0` |
| `skills/writing-skills/references/anthropic-best-practices.md` | `217629b356c09c9bd11017c9788e8fc654ca1b32c92d4a51cd490e16dd65e59a` |
| `skills/writing-skills/references/bulletproofing.md` | `9423fe353eb4772fe9b6b899714a7ce5969426496d48873953a1513579a5c576` |
| `skills/writing-skills/references/discovery.md` | `18f7312e871cacdd7fbd687079a77f5bd2c03439a5a72a59611f47e3fba18657` |
| `skills/writing-skills/references/flowcharts.md` | `8b1f542391f274f0d33f3457ac099a3d317d6877eaa3b8d3b1ebef151b55fda7` |
| `skills/writing-skills/references/graphviz-conventions.dot` | `e2890a593c91370e384b42f2f67b1a6232c9e69dddea7891a0c1c46d7b20b694` |
| `skills/writing-skills/references/persuasion-principles.md` | `a51bc9bf75189ea73a27b3fb504a2fdfdb966fb1f7f1cdf03203230a216ccc03` |
| `skills/writing-skills/references/testing-skills-with-subagents.md` | `1b2c3c8bf545021e843c90ef36b233e13367a550f8e6368a4e6bb1521f4ca757` |
| `skills/writing-skills/render-graphs.js` | `7e5592ceb3182a8b79b751d719550a8a6f0216270e9cc3ca0a80426e52d94454` |


## Local preparation update (2026-12-30)

Local preparation is complete before the RunPod slot. The derived case
`agentclinic-medium-r2-feature-easy-superpowers` is committed at Evals
`82face1` with case hash
`022d8ebcf64828d731606294cc0c82f52ed0354c2b24abc5f35d906c0bc32693`.
The 81 pinned skill files match manifest `84b05320...`; protocol hash is
`3d24e26d841f021a971525974971d132f36f175dd3b98e96d241a5abe36328bb`;
the disposable Git fixture is base commit
`92f8076061f785e5c9b25e5f01e04c4c205022a9` on branch `feature/m03a` with
manifest `4519f65a...`. Local `git commit`, `task-start`, and `task-done`
smoke passed; local `satyrn-evals qualify` passed. The native-only protocol
fixes the subagent/reviewer path. The remaining gates are worker setup,
tree and digest checks, qualification, and one skill-bearing validation smoke
before the counted slot.
