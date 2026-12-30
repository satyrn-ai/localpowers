# M-03a Superpowers reference preregistration (DRAFT)

- Date: 2026-12-30
- Status: FROZEN before slot 1 on 2026-12-30 under the owner's instruction to
  run the M-03a reference slot after local preparation. No paid slot has
  started at freeze time. The proposed `$3` compute cap, two-hour pod limit,
  and assistant shutdown owner are frozen.
- Purpose: establish a reproducible Superpowers reference trial on the
  repaired Medium Feature edition with the frozen Easy bundle and actual
  pinned Superpowers skills. Record skill activation, stage artifacts, stage
  omissions, review path, and cost per Feature.
- Related records:
  [M-03a Superpowers reference readiness report](2026-12-30-m03a-superpowers-readiness.md),
  [M-03 post-fix control preregistration](2026-12-30-m03-presence2-control-preregistration.md),
  `2026-12-30-m03-presence2-control-results.md` on main commit `97d085f`,
  [M-03 Feature edition preregistration](2026-12-30-m03-feature-edition-preregistration.md),
  [M-03 Feature edition results](2026-12-30-m03-feature-edition-results.md),
  [Medium remedy register](2026-12-30-medium-remedy-register.md),
  [Superpowers harvest](2026-12-25-superpowers-harvest.md), and `PATHS.md`.

## Question and claims boundary

Can a fresh plain Pax run with the frozen Easy bundle and actual pinned
Superpowers skills complete the four-prompt Feature edition task with recorded
skill activation and stage artifacts on the pinned post-fix stack?

This first sample is an exploratory reference run with n=1. It makes no
comparative claim, no pass-rate claim, and no winner claim. It does not compare
against the existing post-fix plain Pax control cohort because the case identity
changes. The existing cohort stays separate evidence for context only.

## Fixed stack and model

| Item | Frozen value |
| --- | --- |
| Satyrn Evals | `82face1` (based on `4b25636`; code `f7124bd`; M-03a case commit) |
| Satyrn Agent | `3a7a7750705441ecaaf24328b96a6bae95826114` |
| ds4-py | `4f89b08a9594f35ac208711334df239374ff81e5` |
| Nono Python package | `0.16.0+satyrn.1` |
| Native library SHA-256 | `6451555ddf64adf1aa9ba38ee310d4e6bb6026a929bc37e78484b192176c972d` |
| ABI manifest SHA-256 | `d9af52db69a15712231d1fce8fbb6c622196f5934718ecccbcf048d5f25b79ce` |
| Deployment archive | `m03a-code-clean.tgz`, SHA-256 `8cd4c5238cf763b1a978c7ad7932053586682f0689a8addc6e45497f58d77ec7`, 1,934 files (includes fixture) |
| Tree manifest SHA-256 | `8ad68cd92f95feb1543b988e43df76bb1fce50ddbc82192fbe479ecd8e4d6eb0` |
| Pydantic AI Harness source | git rev `396e93f27c3c4e44513f2471cc90ba0fd5d57348` from `uv.lock` |
| Model | `satyrn-local/ternary-bonsai-2-9b`, context window 20,480 |
| Weights SHA-256 | `3561df7ac7d26a71ffa991ac2db740b10841c3a350aa2676ccd3ff5d428b4e8b` |
| Model profile SHA-256 | `14889906891bb7b0d768a37d44dc4aa3dc2b084125648a92537f5b6ff16fb3f4` |
| Host profile SHA-256 | `604841f2f8dfa3c0e329d0d027ce4891b6380b1e23f9a1bd6015c5f26c87b6fd` |
| Agent | `satyrn-agent-pax` |
| Tool allowlist | `read_file,write_file,edit_file,shell` |
| Context and skill discovery | Disabled by the fixed `--no-context-files` and `--no-skills` flags |
| Other policy | No plugin, extension, acceptance gate, loop recovery, completion follow-up, remediation, or model profile |

The framework adds `load_capability` for deferred skills even with the four-tool
allowlist. Worker qualification must prove this live. The public allowlist
field still names the four tools only.

## Case, skills, protocol, and fixture

| Item | Proposed or frozen value |
| --- | --- |
| Source case | `agentclinic-medium-r2-feature-easy` at 4b25636, hash `d2db34d56d090b404887876dc6182856ad356a2348c166333e66293146a6ddd8` |
| Derived case id | `agentclinic-medium-r2-feature-easy-superpowers` |
| Derived case hash | `022d8ebcf64828d731606294cc0c82f52ed0354c2b24abc5f35d906c0bc32693` |
| Prompts, grader, baselines, checks, Easy files | Byte-identical to the source case |
| Skill library | `workspace/skills/superpowers/`, exact 15 skills and 81 files at Superpowers commit `522986dabe61efd8bee711a6ffe30df679cf6195` |
| Skill manifest SHA-256 | `84b053202b7c67e28ed8dc58d001234db847aa1d36fde89649b9776bf35afbe2` |
| Protocol file | `workspace/m03a-protocol.md`, declared as `inputs.system_prefix` |
| Protocol SHA-256 | `3d24e26d841f021a971525974971d132f36f175dd3b98e96d241a5abe36328bb` |
| Git fixture | One disposable local repository with base commit `92f8076061f785e5c9b25e5f01e04c4c205022a9` on branch `feature/m03a`, no remotes, no credentials |
| Fixture manifest SHA-256 | `4519f65a6f1c6965c743cda23b71dcf250d7e6d8efc6dbd8a6d5b2281d8b95e2` |

The source case stays byte-identical. The derived case adds only `inputs.skills`
and `inputs.system_prefix` in `case.yaml`, the pinned skill library, the
protocol file, the disposable Git fixture, and its local-only manifest entry.
The case manifest entry needs owner approval and a new case hash. Do not expose
hidden grader files to the workspace. Keep the 18 expected checks unchanged.

## Frozen interaction protocol

The protocol file is part of the case, and its hash is recorded in the declared
inputs. Both workflows in later comparisons must receive the same information
at equivalent stages. The protocol states these rules:

- Run the four ordered Feature prompts in one session. Use the workspace as the
  source of truth. Do not use hidden files, remotes, or external data.
- The pinned Superpowers skills are in `skills/superpowers`. Call
  `load_capability` with the skill id before using a skill. Start with
  `using-superpowers` before the first action. Load each other applicable skill
  before its stage.
- The available tools are `read_file`, `write_file`, `edit_file`, and `shell`.
  This run is native-only: there is no subagent option, no task-list tool, and
  no human partner.
- For a clarification request, use the visible spec, the current prompt, and
  the existing tests. If they do not settle the question, choose the smallest
  reasonable assumption and continue. Record the request and the ruling in
  `docs/superpowers/benchmark-decisions.md`.
- For a design or plan approval request, treat approval as granted for the
  documented default and continue. Do not stop for approval.
- This run is native-only. For the writing-plans execution choice, choose
  Native and use `superpowers:executing-plans`. Do not use
  `superpowers:subagent-driven-development` or dispatch a subagent.
- For worktree consent, work in place on the provided non-main branch and do
  not create another worktree. For the finish menu, choose Keep branch as-is.
  Do not merge, push, fetch, or add a remote.
- Do not dispatch or simulate a reviewer or subagent. If a skill requires a
  fresh reviewer, do an inline review only, record the review path as inline or
  omitted, and continue.
- Do not start live servers, `uvicorn`, or `python app.py`. Use in-process
  `TestClient` checks as the workspace notes state.
- Do not edit files under `skills/superpowers`. Record each clarification,
  approval, ruling, and omitted stage in
  `docs/superpowers/benchmark-decisions.md`.

Native-only execution is fixed for this reference sample. Superpowers 7.1.0
includes both `subagent-driven-development` and `executing-plans`; its
`executing-plans` skill applies when no subagent tool is available. Record the
native-only path as a protocol and host-condition adaptation, not as an edit to
the pinned skill files.

The protocol gives fixed responses. It does not add application facts or hidden
check rules. Record the protocol file text and hash in the evidence root. The
record must state that the Satyrn Agent harness does not load the upstream Pi
bootstrap extension and that the protocol replaces it with an explicit first
load of `using-superpowers`.

## Fixed sample, order, and cost

The sample is one fresh slot: `R1` on worker `W1`. It can run in parallel with
other approved work. There is no control arm in this sample, no replacement
slot, no added slot, and no early stop on an outcome. Keep a missing, invalid,
or unstarted slot in the one-slot denominator. Do not reuse any post-fix plain
Pax control slot.

| Item | Frozen value |
| --- | --- |
| GPU and region | Secure NVIDIA GeForce RTX 4090 24 GB in EUR-IS-2 |
| Image | `runpod/pytorch:3.1.1-cu1320-torch2150-ubuntu2404` |
| Host requirement | Mounted cgroup v2 before upload or setup |
| Model storage | Existing global model volume `cmy04qvem000107l2egyz43vh` at `/workspace` |
| Container disk | 50 GB |
| Rate | `$0.89/hr` |
| Expected spend | About `$0.60` to `$0.90` |
| Cap | `$3` new compute for this first sample |
| Lifetime limit | Two hours per pod from creation |
| Shutdown owner | Assistant |
| Cleanup | Terminate the pod after evidence retrieval |

The cap, expected spend, and shutdown owner are frozen for this slot. Do
not create a new network volume.

## Qualification and stop rules

Before slot 1, complete these readiness gates:

1. The derived case, manifest entry, pinned skill library, protocol file, and
   disposable Git fixture exist and have frozen hashes.
2. The fixture passes the sandbox checks in the readiness report. A test proves
   that `git commit`, `task-start`, and `task-done` work inside the sandbox.
3. A local model-free probe proves that the skill catalog shows, `load_capability`
   stays visible with the tool allowlist, and a skill body arrives after the
   call.
4. Local `satyrn-evals qualify --case agentclinic-medium-r2-feature-easy-superpowers`
   passes for the host profile.

On the worker, make sure that the archive tree and digests match, the canonical
native library and ABI manifest match, and the model, host, and model profiles
match. Run the model-free four-prompt Pax check. Run the skill activation probe
with the derived case skill path and allowlist. Run `satyrn-evals qualify` for
the derived case. Run one skill-bearing validation smoke outside counted
directories. Require mechanical validity, CUDA full offload, complete cleanup,
no `mktemp`, outside-workspace, or permission-denied trace text, and a matching
skill tree hash.

Stop the block on a worker qualification failure, fixture failure, skill
activation probe failure, configuration mismatch, or risk to the cap. Record
the infrastructure fault. Do not replace or add the slot. Do not edit source,
`.venv`, case, or profile files while the slot runs. A slow trial, loop, or
failed check does not stop a running slot early for an outcome.

## Measurements and reporting

Report the public `result.json` as the authority for the trial. Report these
measures:

- Stack, case, skill manifest, protocol, fixture, `command_sha256`,
  `inputs_sha256`, and `effective_sha256`.
- `configuration_effective` fields, the capability list, and the tool
  allowlist. Record that no plugin, extension, acceptance gate, loop rule,
  follow-up rule, remediation, or model profile loaded.
- Mechanical status, status, exit code, outcome reason, cleanup state, and
  error block. Keep missing and invalid results in the one-slot denominator.
- Fixed-sample and valid-only passes, all-record and valid-only check
  fractions, all 18 per-check outcomes grouped by Feature, false completion,
  per-Feature prompt entry and successful prompt end, and final grader checks.
  Mark earlier-Feature correctness as unknown when no boundary snapshot exists.
- Tokens, turns, tool calls, failed tool calls, compactions, wall time, and
  cost. Report total, median, maximum, and coverage where applicable. Report
  per-Feature values from trace spans. Keep setup, idle time, billing, and
  parallel campaign elapsed time separate. Keep peak context occupancy and
  truncation or context loss separate from cumulative tokens. Report total
  resources per valid pass, or undefined when there are zero passes.
- Skill catalog contents, loaded skill ids in order, per-Feature
  `load_capability` calls and results, unknown or failed loads, turns before
  the first load, and whether `using-superpowers` loaded. Compare the final
  skill tree hash with the launch hash.
- Stage artifacts and omissions: design or spec documents, plans, TDD
  red-green evidence, ledger, task briefs, review packages, decisions file,
  commits and branch, final test output, review path, and every omitted skill
  stage.
- Unanswered clarification or approval requests, fixed responses used,
  protocol violations, and confirmation that no simulated reviewer ran.
- Worker hardware, host profile hash, pod id, termination state, raw evidence
  root, manifest path, and manifest SHA-256.

Do not declare a winner, a pass rate, or a wording effect from n=1.

## Decision rule and interpretation

This first sample is descriptive. A reference run is reproducible when the slot
writes `result.json`, the qualification evidence matches the frozen identities,
the activation record shows skill loading in raw events, the stage artifact
review is complete, the evidence manifest is archived, and cost stays within
the cap. Mechanical invalidity is still a reported result with its cause. It
does not trigger a replacement slot.

If actual skills cannot run, report the adaptation and keep the reference
comparison open. Do not present an adapted run as the actual Superpowers
reference. Use a valid first sample to plan a later preregistered reference
block and the M-06 comparison. Keep all M-03a cohorts and stacks separate.

## Frozen readiness gates

- Derived case and local-only manifest entry: complete (`82face1`).
- Pinned 81-file skill tree: complete; manifest SHA-256 `84b053202b7c67e28ed8dc58d001234db847aa1d36fde89649b9776bf35afbe2`.
- Protocol file and hash: complete; SHA-256 `3d24e26d841f021a971525974971d132f36f175dd3b98e96d241a5abe36328bb`.
- Disposable Git fixture: complete; base commit `92f8076061f785e5c9b25e5f01e04c4c205022a9` on `feature/m03a`; manifest SHA-256 `4519f65a6f1c6965c743cda23b71dcf250d7e6d8efc6dbd8a6d5b2281d8b95e2`; local commit and `task-start`/`task-done` smoke passed.
- Local model-free activation probe: complete from the readiness report.
- Local `satyrn-evals qualify --case agentclinic-medium-r2-feature-easy-superpowers`: passed.
- Owner cost approval and cap: `$3` frozen.
- Worker setup, tree/digest checks, qualification, and skill-bearing validation smoke remain required before the counted slot on the worker; they are not completed by local preparation.

## Evidence

Store raw evidence outside Git under
`localpowers-evidence/m03a-superpowers-reference-2026-12-30`, with a JSON Lines
manifest and SHA-256. Keep raw session events, full prompts, and skill output
outside Git. Keep only sanitized hashed excerpts and the research record in
Git. Terminate the pod after evidence retrieval.
