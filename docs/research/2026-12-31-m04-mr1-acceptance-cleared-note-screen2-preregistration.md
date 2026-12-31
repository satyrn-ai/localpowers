# M-04 MR-1 acceptance cleared-note repair screen 2 preregistration

- Date: 2026-12-31
- Status: FROZEN before screen 2 slot 1 under the owner's overnight GPU
  pre-authorization (8-hour window, total GPU cap `$20`). No paid slot in this
  block has started at freeze time. The earlier cleared-note block stopped at
  worker preflight because host `81.27.69.179` did not expose cgroup v2; no
  counted slot started and both pods were deleted.
- Purpose: run matched plain Pax control C1 and MR-1 gate G1 after the
  cleared-tool-results note recovery repair at ds4-py `a3bc941`, on two
  preflighted cgroup-v2 workers.
- Related records:
  [aborted cleared-note block evidence](2026-12-31-m04-mr1-acceptance-cleared-note-preregistration.md),
  [fixed-stack screen results](2026-12-31-m04-mr1-acceptance-fixed-screen-results.md),
  [fixed-stack screen preregistration](2026-12-31-m04-mr1-acceptance-fixed-preregistration.md),
  [M-04 design](../specs/2026-12-30-m04-per-feature-acceptance-contract-design.md),
  and [overnight work plan](2026-12-31-overnight-work-plan.md).

## Fixed stack and model

| Item | Frozen value |
| --- | --- |
| Satyrn Evals | `03223dd` |
| Satyrn Agent | `63c4078` |
| ds4-py | `a3bc94157aa9f5d90f31cc1aa5ffb010143d9aca` |
| Native library SHA-256 | `6451555ddf64adf1aa9ba38ee310d4e6bb6026a929bc37e78484b192176c972d` |
| ABI manifest SHA-256 | `d9af52db69a15712231d1fce8fbb6c622196f5934718ecccbcf048d5f25b79ce` |
| Deployment archive | `m04-code-clean-a3bc941.tgz`, SHA-256 `f17bf52d6b78b50129ada9295ded0aaae1c56972e1b5a5003ed17bbf5b88ba5c` |
| Tree manifest SHA-256 | `17cc7f4915cfde7835adb23883fbde480fa8c07f3f71a0804bf551d3dcd0bd22` |
| Case | `agentclinic-medium-r2-feature-easy-acceptance`, hash `b293b1945a13bd8a7486fd620ea14e0f8f0bda1b4e7a339d5aa14cba8d3ea12f` |
| Model | `satyrn-local/ternary-bonsai-2-9b`, context 20,480 |
| Weights SHA-256 | `3561df7ac7d26a71ffa991ac2db740b10841c3a350aa2676ccd3ff5d428b4e8b` |
| Model profile SHA-256 | `14889906891bb7b0d768a37d44dc4aa3dc2b084125648a92537f5b6ff16fb3f4` |
| Host profile SHA-256 | `604841f2f8dfa3c0e329d0d027ce4891b6380b1e23f9a1bd6015c5f26c87b6fd` |
| Agent and allowlist | `satyrn-agent-pax`; `read_file,write_file,edit_file,shell` |
| Validation smoke | `agentclinic-medium-r2-feature-easy`, one prompt, request limit 40, 300 s timeout |

ds4-py `a3bc941` normalizes the cleared-tool-results note when matching
unkeyed compaction candidates, so a changed count keeps the bound key and
`plan_tail` sees a covered transcript. Full ds4-py suite: 3,365 passed, 23
skipped; `prek run --all-files` passed.

## Fixed arms and budget

Run one fresh slot per arm in parallel: W1 control C1 with no gate flags and W2
gate G1 with `--require-verification --acceptance-goal`. Both use the same case
and public check files. Keep invalid/missing slots in this block's two-slot
denominator. No replacement slot.

- GPU and region: Secure RTX 4090 24 GB in EUR-IS-2
- Image: `runpod/pytorch:3.1.1-cu1320-torch2150-ubuntu2404`
- Disk: 50 GB; download 2 GB weights when no model volume is visible
- Lifetime: two hours per pod; `$0.89/hr`; expected `$1–2`; block cap `$4`
- Total overnight GPU cap: `$20`, owner pre-authorized for the 8-hour block
- Shutdown owner: assistant; terminate pods after evidence retrieval
- Counted slots: four prompts, request limit 200, and a 1,800-second agent
  timeout per slot (raised from 1,200 seconds after valid and invalid slots
  reached 1,008 to 1,094 seconds).

## Qualification and stop rules

Before slot 1: both workers pass setup and digest verification, both cases
qualify, the short validation smoke returns mechanical validity, CUDA full
offload, complete cleanup, no forbidden trace text, and matching identities.
Stop a worker on qualification or validation failure; do not start a slot after
a failed validation gate. Record invalid or missing slots in the two-slot
denominator. No optional stopping.

## Measures and decision rule

Report fixed-sample and valid-only passes, all-record and valid-only checks,
false completions, gate false accepts and true rejects, per-feature acceptance
checks, rejections, accepts, exhaustions, repairs, premature stops,
later-feature effects, tokens, turns, tool calls, compactions, wall time, and
cost. Keep earlier blocks separate. This screen is descriptive; follow a valid
screen with a separately preregistered larger-n confirmation under the
overnight cap.
