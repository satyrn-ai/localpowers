# M-03 repaired Feature edition control preregistration

- Date: 2026-12-30
- Status: frozen before slot 1 under the existing `$8` new-compute approval for
  the M-03 repair and control.
- Purpose: replace the inconclusive M-03 control with a fresh control on the
  repaired stack. Keep the original four records and their invalid slots.
- Related records: [M-03 results](2026-12-30-m03-feature-edition-results.md),
  [compaction history bind fault](2026-12-30-m03-compaction-history-fault.md),
  and [Easy-to-Medium transfer results](2026-12-30-easy-to-medium-transfer-results.md).

## Question and repair

The original M-03 block had two mechanically invalid slots (F2 and F3) because
Pydantic AI request-scoped tail lowering and request merging left a bound
compact request keyed in native history while canonical history kept the base
and capability requests separate. ds4-py `0f17468` reconciles those shapes in
`MessageBinder.adopt`, with a regression test covering a scripted multi-prompt
Agent run with `WrapUpAtLimits`, compaction, and a following prompt. The full
ds4-py suite passed 3,358 tests with 23 skipped; `prek` and `ty` passed.

The repaired control uses the same qualified Feature edition
`agentclinic-medium-r2-feature-easy` with hash
`d2db34d56d090b404887876dc6182856ad356a2348c166333e66293146a6ddd8`
and the frozen Easy bundle. The task, prompts, grader, baselines, expected 18
checks, model, host profile, and sampling stay fixed. Keep the original M-03
records and report; do not replace F2 or F3.

## Fixed arm and stack

| Item | Frozen value |
| --- | --- |
| Arm | Fresh plain Pax with frozen Easy bundle |
| Case | `agentclinic-medium-r2-feature-easy` (`d2db34d5...`) |
| Agent | `satyrn-agent-pax`, tool allowlist `read_file,write_file,edit_file,shell` |
| Satyrn Evals | `c9efad2` (code `f7124bd`) |
| Satyrn Agent | `caaaadd` |
| ds4-py | `0f17468` |
| Nono Python package | `0.16.0+satyrn.1` |
| Model | `satyrn-local/ternary-bonsai-2-9b`, context window 20,480 |
| Weights SHA-256 | `3561df7ac7d26a71ffa991ac2db740b10841c3a350aa2676ccd3ff5d428b4e8b` |
| Model profile SHA-256 | `14889906891bb7b0d768a37d44dc4aa3dc2b084125648a92537f5b6ff16fb3f4` |
| Host profile SHA-256 | `604841f2f8dfa3c0e329d0d027ce4891b6380b1e23f9a1bd6015c5f26c87b6fd` |
| Native library SHA-256 | `6ea8af48583b05f862488a4489acb0c3951ec3fd4c3d5cbd3e3c5e29f5dca265` |
| ABI manifest SHA-256 | `280aace60546ea8d5cbfbdb38194a2695ffe0903fbc6b266346726084177a014` |
| Deployment archive | `repaired-code-clean.tgz`, SHA-256 `139d4edd146e16e68664a394b5af1718881e61421bedc268299024f1de230b11`, 1,804 files |
| Tree manifest SHA-256 | `913dec123a36804a4cb7285ff343f8f8c1781a990a5c8c9120b4bb1eddbac278` |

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

The previous M-03 block spent about `$1.91` of the approved `$8` new-compute
cap. This repaired control is capped at the remaining budget and expected to
spend about `$1.90` at `$0.89/hr`, so total M-03 spend stays below `$8`.
Shutdown owner: assistant. Two-hour lifetime bound per pod from creation.

## Qualification and reporting

Require qualification for `agentclinic-medium-r2-feature-easy` and one LPE7
validation smoke on every worker; require mechanical validity, CUDA full
offload, complete cleanup, and no `mktemp`, outside-workspace, or
permission-denied trace text. Keep missing or unstarted slots in the 4-slot
denominator. Report prompt entry, successful prompt end, and final grader
checks separately; earlier correctness remains unknown because no per-prompt
snapshots exist. Report false completions, resource use, per-check results, and
cost. No significance claim or winner.

Evidence goes outside Git under
`localpowers-evidence/m03-repaired-control-2026-12-30` with a manifest and
SHA-256.
