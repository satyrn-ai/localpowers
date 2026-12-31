# M-04 MR-1 acceptance cleared-note repair screen 3 preregistration

- Date: 2026-12-31
- Status: FROZEN before screen 3 slot 1 under the owner's overnight GPU
  pre-authorization (8-hour window, total GPU cap `$20`). No paid slot in this
  block has started at freeze time. The earlier cleared-note block stopped at
  worker preflight because host `81.27.69.179` did not expose cgroup v2; screen
  2 then exposed three fixed faults recorded in its results. Both earlier
  blocks stay separate.
- Purpose: run matched plain Pax control C1 and MR-1 gate G1 after the
  cleared-tool-results note recovery repair at ds4-py `a3bc941`, on two
  preflighted cgroup-v2 workers.
- Related records:
  [screen 2 results](2026-12-31-m04-mr1-acceptance-cleared-note-screen2-results.md),
  [fixed-stack screen results](2026-12-31-m04-mr1-acceptance-fixed-screen-results.md),
  [fixed-stack screen preregistration](2026-12-31-m04-mr1-acceptance-fixed-preregistration.md),
  [M-04 design](../specs/2026-12-30-m04-per-feature-acceptance-contract-design.md),
  and [overnight work plan](2026-12-31-overnight-work-plan.md).

## Fixed stack and model

| Item | Frozen value |
| --- | --- |
| Satyrn Evals | `a9b6920` |
| Satyrn Agent | `25b9154e95848fe92e1d0ccf4d61aa044e0dddeb` |
| ds4-py | `1d17b2beaacb31f8bf0f70581575635905999535` |
| Native library SHA-256 | `6451555ddf64adf1aa9ba38ee310d4e6bb6026a929bc37e78484b192176c972d` |
| ABI manifest SHA-256 | `d9af52db69a15712231d1fce8fbb6c622196f5934718ecccbcf048d5f25b79ce` |
| Deployment archive | `m04-code-clean-1d17b2b.tgz`, SHA-256 `1eb4894ee97f161b5c543e3ed1514381e9e6f493cc9df26cde2349558928ce02` |
| Tree manifest SHA-256 | `f7c86f7781cf6c53ee47bf2c5ca3da001283131428db8b84702b7f978f5cb55f` |
| Case | `agentclinic-medium-r2-feature-easy-acceptance`, hash `b293b1945a13bd8a7486fd620ea14e0f8f0bda1b4e7a339d5aa14cba8d3ea12f` |
| Model | `satyrn-local/ternary-bonsai-2-9b`, context 20,480 |
| Weights SHA-256 | `3561df7ac7d26a71ffa991ac2db740b10841c3a350aa2676ccd3ff5d428b4e8b` |
| Model profile SHA-256 | `14889906891bb7b0d768a37d44dc4aa3dc2b084125648a92537f5b6ff16fb3f4` |
| Host profile SHA-256 | `604841f2f8dfa3c0e329d0d027ce4891b6380b1e23f9a1bd6015c5f26c87b6fd` |
| Agent and allowlist | `satyrn-agent-pax`; `read_file,write_file,edit_file,shell` |
| Validation smoke | `agentclinic-medium-r2-feature-easy`, one prompt, request limit 40, 300 s timeout |

ds4-py `1d17b2b` rejoins a bound merged request to its separate canonical
requests for compaction and applies cleared-note recovery during normal request
keying. Satyrn Agent `25b9154` runs acceptance checks with the seeded project
interpreter and matches Goal exhaustion to the host output retry budget. Full
ds4-py suite: 3,366 passed, 23 skipped; Agent suite: 915 passed, 35 skipped;
`prek run --all-files` passed on both.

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
