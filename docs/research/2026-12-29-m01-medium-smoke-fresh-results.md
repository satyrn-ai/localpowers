# M-01 Medium smoke fresh-worker results

- Date: 2026-12-29
- Status: complete. This is a non-counted fresh-worker M-01 smoke. It
  confirms the in-process Pax four-prompt fix and M-01 qualification. It makes
  no comparative claim and does not authorize M-02.
- Related records:
  [M-01 Medium smoke plan](2026-12-29-m01-medium-smoke-plan.md),
  [M-01 Medium smoke results](2026-12-29-m01-medium-smoke-results.md), and
  [Pax four-prompt sandbox fix](2026-12-29-pax-four-prompt-sandbox-fix.md).
- Raw evidence root:
  `localpowers-evidence/m01-medium-smoke-fresh-2026-12-29`
- Manifest:
  `localpowers-evidence/m01-medium-smoke-fresh-2026-12-29.manifest.jsonl`,
  SHA-256 `3828fbbf1b65df1ae9db6733d1087503bb3a4665ca4b139547eef6298e8c9b1e`,
  12 files.

## Stack and fresh workers

| Item | Value |
| --- | --- |
| Satyrn Evals at run | `7e2f888` |
| Satyrn Evals setup archive | `ee74922` |
| Satyrn Agent | `caaaadd` |
| ds4-py | `65584c7` |
| Nono Python package | `0.16.0+satyrn.1` |
| Model | `satyrn-local/ternary-bonsai-2-9b`, context window 20,480 |
| Weights SHA-256 | `3561df7ac7d26a71ffa991ac2db740b10841c3a350aa2676ccd3ff5d428b4e8b` |
| Model profile SHA-256 | `14889906891bb7b0d768a37d44dc4aa3dc2b084125648a92537f5b6ff16fb3f4` |
| Host profile SHA-256 | `604841f2f8dfa3c0e329d0d027ce4891b6380b1e23f9a1bd6015c5f26c87b6fd` |
| Native library SHA-256 | `9a329b317d3042c069f11b3d19e401eab7d18d2e0c02883bbb17ec28c853b8cd` |
| ABI manifest SHA-256 | `bcbb8505fbd26e573ae3cf737ef8fd1772ad0342383eca5f731dd49ff3f71442` |
| Case | `agentclinic-medium-r2`, SHA-256 `78db1fa4efcde1e72665c0a8ca11d036d0426b24176c5abfc6de49fb6f842a0a` |
| Workers | Two Secure NVIDIA GeForce RTX 4090 24 GB pods in EUR-IS-2, driver `595.112.13`, cgroup v2 |
| Image | `runpod/pytorch:3.1.1-cu1320-torch2150-ubuntu2404` |
| Rate and cap | `$0.89/hr` per worker, `$6` cap, two-hour stop per worker |
| Estimated spend | about `$1.45`, below the `$6` cap |

The setup used clean archive `m01-smoke-code-clean3.tgz`, SHA-256
`37a0faa3d37fb3119b7fb2ce0142314933eb03dc7dc4b510016870bd38f65935`. The final
archive is `m01-smoke-code-clean4.tgz`, SHA-256
`d8e9a8c17ee3aab38a00f4cbde39d1f2924314a6ff8863048608a70ef6cf1e6b`, with
1,735 tracked files. Both worker trees matched the final archive manifest with
zero missing, zero bad, and zero unexpected files. The initial archive has no
`.pydantic-ai-harness`, `.venv`, `.ds4`, or `.git` members.

Both workers passed the model-free four-prompt Pax check in bootstrap. The
check uses four prompts in one process and one session, and it fails if
`_run_child` runs. The installed ds4-py and Satyrn Agent source digests
matched the reviewed tree on both workers. The native library and ABI manifest
came from one canonical build and were copied to both workers.

## Fresh stack validation

The first validation attempt failed on both workers. It is retained under
`validate-stock-attempt1` and `validate-pax-attempt1`. Both results were
`sandbox_failed` with exit code 125, and the launcher error was
`Path does not exist: /dev/nvidia-caps`. Satyrn Evals `7e2f888` makes the
`/dev/nvidia-caps` grant conditional on the path existing. The two changed
Evals files were copied to both workers, and each tree matched the clean4
manifest. No M-01 model trial ran before this fix.

After the fix:

- `satyrn-evals qualify --case agentclinic-medium-r2` passed on both workers.
- The LPE7 short-prompt validation smoke was mechanically valid on both
  workers, with CUDA full offload on an RTX 4090, cleanup complete, and no
  `mktemp`, outside-workspace, or permission-denied trace hits.

| Measure | Worker 1 stock | Worker 2 Pax |
| --- | ---: | ---: |
| Case | `agentclinic-workshop-01-complaints-board-lpe7-short-prompt` | Same |
| Outcomes | failed | failed |
| Checks | 7/13 | 11/13 |
| Turns | 46 | 29 |
| Tool calls | 51 | 32 |
| Failed tool calls | 4 (`list_directory` 3, `edit_file` 1) | 0 |
| Tokens, input / output / total | 14,057 / 6,446 / 20,503 | 10,549 / 4,531 / 15,080 |
| Compactions | 1 | 0 |
| Wall time | 124.7s | 141.1s |

## M-01 smoke trials

Each worker ran one `agentclinic-medium-r2` trial outside counted directories.
Worker 1 used `satyrn-agent` with
`read_file,write_file,edit_file,run_command`. Worker 2 used
`satyrn-agent-pax` with `read_file,write_file,edit_file,shell`. Both trials
disabled context discovery, skill discovery, plugins, extensions, acceptance
gates, loop recovery, completion follow-up, and remediation.

| Measure | Worker 1 stock | Worker 2 Pax |
| --- | ---: | ---: |
| Mechanical status | valid | valid |
| Status | failed | failed |
| Agent exit code | 0 | 0 |
| Checks | 0/18 | 1/18 |
| Turns | 24 | 278 |
| Tool calls | 20 | 274 |
| Failed tool calls | 1 (`write_file`) | 6 (`read_file` 1, `edit_file` 5) |
| Tokens, input / output / total | 2,997 / 6,563 / 9,560 | 102,706 / 41,996 / 144,702 |
| Compactions | 0 | 10 |
| Wall time | 228.6s | 1,076.4s |
| Prompt spans | 4 | 4 |
| Turns per prompt span | 9, 6, 4, 5 | 18, 25, 35, 200 |
| GPU and offload | RTX 4090, full | RTX 4090, full |
| Cleanup | complete, no error | complete, no error |
| False completion | yes | yes |

The stock trial completed four prompt spans in one process, with four
`agent_start` and `agent_end` pairs. Its trace has no `mktemp`,
outside-workspace, or permission-denied text. One `write_file` call returned
`isError`. No per-prompt workspace snapshots exist, so the record supports
the final grade and the observed spans only.

The Pax trial completed four prompt spans in one process, with four
`configuration_effective` records and four `agent_start` and `agent_end`
pairs. All four prompt runs reached `run_end` with status `success`. The Pax
session database holds one conversation with 77 messages, and the conversation
search text includes the earlier Phase 1 request from the fourth prompt. This
shows conversation history retention across the four prompts. The fourth
prompt span used 200 turns. The trace has no `mktemp`, outside-workspace, or
permission-denied text. The only passed check is
`grader_tests/test_phase2_board.py::test_seed_complaint_count_is_preserved`.
The Pax stdout file is empty, and the stderr file holds four CUDA startup
blocks. The Pax trial is mechanically valid and failed the task checks. It is
not a stack or sandbox fault.

## Deployment notes and limits

- The fresh-worker validation caught the absent `/dev/nvidia-caps` path. The
  optional grant fix at Satyrn Evals `7e2f888` closes this portability gap.
- Clean archive generation now uses `scripts/build-deployment-archive.py`.
  The worker bootstrap enforces the installed ds4-py and Agent source digests,
  runs the model-free four-prompt Pax check, and verifies the model digest
  before it accepts the worker. Model download uses a temporary file and an
  atomic rename after the digest check.
- The Nono fork still builds from Git source on a fresh worker. A cached Linux
  wheel or a host toolchain qualification check remains open.
- The completion-follow-up plus prompt-sequence regression remains open.
- The two smoke trials are non-counted and separate from any M-02 sample.
  Each frontend has one trial. The result gives no comparative claim. M-01
  qualification is complete, and M-02 needs fresh approval.

Both pods were terminated after evidence retrieval. The pre-existing exited L4
pod was not changed. The setup used about 98 pod-minutes in total, about
`$1.45` of the `$6` cap.
