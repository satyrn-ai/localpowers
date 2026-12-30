# M-03 presence-repaired Feature edition control preregistration

- Date: 2026-12-30
- Status: frozen before slot 1 under the owner's instruction to proceed with a
  fresh M-03 control on the repaired native library and the remaining M-03
  compute cap.
- Purpose: run the fresh plain Pax control on `agentclinic-medium-r2-feature-easy`
  with the frozen Easy bundle and the Bonsai 2 9B presence-window fix. Keep the
  earlier M-03 blocks separate as pre-fix native cohorts.
- Related records: [Bonsai 2 9B presence-window repair](2026-12-30-bonsai-presence-window-repair.md),
  [M-03 repaired control results](2026-12-30-m03-repaired-control-results.md),
  [M-03 Feature edition results](2026-12-30-m03-feature-edition-results.md),
  and [compaction history bind fault](2026-12-30-m03-compaction-history-fault.md).

## Question and fixed setup

The pre-fix `libds4` seeded the Bonsai 2 9B 64-token presence window in
`ds4_session_note_output`. The effective Satyrn Agent non-thinking profile uses
`presence_penalty = 1.5` for both stock and Pax arms, so the first token had no
prompt presence bias and the ring double-counted the sampled token. Agent
`3a7a775` patch `0123` seeds the ring in `ds4_session_begin_sampling` before the
first sample; the real-order host regression failed on old code and passed
after the fix. The canonical CUDA library was rebuilt and verified.

This control uses the same qualified Feature edition
`agentclinic-medium-r2-feature-easy` with hash
`d2db34d56d090b404887876dc6182856ad356a2348c166333e66293146a6ddd8` and the
frozen Easy bundle. The task, prompts, grader, baselines, 18 expected checks,
model, host profile, and sampling stay fixed. Keep all earlier M-03 records and
their native identities; do not pool them with this post-fix cohort.

| Item | Frozen value |
| --- | --- |
| Arm | Fresh plain Pax with frozen Easy bundle |
| Case | `agentclinic-medium-r2-feature-easy` (`d2db34d5...`) |
| Agent | `satyrn-agent-pax`, tool allowlist `read_file,write_file,edit_file,shell` |
| Satyrn Evals | `7a64a84` (code `f7124bd`) |
| Satyrn Agent | `3a7a775` |
| ds4-py | `0f17468` |
| Nono Python package | `0.16.0+satyrn.1` |
| Model | `satyrn-local/ternary-bonsai-2-9b`, context window 20,480 |
| Weights SHA-256 | `3561df7ac7d26a71ffa991ac2db740b10841c3a350aa2676ccd3ff5d428b4e8b` |
| Model profile SHA-256 | `14889906891bb7b0d768a37d44dc4aa3dc2b084125648a92537f5b6ff16fb3f4` |
| Host profile SHA-256 | `604841f2f8dfa3c0e329d0d027ce4891b6380b1e23f9a1bd6015c5f26c87b6fd` |
| Native library SHA-256 | `6451555ddf64adf1aa9ba38ee310d4e6bb6026a929bc37e78484b192176c972d` |
| ABI manifest SHA-256 | `d9af52db69a15712231d1fce8fbb6c622196f5934718ecccbcf048d5f25b79ce` |
| Deployment archive | `presence-code-clean.tgz`, SHA-256 `6aeac1f8fee80819d61a94b94f80bff3c69839f80e97da38676df9a705185d73`, 1,805 files |
| Tree manifest SHA-256 | `55bc2600ccb595f5168cba9db245a91745af4cbef69e8605bc74cbcd342180d7` |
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

Earlier M-03 controls spent about `$4.06`; including the local verification
build, about `$4.13`, of the owner's `$8` M-03 combined cap. This control is
capped at the remaining balance (about `$3.87`) and expected to spend about
`$1.90` at `$0.89/hr`, so total M-03 spend stays below `$8`. Shutdown owner:
assistant. Two-hour lifetime bound per pod from creation.

## Qualification and reporting

Require qualification for `agentclinic-medium-r2-feature-easy` and one LPE7
validation smoke on every worker; require mechanical validity, CUDA full
offload, complete cleanup, and no `mktemp`, outside-workspace, or
permission-denied trace text. Keep missing or unstarted slots in the 4-slot
denominator. Report prompt entry, successful prompt end, and final grader
checks separately; earlier correctness remains unknown because no per-prompt
snapshots exist. Report false completions, resource use, per-check results, and
cost. No significance claim or winner. Do not pool this block with pre-fix
M-03 or transfer cohorts.

Evidence goes outside Git under
`localpowers-evidence/m03-presence-repaired-control-2026-12-30` with a manifest
and SHA-256.


## Dated amendment before slot 1 (2026-12-30)

The first W1 validation smoke failed mechanically because the first rebuilt
canonical ABI manifest used only ds4-py core bindings and omitted the Satyrn
Agent extension bindings (`ds4_engine_has_dflash` and related probes were
absent). No counted slot started. The same patch tree was rebuilt in the
Satyrn Agent environment with the extension entry points present; the manifest
now has 80 bindings, including the Satyrn extension bindings, and 58 required
bindings pass with layouts ok. The corrected native identity is:
`libds4.so` SHA-256
`6451555ddf64adf1aa9ba38ee310d4e6bb6026a929bc37e78484b192176c972d`;
ABI manifest SHA-256
`d9af52db69a15712231d1fce8fbb6c622196f5934718ecccbcf048d5f25b79ce`.
The deployment archive was rebuilt from Evals `7a64a84`, Agent `3a7a775`,
and ds4-py `0f17468` after the Evals lock correction; its SHA-256 is
`6aeac1f8fee80819d61a94b94f80bff3c69839f80e97da38676df9a705185d73` and
the tree manifest SHA-256 is
`55bc2600ccb595f5168cba9db245a91745af4cbef69e8605bc74cbcd342180d7`. The
failed validation attempt stays under the evidence root as
`attempts/worker-1-validation-failure`; W1 F1 has not started.
