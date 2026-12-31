# M-04 MR-1 acceptance fixed-stack screen preregistration

- Date: 2026-12-31
- Status: FROZEN before fixed-stack slot 1 under the owner's overnight GPU
  pre-authorization (8-hour window, total GPU cap `$20`). No paid slot in this
  block has started at freeze time.
- Purpose: rerun matched plain Pax control C1 and MR-1 gate G1 after the final
  retry-feedback framework-note projection repair at ds4-py `c22e0a4`.
- Related records:
  [first screen results](2026-12-31-m04-mr1-acceptance-screen-results.md),
  [first rerun preregistration](2026-12-31-m04-mr1-acceptance-rerun-preregistration.md),
  [M-04 design](../specs/2026-12-30-m04-per-feature-acceptance-contract-design.md),
  and [overnight work plan](2026-12-31-overnight-work-plan.md).

## Fixed stack and model

| Item | Frozen value |
| --- | --- |
| Satyrn Evals | `e9fef61` |
| Satyrn Agent | `63c4078` |
| ds4-py | `c22e0a42bc8a7741e76ac127aa3a77a1b28fe5ee` |
| Native library SHA-256 | `6451555ddf64adf1aa9ba38ee310d4e6bb6026a929bc37e78484b192176c972d` |
| ABI manifest SHA-256 | `d9af52db69a15712231d1fce8fbb6c622196f5934718ecccbcf048d5f25b79ce` |
| Deployment archive | `m04-code-clean-c22e0a4.tgz`, SHA-256 `455f517fcd4fd28063b24e51dd25fac32887b040c6cc88223fdd5164c34edbe2` |
| Tree manifest SHA-256 | `5ef1443c33ffd294bf25ebc88226cb8cee0edfffc1652f6127cc4bbb2fae53c8` |
| Case | `agentclinic-medium-r2-feature-easy-acceptance`, hash `b293b1945a13bd8a7486fd620ea14e0f8f0bda1b4e7a339d5aa14cba8d3ea12f` |
| Model | `satyrn-local/ternary-bonsai-2-9b`, context 20,480 |
| Weights SHA-256 | `3561df7ac7d26a71ffa991ac2db740b10841c3a350aa2676ccd3ff5d428b4e8b` |
| Model profile SHA-256 | `14889906891bb7b0d768a37d44dc4aa3dc2b084125648a92537f5b6ff16fb3f4` |
| Host profile SHA-256 | `604841f2f8dfa3c0e329d0d027ce4891b6380b1e23f9a1bd6015c5f26c87b6fd` |
| Agent and allowlist | `satyrn-agent-pax`; `read_file,write_file,edit_file,shell` |
| Validation smoke | `agentclinic-medium-r2-feature-easy`, one prompt, request limit 40, 300 s timeout |

ds4-py `c22e0a4` adds two compaction repairs after the previous invalid blocks:
canonical `RetryFeedbackPart` projects as the prepared wire prompt, and transient
Pydantic `_FrameworkAdded` framing notes are ignored in content projection.
Tests passed: ds4-py 3,364 passed and 23 skipped; Satyrn Agent 913 passed and
35 skipped; `prek` passed.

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

The screen is descriptive n=1 per arm. If valid, follow with a separately
preregistered larger-n confirmation. If a flaw appears, fix it and continue
under the overnight plan without claiming a result for the invalid block.
