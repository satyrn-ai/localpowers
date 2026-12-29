# M-01 Medium smoke results

- Date: 2026-12-29
- Status: complete as a non-counted smoke. The fresh-worker follow-up closed
  the Pax four-prompt qualification gap.
- Follow-up: [Pax four-prompt sandbox fix](2026-12-29-pax-four-prompt-sandbox-fix.md)
  keeps the sequence in one process without opening `/proc` to all processes.
- Fresh-worker follow-up: [M-01 Medium smoke fresh-worker results](2026-12-29-m01-medium-smoke-fresh-results.md)
  completed after the fix and upstream sync. Both smoke trials were
  mechanically valid, and M-01 qualification is complete.
- Preregistration: [M-01 Medium smoke plan](2026-12-29-m01-medium-smoke-plan.md)
- Related records: [M-01 Medium qualification preparation](2026-12-29-m01-medium-qualification-prep.md)
  and [SATYRN local integration continuation](2026-12-29-satyrn-local-integration-fixes-continuation.md).
- Raw evidence root: `localpowers-evidence/m01-medium-smoke-2026-12-29`
- Manifest:
  `localpowers-evidence/m01-medium-smoke-2026-12-29.manifest.jsonl`, SHA-256
  `6592ab9a3e661df64e6c7abe6bde2f8b99c3074bd947c7fdcb56509ede2db05c`,
  7 files.

## Fixed stack and inputs

The deployment archive was built from pinned Git commits with
`scripts/build-deployment-archive.py`. The archive has 1,729 tracked files and
zero untracked local runtime files. Both worker trees matched the archive
manifest: 1,729 files, zero missing, and zero bad. The archive SHA-256 is
`7b48360edf816d871521fbbf5d2544f9f6c8c9a15f140988e9653972b75d5bec`.

| Item | Value |
| --- | --- |
| Localpowers | `3169f1e` |
| Satyrn Evals at run | `cf452f0` |
| Satyrn Agent | `f6edbd6` |
| ds4-py | `03849bb` |
| Nono Python package | `0.16.0+satyrn.1` built from Git fork `2c7aac5` on each fresh worker |
| Model | `satyrn-local/ternary-bonsai-2-9b`, context window 20,480 |
| Weights SHA-256 | `3561df7ac7d26a71ffa991ac2db740b10841c3a350aa2676ccd3ff5d428b4e8b` |
| Model profile SHA-256 | `14889906891bb7b0d768a37d44dc4aa3dc2b084125648a92537f5b6ff16fb3f4` |
| Host profile SHA-256 | `604841f2f8dfa3c0e329d0d027ce4891b6380b1e23f9a1bd6015c5f26c87b6fd` |
| Native library SHA-256 | `b7948258659e36826bf09fe4db2cafbbfe1bdfc93b3e7886dbbef172ea773d70` |
| ABI manifest SHA-256 | `9c7802508c1a8b8744bd8c2c797c6eb8f188633182864ce3a50d9625f9e6d889` |
| Case | `agentclinic-medium-r2`, SHA-256 `78db1fa4efcde1e72665c0a8ca11d036d0426b24176c5abfc6de49fb6f842a0a` |
| Workers | Two Secure NVIDIA GeForce RTX 4090 24 GB pods in EUR-IS-2, image `runpod/pytorch:3.1.1-cu1320-torch2150-ubuntu2404`, cgroup v2 |
| Driver | `595.112.13` |
| Rate and cap | `$0.89/hr` per worker, `$6` cap |
| Pod runtime | About 65 pod-minutes in total, about `$0.96` estimated spend |

The worker setup probed `pax_sequence True cli_sequence True` on both nodes.
The installed ds4-py file digests matched the reviewed `03849bb` worktree on
both nodes. The native library and ABI manifest came from one canonical build
generation and were copied to both workers.

After the smoke, Satyrn Evals integration advanced from `cf452f0` to `0f36ff5`
through test-only repair `8b0e869` and behavior-preserving environment
refactor `0f36ff5`. The evidence in this record remains from `cf452f0`.

The runtime records do not include sampling values or seed policy. Keep these
values missing. Do not infer them from the command or the profile files.

## Fresh stack validation

Both workers passed `satyrn-evals qualify --case agentclinic-medium-r2` before
any smoke trial.

The first short LPE7 validation run failed on both workers. It is retained in
raw evidence under `validate-stock-attempt1` and `validate-pax-attempt1`. Both
attempts were `agent_failed` with exit code 1 and 4 of 13 checks passed. The
agent stderr showed the Linux CUDA startup error:

```text
ds4: failed to set Linux cuda backend oom_score_adj=1000: Permission denied
ds4: CUDA init set device failed: OS call failed or operation not supported on this OS
ds4: cuda backend unavailable; aborting startup
```

The Nono supervisor merge applied Linux capabilities inside the upstream
sandbox call instead of inside the exec'd launcher. Satyrn Evals `cf452f0`
restored launcher-process capability application on Linux and kept the
upstream Darwin supervisor. No M-01 model trial ran before this repair.

The second validation run used the repaired stack on both workers:

| Measure | Worker 1 stock | Worker 2 Pax |
| --- | ---: | ---: |
| Case | `agentclinic-workshop-01-complaints-board-lpe7-short-prompt` | Same |
| Mechanical status | valid | valid |
| Outcome | failed | failed |
| Checks | 11/13 | 7/13 |
| Turns | 20 | 56 |
| Tool calls | 26 | 60 |
| Failed tool calls | 3 (`list_directory`) | 0 |
| Tokens, input / output / total | 14,952 / 2,524 / 17,476 | 27,398 / 9,739 / 37,137 |
| Compactions | 1 | 2 |
| Wall time | 81.7s | 217.2s |
| GPU and offload | RTX 4090, full | RTX 4090, full |
| Cleanup | complete, no error | complete, no error |

Both validation runs have one agent start and one agent end. Their traces contain
no `mktemp` text and no outside-workspace error text. The stock validation trace
marks three failed `list_directory` calls. The validation checks failed on
agent correctness, not on stack startup or cleanup.

## M-01 smoke results

Each worker ran one `agentclinic-medium-r2` trial outside counted directories.
Worker 1 used `satyrn-agent` with `read_file,write_file,edit_file,run_command`.
Worker 2 used `satyrn-agent-pax` with `read_file,write_file,edit_file,shell`.
Both trials disabled context discovery, skill discovery, plugins, extensions,
acceptance gates, loop recovery, completion follow-up, and remediation.

| Measure | Worker 1 stock | Worker 2 Pax |
| --- | ---: | ---: |
| Case SHA-256 | `78db1fa4...` | `78db1fa4...` |
| Status | failed | `agent_failed` |
| Mechanical status | valid | invalid |
| Agent exit code | 0 | 1 |
| Checks | 1/18 | 0/18 |
| Turns | 46 | missing |
| Tool calls | 42 | missing |
| Failed tool calls | 5 | missing |
| Tokens, input / output / total | 10,745 / 13,842 / 24,587 | missing |
| Compactions | 1 | missing |
| Wall time | 322.3s | 186.1s |
| GPU and offload | RTX 4090, full | none recorded |
| Cleanup | complete, no error | complete, no error |
| False completion | yes | not applicable |

The stock trial completed four prompt spans in one process and session. The
trace order has four `agent_start` and `agent_end` pairs, with turns per prompt
span of 15, 10, 12, and 9. One compaction occurred during the third prompt
span. The trace has no `mktemp` text and no outside-workspace error text. Five
tool calls ended with `isError` true: three `write_file` calls and two
`edit_file` calls. The trace does not hold their error text. The only passed
check is
`grader_tests/test_phase2_board.py::test_complaint_model_contract_is_preserved`.
The failed checks cover the home page, the complaints board, the seed complaint,
the form, the POST redirect, stable identifiers, resolve and reopen routes, and
board order. No per-prompt workspace snapshot exists, so earlier correctness is
unknown. The record supports the final grade and the observed process spans
only.

The Pax trial failed before the first prompt. Its stdout is empty. Its stderr
shows:

```text
ds4: failed to set Linux cuda backend oom_score_adj=1000: Permission denied
ds4: CUDA init set device failed: OS call failed or operation not supported on this OS
ds4: cuda backend unavailable; aborting startup
Plugin 'ds4': EngineError: ds4_engine_open failed (1)
```

The same worker and stack passed the single-prompt Pax validation before this
trial. The single-prompt path execs the child in place, so the child keeps the
launcher PID. The four-prompt sequence path keeps a parent process and starts a
child process for each prompt. The narrowed Linux profile grants `/proc/self`
for the launcher process. A child process has a different PID, so the grant
does not cover its `/proc/self`. CUDA startup then fails with permission denied.
The Pax four-prompt smoke is mechanically invalid and stays in the evidence. It
does not show a model or task failure.

## Deployment review follow-up

- Clean archive from pinned commits: implemented in
  `scripts/build-deployment-archive.py`, matched on both workers, and used for
  this smoke.
- Nono fork on fresh Linux: both fresh workers installed `nono-py 0.16.0+satyrn.1`
  from the Git fork. A cached wheel and a host qualification check for the Rust
  toolchain remain open.
- ds4-py identity and Pax support: worker metadata records exact file digests
  and `pax_sequence True cli_sequence True`. Bootstrap enforcement of expected
  digests and a model-free four-prompt Pax check remain open. The live smoke
  exposed that the four-prompt Pax path fails inside the current Linux sandbox.
- Completion follow-up plus prompt sequence regression: open. This smoke
  disabled completion follow-ups.
- Model download atomicity: open. The model file was already on the volume and
  its SHA-256 matched on both workers. No download ran in this smoke.

## Limits and next step

The smoke proves that a fresh worker can install the stack, qualify the case,
run a stock four-prompt Medium trial, and return evidence with complete cleanup.
It does not prove a valid Pax four-prompt Medium path. Do not grant a repair
that opens `/proc` to all processes. The next change must give each Pax child
its own sandbox permissions or keep the session in one process. After that
change, run a new non-counted fresh-worker smoke and a model-free four-prompt
Pax check. M-02 waits for a valid M-01 qualification and new cost approval.

Both pods were terminated after evidence retrieval. The pre-existing exited L4
pod was not changed. The estimated spend is about `$0.96` of the `$6` cap.
