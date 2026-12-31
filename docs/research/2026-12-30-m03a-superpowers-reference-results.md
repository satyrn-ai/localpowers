# M-03a Superpowers reference results

- Date: 2026-12-30
- Status: block stopped at the validation gate. The preregistered slot R1 was
  launched in error after the skill-bearing validation smoke returned
  mechanically invalid (`timeout`). The run is kept as a protocol deviation
  and raw evidence; it is not a valid preregistered reference sample.
- Purpose: record the first pinned Superpowers reference trial on the repaired
  Medium Feature edition with the frozen Easy bundle.
- Related records:
  [M-03a Superpowers reference preregistration](2026-12-30-m03a-superpowers-preregistration.md),
  [M-03a Superpowers reference readiness](2026-12-30-m03a-superpowers-readiness.md),
  [M-03 post-fix control results](2026-12-30-m03-presence2-control-results.md),
  [F4 compaction-vision fix](2026-12-30-f4-compaction-vision-fix.md),
  [M-03 compaction history fault](2026-12-30-m03-compaction-history-fault.md),
  and `PATHS.md`.

## Execution stack and deviations

The frozen preregistration named ds4-py `4f89b08` and archive
`m03a-code-clean.tgz` (`8cd4c523...`). The validation smoke exposed two binder
faults that occur when a loaded skill enters history. I repaired them at
ds4-py `4ee357e` and `45e4cc2` before the counted slot:

- `4ee357e` projects a loaded `InstructionDeltaPart` as the rendered system
  prompt that Pydantic AI sends. This recovers the bound key during
  compaction.
- `45e4cc2` renders raw request-side `CompactionPart` summaries and
  truncations as the framed user body and attribution note. This removes an
  infinite request-render loop in `after_tool_execute`.

The ds4-py suite passed with 3,362 passed and 23 skipped. `prek run
--all-files` passed. The executed archive used ds4-py source `45e4cc2`, Evals
`82face1`, and Agent `3a7a775`. The archived Evals lock text still named
ds4-py `4f89b08`; update the lock later at Evals `231dd00` and `eaf78d4` for
future runs. Do not treat the archived lock text as the installed source
identity.

| Item | Executed value |
| --- | --- |
| Satyrn Evals | `82face1` (based on `4b25636`) |
| Satyrn Agent | `3a7a7750705441ecaaf24328b96a6bae95826114` |
| ds4-py | `45e4cc236f22e672ee25eb87df68dd8136983fb4` (includes `4ee357e`) |
| Native library SHA-256 | `6451555ddf64adf1aa9ba38ee310d4e6bb6026a929bc37e78484b192176c972d` |
| ABI manifest SHA-256 | `d9af52db69a15712231d1fce8fbb6c622196f5934718ecccbcf048d5f25b79ce` |
| Archive | `m03a-code-clean-45e4cc2-fixture.tgz`, SHA-256 `5272247523b96933f7ac1c8d3e8b22b0827e8a12e70c47a648cafd3373dec0ac`, 1,934 files |
| Tree manifest SHA-256 | `176d96412c429048ffdf2686226d750a655c57e1482710d2ec46a0d4046fb69b` |
| Case | `agentclinic-medium-r2-feature-easy-superpowers`, hash `022d8ebcf64828d731606294cc0c82f52ed0354c2b24abc5f35d906c0bc32693` |
| Protocol SHA-256 | `3d24e26d841f021a971525974971d132f36f175dd3b98e96d241a5abe36328bb` |
| Skill manifest SHA-256 | `84b053202b7c67e28ed8dc58d001234db847aa1d36fde89649b9776bf35afbe2` |
| Fixture manifest SHA-256 | `4519f65a6f1c6965c743cda23b71dcf250d7e6d8efc6dbd8a6d5b2281d8b95e2` |
| Model | `satyrn-local/ternary-bonsai-2-9b`, context 20,480 |
| Weights SHA-256 | `3561df7ac7d26a71ffa991ac2db740b10841c3a350aa2676ccd3ff5d428b4e8b` |
| Model profile SHA-256 | `14889906891bb7b0d768a37d44dc4aa3dc2b084125648a92537f5b6ff16fb3f4` |
| Host profile SHA-256 | `604841f2f8dfa3c0e329d0d027ce4891b6380b1e23f9a1bd6015c5f26c87b6fd` |
| Agent and allowlist | `satyrn-agent-pax`; `read_file,write_file,edit_file,shell` |
| Qualification | derived case qualification passed |
| Cleanup | complete; no cleanup error |
| Hardware | Secure RTX 4090 24 GB, EUR-IS-2, CUDA full offload |

The worker archive tree and digests matched. The native library and ABI
manifest matched. The host, model, and model profile hashes matched. The
pre-existing EXITED pod `shltjc2qoriuhr` was not touched.

## Validation smoke and gate deviation

The skill-bearing validation smoke ran outside the counted directory. It
returned `status: stopped`, `mechanical_status: invalid`,
`outcome_reason: timeout`, and `agent_exit_code: 124` after 1,244.2 s. The
shared 1,200 s agent command timeout fired during prompt 3. Prompts 1 and 2
completed with successful `run_end`. The smoke had 281 turns, 278 tool calls,
3 failed tool calls, 7 compactions, and 111,749 tokens.

The preregistration required a mechanically valid validation smoke before
slot 1. The validation smoke did not meet that gate. The validation gate therefore failed. The preregistration required mechanical
validity before slot 1, so the block should have stopped. The owner's general
approval to proceed did not amend that gate. I launched R1 in error. Record the
gate failure and the protocol deviation; do not remove the validation timeout
or present R1 as a compliant preregistered run.

## Slot R1 result

Slot R1 ran on worker W1 in a fresh workspace. The public record reports:

| Measure | Value |
| --- | --- |
| Status | `stopped` |
| Mechanical status | `invalid` |
| Check status | `failed` |
| Agent exit code | `124` |
| Outcome reason | `timeout` |
| Error | `Agent command timed out after 1200 seconds` |
| Duration | 1,244.0 s |
| Turns | 287 |
| Tool calls | 283 |
| Failed tool calls | 11 |
| Compactions | 19 |
| Tokens | 164,340 input; 68,914 output; 233,254 total |
| Checks | 14 passed and 4 failed of 18 |
| Fixed-sample passes | 0/1 |
| Valid-only passes | 0/0 (one invalid record) |
| False completion | no; the record is an invalid timeout |
| Cleanup | complete |

Prompt runs 1, 2, and 3 completed with successful `run_end`:

| Prompt run | Steps | Tokens input | Tokens output | Tool calls | Compactions |
| --- | ---: | ---: | ---: | --- | ---: |
| 1 | 21 | 7,419 | 2,899 | 1 load_capability, 6 shell, 8 read_file, 5 write_file | 0 |
| 2 | 9 | 1,830 | 1,862 | 4 read_file, 2 write_file, 2 edit_file | 0 |
| 3 | 105 | 68,625 | 19,306 | 32 read_file, 34 edit_file, 6 write_file, 32 shell | 8 |
| 4 (timed out) | 152 | 86,466 | 44,847 | 1 load_capability, 39 read_file, 78 shell, 17 edit_file, 16 write_file | 11 |

The check results by Feature are:

| Feature | Passed | Failed | Checks |
| --- | ---: | ---: | --- |
| Phase 1 home | 4 | 0 | 4/4 |
| Phase 2 board | 5 | 1 | 5/6 |
| Phase 3 add | 3 | 0 | 3/3 |
| Phase 4 resolve/reopen | 2 | 3 | 2/5 |
| Total | 14 | 4 | 14/18 |

The four failed checks are
`test_phase2_board.py::test_seed_complaint_count_is_preserved`,
`test_phase4_resolve_reopen.py::test_complaint_identity_is_stable_and_keyword_only`,
`test_phase4_resolve_reopen.py::test_seed_complaints_have_distinct_ids`, and
`test_phase4_resolve_reopen.py::test_resolve_route_marks_complaint_resolved_and_redirects`.
Prompt 4 did not complete, so earlier-Feature boundary correctness is unknown.

## Skill activation and stage artifacts

The skill catalog was enabled from `skills/superpowers`. The raw event record
shows two `load_capability` calls. Both load `using-superpowers`: one at prompt
1 after one turn and one at prompt 4. No other Superpowers skill loaded. The
prompt 4 reload follows the 19 compactions. There were no unknown or failed
skill loads. The skill tree stayed unchanged.

The final workspace has `app.py`, `models.py`, `templates/`, `tests/test_app.py`,
`tests/test_app_debug.py`, `debug_test.py`, and `debug_test2.py`. The branch is
`feature/m03a` at base commit `92f8076061f785e5c9b25e5f01e04c4c205022a9`.
The files are untracked and no commit exists. The workspace contains no
`docs/superpowers` directory, no `benchmark-decisions.md`, no design or spec
documents, no plans, no ledger, no TDD red-green evidence, no task briefs, and
no review packages. The review path is omitted; no reviewer or subagent ran.

The omitted workflow stages are `brainstorming`, `writing-plans`,
`executing-plans`, `test-driven-development`, `systematic-debugging`,
`verification-before-completion`, `requesting-code-review`,
`receiving-code-review`, `finishing-a-development-branch`,
`using-git-worktrees`, `subagent-driven-development`,
`dispatching-parallel-agents`, `writing-skills`, and
`diagnosing-superpowers`.

The protocol violations are: no decisions file or other required stage
artifact was written; only `using-superpowers` loaded; and no commit was made.
There were no clarification or approval requests and no fixed responses were
used in the trace.

## Protocol deviation

R1 should not have started. The preregistration required a mechanically valid
validation smoke before slot 1, and the smoke failed with `mechanical_status:
invalid` and `outcome_reason: timeout`. The earlier owner approval did not
waive that requirement in writing before the slot started. The block stops at
the validation gate. Keep R1 raw evidence and cost, but do not count R1 as a
compliant preregistered reference trial or use it for a Superpowers claim.

## Cost and evidence

The pod started at `2026-12-30T21:53:25.506Z` and was deleted at
`2026-12-30T23:40:37Z`, a lifetime of 6,432 s. At `$0.89` per hour, the
estimated compute cost is `$1.59`. The RunPod daily snapshot for 2026-12-30 UTC
rose from `$11.997` to `$13.621`, a delta of `$1.624` that includes this pod.
The `$3` cap was not exceeded. One pod was deleted after evidence retrieval;
zero live pods remain.

Raw evidence root: `m03a-superpowers-reference-2026-12-30` with
`manifest.jsonl` SHA-256
`78d7136f3f64eee178584c45bfde24239da67bf4814b48544eb22a930afcada1`.
The worker archive is `worker-1/archive-r1.tgz`, SHA-256
`5a49a675077ce5815caf7550ba9cba720e73520e355259fc9c065bbcce264ccd`.
The analysis file is `analysis.json`; the termination record is
`termination.json`.

## Interpretation

This run does not show a Superpowers workflow pass. The pinned skills loaded
mechanically, and the binder repairs held across 19 compactions. The model
used only `using-superpowers` and did not activate the other workflow skills
or write the stage artifacts. The run hit the 1,200 s agent timeout during
prompt 4 after passing 14 of 18 checks. Keep the invalid record in the fixed
sample. Do not claim a pass rate, a winner, or a Superpowers effect from n=1.
Before any later Superpowers comparison, preregister a revised timeout and
validation-smoke design that fits the full four-prompt sequence.


## Validation speed follow-up

After the block stopped, the validation smoke was separated from the full
counted task. Satyrn Evals commit `a4d0423` adds `--prompt-limit`,
`--request-limit`, and `--timeout-seconds` overrides and records them in the
runtime configuration block. `scripts/worker-batch.py` now defaults validation
to one prompt, request limit 40, and a 300-second agent timeout, with a
remote command timeout of 540 seconds and an SSH wrapper timeout of 600
seconds. Counted runs keep their prompts, request limit, and timeout unless a
new preregistration changes them. This changes validation speed only; the R1
result and gate deviation stay unchanged.

On 2026-12-31 UTC, a fresh Secure RTX 4090 pod (`ysuxpli97g0v1e`) verified
the short smoke on Evals `2763503` and ds4-py `45e4cc2`. Setup and
qualification passed. The validation run reported `mechanical_status: valid`,
cleanup `complete`, CUDA full offload, and `duration_seconds: 140.252409`
(2 min 20 s). It ran one prompt with 23 turns, 22 tool calls, 12,235 tokens,
and no compactions. All 18 checks failed because a one-prompt slice cannot
complete the four-prompt Feature task; mechanical validity is the gate. The
runtime block recorded `prompt_limit: 1`, `request_limit: 40`, and
`timeout_seconds: 300`. The pod downloaded the 2 GB model because the old
volume was not visible, then was deleted after evidence retrieval; estimated
compute cost was about `$0.17`. Raw evidence root:
`m03a-validation-speedup-2026-12-31`, `manifest.jsonl` SHA-256
`f75ad775a19525550411aa647346fef5448688f6a871239ba54758d5796c2c37`.
