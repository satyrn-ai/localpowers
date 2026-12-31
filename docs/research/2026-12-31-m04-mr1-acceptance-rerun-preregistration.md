# M-04 MR-1 per-feature acceptance rerun preregistration

- Date: 2026-12-31
- Status: FROZEN before rerun slot 1 under the owner's instruction to fix the
  compaction fault and rerun C1 and G1. No paid rerun slot has started at
  freeze time.
- Purpose: rerun the matched plain Pax control and MR-1 gate after the Goal
  retry-feedback compaction binder repair at ds4-py `bae2371`.
- Related records:
  [first M-04 screen preregistration](2026-12-31-m04-mr1-acceptance-preregistration.md),
  [first M-04 screen results](2026-12-31-m04-mr1-acceptance-screen-results.md),
  [M-04 design](../specs/2026-12-30-m04-per-feature-acceptance-contract-design.md),
  [Feature acceptance contract](../feature-acceptance-contract.md), and
  `PATHS.md`.

## Question and claims boundary

Can the MR-1 ordered public acceptance gate improve valid passes and reduce
false completions on the Feature edition compared with matched plain Pax on the
same public check files? This is a new n=1 per arm screen. The first screen's
two invalid slots stay in that block; this is a new block with its own two
slots. It makes no winner or pass-rate claim; a larger overnight confirmation
must follow.

## Fixed stack and model

| Item | Frozen value |
| --- | --- |
| Satyrn Evals | `5225bba` (includes M-04 MR-1 merge `6c5ef59` and ds4-py lock update) |
| Satyrn Agent | `63c4078` |
| ds4-py | `bae2371f8e80a111f4eacec812b1be3811e37de8` |
| Native library SHA-256 | `6451555ddf64adf1aa9ba38ee310d4e6bb6026a929bc37e78484b192176c972d` |
| ABI manifest SHA-256 | `d9af52db69a15712231d1fce8fbb6c622196f5934718ecccbcf048d5f25b79ce` |
| Deployment archive | `m04-code-clean-bae2371.tgz`, SHA-256 `20281d383f90ac80727ff2eea65450406b0ef8f5aaa37b69432e21cf29669f06` |
| Tree manifest SHA-256 | `294b9f99049249f1c65a2f9ad99b378f666dc4d774b65179dfd0f74f90cdd3b2` |
| Case | `agentclinic-medium-r2-feature-easy-acceptance`, hash `b293b1945a13bd8a7486fd620ea14e0f8f0bda1b4e7a339d5aa14cba8d3ea12f` |
| Model | `satyrn-local/ternary-bonsai-2-9b`, context 20,480 |
| Weights SHA-256 | `3561df7ac7d26a71ffa991ac2db740b10841c3a350aa2676ccd3ff5d428b4e8b` |
| Model profile SHA-256 | `14889906891bb7b0d768a37d44dc4aa3dc2b084125648a92537f5b6ff16fb3f4` |
| Host profile SHA-256 | `604841f2f8dfa3c0e329d0d027ce4891b6380b1e23f9a1bd6015c5f26c87b6fd` |
| Agent and allowlist | `satyrn-agent-pax`; `read_file,write_file,edit_file,shell` |
| Short validation smoke | `agentclinic-medium-r2-feature-easy`, one prompt, request limit 40, 300 s timeout |

The Goal retry-feedback repair at ds4-py `bae2371` projects and renders
canonical `RetryFeedbackPart` feedback as the prepared wire prompt. Full ds4-py
suite passed with 3,364 passed and 23 skipped; `prek` passed.

## Fixed arms and schedule

| Arm | Case | Gate flags |
| --- | --- | --- |
| Control C1 | `agentclinic-medium-r2-feature-easy-acceptance` | none |
| Gate G1 | `agentclinic-medium-r2-feature-easy-acceptance` | `--require-verification --acceptance-goal` |

Run one fresh slot per arm on two fresh cgroup-v2 workers (W1 C1, W2 G1) in
parallel. No replacement slot and no early stop. Keep missing, invalid, and
unstarted slots in this block's two-slot denominator.

## Budget, hardware, and shutdown

| Item | Frozen value |
| --- | --- |
| GPU and region | Secure NVIDIA GeForce RTX 4090 24 GB in EUR-IS-2 |
| Image | `runpod/pytorch:3.1.1-cu1320-torch2150-ubuntu2404` |
| Host requirement | Mounted cgroup v2 before upload or setup |
| Storage | 50 GB container disk; download the 2 GB weights if no model volume is visible |
| Lifetime limit | Two hours per pod from creation |
| Rate | `$0.89/hr` |
| Expected spend | About `$1.00` to `$2.00` for both pods |
| Cap | `$3.02` remaining from the original `$4` M-04 screen approval |
| Shutdown owner | Assistant |
| Cleanup | Terminate both pods after evidence retrieval |

## Qualification and stop rules

Before slot 1: both workers pass setup and digest verification, both cases
qualify, the short validation smoke returns mechanical validity, CUDA full
offload, complete cleanup, no forbidden trace text, and matching identities.
Stop the block on worker qualification failure, validation failure,
configuration mismatch, or risk to the cap. Do not start a slot after a failed
validation gate. Counted slots keep four prompts, request limit 200, and a
1,200-second agent timeout.

## Measures and decision rule

Report fixed-sample and valid-only passes, all-record and valid-only checks,
false completions, gate false accepts, per-feature acceptance checks,
rejections, accepts, exhaustions, repairs, premature stops, later-feature
effects, tokens, turns, tool calls, compactions, wall time, and cost. Keep both
blocks separate. The screen is descriptive; any direction needs a larger
confirmation.
