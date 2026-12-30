# M-03 post-fix Feature edition control preregistration

- Date: 2026-12-30
- Status: frozen before slot 1 under the owner's instruction to write the fresh
  preregistration and run the next control on the repaired stack.
- Purpose: run the next four-slot plain Pax control on
  `agentclinic-medium-r2-feature-easy` with the Bonsai 2 9B presence-window
  fix and the Pydantic AI compaction text-content fix. Keep all earlier
  M-03 blocks separate as their own native or Python stack cohorts.
- Related records: [F4 compaction-vision false positive fix](2026-12-30-f4-compaction-vision-fix.md),
  [M-03 presence-repaired control results](2026-12-30-m03-presence-repaired-control-results.md),
  [Bonsai 2 9B presence-window repair](2026-12-30-bonsai-presence-window-repair.md),
  and [Medium remedy register](2026-12-30-medium-remedy-register.md).

## Question and fixed setup

The previous presence-repaired M-03 control used ds4-py `0f17468`; its F4 slot
failed after a `clear_tool_results` compaction because ds4-py rejected a
text-only rendered compaction request as image input. ds4-py `4f89b08` fixes
that false positive while keeping the image refusal. The Bonsai 2 9B
presence-window repair at Agent `3a7a775` and native library `6451555d...`
remains in the stack.

This control uses the same qualified Feature edition
`agentclinic-medium-r2-feature-easy` with hash
`d2db34d56d090b404887876dc6182856ad356a2348c166333e66293146a6ddd8` and the
frozen Easy bundle. The task, prompts, grader, baselines, 18 expected checks,
model, host profile, and sampling stay fixed.

| Item | Frozen value |
| --- | --- |
| Arm | Fresh plain Pax with frozen Easy bundle |
| Case | `agentclinic-medium-r2-feature-easy` (`d2db34d5...`) |
| Agent | `satyrn-agent-pax`, tool allowlist `read_file,write_file,edit_file,shell` |
| Satyrn Evals | `4b25636` (code `f7124bd`) |
| Satyrn Agent | `3a7a775` |
| ds4-py | `4f89b08` |
| Nono Python package | `0.16.0+satyrn.1` |
| Model | `satyrn-local/ternary-bonsai-2-9b`, context window 20,480 |
| Weights SHA-256 | `3561df7ac7d26a71ffa991ac2db740b10841c3a350aa2676ccd3ff5d428b4e8b` |
| Model profile SHA-256 | `14889906891bb7b0d768a37d44dc4aa3dc2b084125648a92537f5b6ff16fb3f4` |
| Host profile SHA-256 | `604841f2f8dfa3c0e329d0d027ce4891b6380b1e23f9a1bd6015c5f26c87b6fd` |
| Native library SHA-256 | `6451555ddf64adf1aa9ba38ee310d4e6bb6026a929bc37e78484b192176c972d` |
| ABI manifest SHA-256 | `d9af52db69a15712231d1fce8fbb6c622196f5934718ecccbcf048d5f25b79ce` |
| Deployment archive | `presence2-code-clean.tgz`, SHA-256 `919d48e29d3bb8502f4fcc0d692703f60501f6084a217dd9b7c007fe1c6815fa`, 1,805 files |
| Tree manifest SHA-256 | `e479595ba707981a0cdaebef31cbb66149fe2a577bb65154f66f4fac86c1956a` |
| qwen35 patch series | `0001-0123`; materialized tree hash `e9704d1ec3c76f383533d1b73f179a543406e5d8` |

Use the fast worker bootstrap with the pinned canonical native library (no
per-worker CUDA rebuild), tree verification, model-free four-prompt Pax check,
qualification, and one LPE7 validation smoke per worker. Automatic context and
skill discovery stay off; no plugin, extension, acceptance gate, loop recovery,
completion follow-up, remediation, or model profile loads.

## Fixed sample, schedule, and cost

The sample is 4 fresh plain Pax control slots. Each worker runs one slot in
fixed order: W1 F1, W2 F2, W3 F3, W4 F4. Use fresh Secure NVIDIA GeForce RTX
4090 24 GB workers in EUR-IS-2, image
`runpod/pytorch:3.1.1-cu1320-torch2150-ubuntu2404`, existing global model
volume `cmy04qvem000107l2egyz43vh` at `/workspace`, and 50 GB container disk.
Require mounted cgroup v2 before upload or setup. Run sequentially when only
one eligible host is available. Terminate each pod after evidence retrieval.

Earlier M-03 blocks and local build spend are estimated at about `$5.79` of
the owner's `$8` combined M-03 cap. This control is capped at the remaining
balance (about `$2.21`) and expected to spend about `$1.66` at `$0.89/hr`, so
total M-03 spend stays below `$8`. Shutdown owner: assistant. Two-hour lifetime
bound per pod from creation.

## Qualification and reporting

Require qualification for `agentclinic-medium-r2-feature-easy` and one LPE7
validation smoke on every worker; require mechanical validity, CUDA full
offload, complete cleanup, and no `mktemp`, outside-workspace, or
permission-denied trace text. Keep missing or unstarted slots in the 4-slot
denominator. Report prompt entry, successful prompt end, and final grader
checks separately; earlier correctness remains unknown because no per-prompt
snapshots exist. Report false completions, resource use, per-check results, and
cost. No significance claim or winner. Do not pool this block with any earlier
M-03 or transfer cohort.

Evidence goes outside Git under
`localpowers-evidence/m03-presence2-control-2026-12-30` with a manifest and
SHA-256.
