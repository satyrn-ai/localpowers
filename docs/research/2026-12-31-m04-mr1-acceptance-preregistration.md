# M-04 MR-1 per-feature acceptance contract preregistration

- Date: 2026-12-31
- Status: FROZEN before slot 1 on 2026-12-31 under the owner's approval to
  proceed with the `$4` compute cap. No paid slot has started at freeze time.
  The two-hour pod limit and assistant shutdown owner are frozen.
- Purpose: screen the MR-1 per-feature public acceptance gate against a fresh
  matched plain Pax control on the same acceptance case and frozen Easy bundle.
- Related records:
  [Medium remedy register](2026-12-30-medium-remedy-register.md),
  [M-04 design](../specs/2026-12-30-m04-per-feature-acceptance-contract-design.md),
  [Feature acceptance contract](../feature-acceptance-contract.md),
  [M-04 plan](../plans/2026-12-30-m04-per-feature-acceptance-contract.md),
  [M-03 post-fix control results](2026-12-30-m03-presence2-control-results.md),
  and `PATHS.md`.

## Question and claims boundary

Can the MR-1 ordered public acceptance gate improve valid passes and reduce
false completions on the Feature edition compared with matched plain Pax on the
same public check files? This is an n=1 per arm screen. It makes no winner
claim and no pass-rate claim; an overnight larger-n confirmation must follow
the screen.

## Fixed stack and model

| Item | Frozen value |
| --- | --- |
| Satyrn Evals | `6c5ef59` (integration merge of MR-1 acceptance contract and validation overrides) |
| Satyrn Agent | `63c4078` (integration merge of MR-1 ordered acceptance contracts) |
| ds4-py | `45e4cc236f22e672ee25eb87df68dd8136983fb4` |
| Nono Python package | `0.16.0+satyrn.1` |
| Native library SHA-256 | `6451555ddf64adf1aa9ba38ee310d4e6bb6026a929bc37e78484b192176c972d` |
| ABI manifest SHA-256 | `d9af52db69a15712231d1fce8fbb6c622196f5934718ecccbcf048d5f25b79ce` |
| Deployment archive | `m04-code-clean.tgz`, SHA-256 `2d57d09819a4ffc33b0845ef360143bd94dbaddab737609546690ce958744cd4` |
| Tree manifest SHA-256 | `096b04f50a617e86d1c2a2dbb4a8680e3896250330f6cbb3bf45e68aa766067b` |
| Case | `agentclinic-medium-r2-feature-easy-acceptance`, hash `b293b1945a13bd8a7486fd620ea14e0f8f0bda1b4e7a339d5aa14cba8d3ea12f` |
| Model | `satyrn-local/ternary-bonsai-2-9b`, context 20,480 |
| Weights SHA-256 | `3561df7ac7d26a71ffa991ac2db740b10841c3a350aa2676ccd3ff5d428b4e8b` |
| Model profile SHA-256 | `14889906891bb7b0d768a37d44dc4aa3dc2b084125648a92537f5b6ff16fb3f4` |
| Host profile SHA-256 | `604841f2f8dfa3c0e329d0d027ce4891b6380b1e23f9a1bd6015c5f26c87b6fd` |
| Agent and allowlist | `satyrn-agent-pax`; `read_file,write_file,edit_file,shell` |
| Other policy | No plugin, extension, loop recovery, completion follow-up, minimum remediation, or model profile |
| Short validation smoke | `agentclinic-medium-r2-feature-easy`, one prompt, request limit 40, 300 s agent timeout |

Qualification of the acceptance case passed on `6c5ef59` with the local host
profile. The case adds only the four public acceptance files and the ordered
declaration to the frozen Feature edition and Easy bundle.

## Fixed arms and schedule

| Arm | Case | Gate flags | Purpose |
| --- | --- | --- | --- |
| Control | `agentclinic-medium-r2-feature-easy-acceptance` | none | Fresh matched plain Pax on the same public check files |
| Gate | `agentclinic-medium-r2-feature-easy-acceptance` | `--require-verification --acceptance-goal` | MR-1 per-feature acceptance enforcement |

The screen uses **one fresh slot per arm**: C1 and G1, on two fresh cgroup-v2
workers in parallel. There is no replacement slot and no early stop on an
outcome. Keep missing, invalid, and unstarted slots in the fixed two-slot
denominator.

## Budget, hardware, and shutdown

| Item | Frozen value |
| --- | --- |
| GPU and region | Secure NVIDIA GeForce RTX 4090 24 GB in EUR-IS-2 |
| Image | `runpod/pytorch:3.1.1-cu1320-torch2150-ubuntu2404` |
| Host requirement | Mounted cgroup v2 before upload or setup |
| Storage | 50 GB container disk; mount existing model volume if visible, else download the 2 GB weights |
| Lifetime limit | Two hours per pod from creation |
| Rate | `$0.89/hr` |
| Expected spend | About `$1.00` to `$2.00` for the two screening pods including setup and validation |
| Cap | `$4` new compute for this screen, approved by the owner |
| Shutdown owner | Assistant |
| Cleanup | Terminate both pods after evidence retrieval |

The slow counted four-prompt slot keeps its fixed four prompts, request limit
200, and 1,200-second agent timeout unless the owner approves a preregistered
timeout change. Validation uses the short validation smoke `agentclinic-medium-r2-feature-easy` with one prompt, request limit 40, and 300-second agent timeout. The two workers are W1 for `C1` and W2 for `G1`.

## Qualification and stop rules

Before slot 1: the acceptance case qualifies; the archive tree and digests
match; the native library and ABI manifest match; the model/host/model profiles
match; the skill activation probe and qualification pass; and one short
validation smoke returns mechanical validity, CUDA full offload, complete
cleanup, no forbidden trace text, and a matching skill tree hash. Stop the block
on a worker qualification failure, validation failure, configuration mismatch,
or risk to the cap. Do not start a slot after a failed validation gate.

## Measures and decision rule

Report the public `result.json` records. Report fixed-sample and valid-only
passes, all-record and valid-only check fractions, false completions, gate
false accepts, per-feature validation opportunities, acceptance checks,
rejections, accepts, exhaustions, repairs, premature stops, later-feature
effects, tokens, turns, tool calls, compactions, wall time, and cost. Record
mechanical status, exit code, outcome reason, cleanup, and errors. Keep the
original Easy/Feature cohorts separate.

The screen is descriptive: a direction is a prompt for an overnight larger-n
confirmation, not a winner claim. Gate exhaustion is a valid failed model
outcome; request-limit, timeout, parser, compaction, cleanup, and grader faults
remain invalid.
