# M-04 MR-1 acceptance larger-n confirmation preregistration

- Date: 2026-12-31
- Status: FROZEN before confirmation wave 1 slot 1 under the owner's overnight
  GPU pre-authorization (8-hour window, total GPU cap `$20`). No paid slot in
  this block has started at freeze time.
- Purpose: measure the MR-1 ordered per-feature acceptance gate on a larger
  fixed sample after the valid screen 3 on ds4-py `1d17b2b`.
- Related records:
  [screen 3 results](2026-12-31-m04-mr1-acceptance-cleared-note-screen3-results.md),
  [screen 3 preregistration](2026-12-31-m04-mr1-acceptance-cleared-note-screen3-preregistration.md),
  [screen 2 results](2026-12-31-m04-mr1-acceptance-cleared-note-screen2-results.md),
  [M-04 design](../specs/2026-12-30-m04-per-feature-acceptance-contract-design.md),
  [Feature acceptance contract](../feature-acceptance-contract.md), and
  [overnight work plan](2026-12-31-overnight-work-plan.md).

## Question and claims boundary

Does the MR-1 ordered public acceptance gate change valid completion, false
completion, per-feature acceptance, or resource use compared with matched
plain Pax on the same Feature edition and public check files? The screen 3
block is a separate n=1 block with two valid slots. This confirmation
predeclares four fresh slots per arm. Both blocks stay separate in records; a combined descriptive table is
allowed but is not preregistered as the primary analysis.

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

## Fixed arms and schedule

| Arm | Case | Gate flags | Slots |
| --- | --- | --- | --- |
| Control | `agentclinic-medium-r2-feature-easy-acceptance` | none | C2, C3, C4, C5 |
| Gate | `agentclinic-medium-r2-feature-easy-acceptance` | `--require-verification --acceptance-goal` | G2, G3, G4, G5 |

Run in two parallel waves; each pod runs its assigned slots sequentially. Wave
1 uses W1 for C2 then C3 and W2 for G2 then G3. Wave 2 uses W3 for C4 then C5
and W4 for G4 then G5 when capacity allows; if capacity requires another pod
order, preserve the fixed slot order and arm pairing, and record the order.
Start no counted slot until its worker passes setup, digest verification, case
qualification, and the short validation smoke. If one worker fails validation,
its assigned slots stay missing in the fixed eight-slot denominator; do not
replace the pod, and continue other workers that pass their gates. No optional
stopping and no early decision.

## Timeouts, budget, hardware, and shutdown

- Counted slots: four prompts, request limit 200, and a 1,800-second agent
  timeout per slot (raised from 1,200 seconds after earlier valid slots reached
  about 1,008 seconds).
- GPU and region: Secure NVIDIA GeForce RTX 4090 24 GB in EUR-IS-2.
- Image: `runpod/pytorch:3.1.1-cu1320-torch2150-ubuntu2404`.
- Host requirement: mounted cgroup v2 before upload or setup.
- Storage: 50 GB container disk; download the 2 GB weights when no model
  volume is visible.
- Lifetime limit: two hours per pod from creation.
- Rate: `$0.89/hr`; expected `$2.50` to `$3.50` for the block; block cap `$6`;
  total overnight GPU cap `$20` (owner pre-authorized).
- Shutdown owner: assistant; terminate all pods after evidence retrieval.

## Measures and decision rule

Report fixed-sample and valid-only passes, all-record and valid-only checks,
false completions, gate false accepts and true rejects, per-feature acceptance
checks, rejections, accepts, exhaustions, repairs, premature stops,
later-feature effects, tokens, turns, tool calls, compactions, wall time, and
cost. Keep invalid and missing slots in the eight-slot denominator. Use the
confirmation block for direction and uncertainty, not a winner claim.
