# M-02 plain Medium baseline results

- Date: 2026-12-30
- Status: complete. This is the exploratory n=4 per frontend plain Medium
  iteration. It is not the final M-02 baseline. It is descriptive and makes no
  comparative claim and no significance claim.
- Preregistration:
  [M-02 plain Medium baseline preregistration](2026-12-29-m02-plain-medium-baseline-preregistration.md),
  amended before slot 1 from 16 slots to 8 slots.
- Related records:
  [M-01 Medium smoke fresh-worker results](2026-12-29-m01-medium-smoke-fresh-results.md)
  and [SATYRN local integration continuation](2026-12-29-satyrn-local-integration-fixes-continuation.md).
- Raw evidence root:
  `localpowers-evidence/m02-plain-medium-baseline-2026-12-29`
- Manifest:
  `localpowers-evidence/m02-plain-medium-baseline-2026-12-29.manifest.jsonl`,
  SHA-256 `b2c7d021748fb9a91574a479af4b060675ab3d637db6b20221dce8c10b798e81`,
  18 files.

## Stack, workers, and validation

| Item | Value |
| --- | --- |
| Satyrn Evals | `3f59e78` (code `7e2f888`) |
| Satyrn Agent | `caaaadd` |
| ds4-py | `65584c7` |
| Nono Python package | `0.16.0+satyrn.1` |
| Model | `satyrn-local/ternary-bonsai-2-9b`, context window 20,480 |
| Weights SHA-256 | `3561df7ac7d26a71ffa991ac2db740b10841c3a350aa2676ccd3ff5d428b4e8b` |
| Model profile SHA-256 | `14889906891bb7b0d768a37d44dc4aa3dc2b084125648a92537f5b6ff16fb3f4` |
| Host profile SHA-256 | `604841f2f8dfa3c0e329d0d027ce4891b6380b1e23f9a1bd6015c5f26c87b6fd` |
| Native library SHA-256 | `e82fb2cea981e393f7960a629cf77f16261544077560ea3ec2e3eb8a27f39051` |
| ABI manifest SHA-256 | `ebd2ed667043274e9e5ab3f996e844250d526ccf2dd79e2b5ca89a21b9c7d1f5` |
| Case | `agentclinic-medium-r2`, SHA-256 `78db1fa4efcde1e72665c0a8ca11d036d0426b24176c5abfc6de49fb6f842a0a` |
| Workers | Four fresh Secure NVIDIA GeForce RTX 4090 24 GB pods in EUR-IS-2, driver `595.112.13`, cgroup v2 |
| Image | `runpod/pytorch:3.1.1-cu1320-torch2150-ubuntu2404` |
| Rate and cap | `$0.89/hr` per worker, `$12` cap, two-hour stop per worker |
| Deployment archive | `m02-code-clean.tgz`, SHA-256 `013db637a85f4ea4ebf56fb860d3de5cb602eaf2e684853462cebc347c90c502` |
| Estimated spend | about `$4.65`, below the `$12` cap |

All four workers matched the archive tree with 1,735 files, zero missing, zero
bad, and zero unexpected files. All four passed the model-free four-prompt Pax
check and matched the installed ds4-py and Satyrn Agent source digests. The
canonical native library and ABI manifest matched on all four workers.

All four workers passed `satyrn-evals qualify --case agentclinic-medium-r2`.
All eight LPE7 short-prompt validation smokes were mechanically valid with
CUDA full offload and complete cleanup. Their trace inspection found no
`mktemp`, outside-workspace, or permission-denied text. Validation was outside
counted directories.

## Fixed sample and outcomes

The sample was 4 stock slots and 4 Pax slots on four workers. All 8 scheduled
slots wrote `result.json`. There were no invalid slots, no missing records,
and no unstarted slots.

| Slot | Worker | Frontend | Status | Checks | Turns | Tool calls | Failed tools | Tokens | Compactions | Wall | False completion |
| --- | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| S1 | W1 | stock | failed | 1/18 | 20 | 16 | 0 | 8,363 | 0 | 242.4s | yes |
| P1 | W1 | Pax | failed | 2/18 | 38 | 34 | 0 | 19,839 | 1 | 313.6s | yes |
| P2 | W2 | Pax | failed | 5/18 | 98 | 94 | 2 | 77,419 | 6 | 345.6s | yes |
| S2 | W2 | stock | failed | 1/18 | 21 | 17 | 1 | 10,608 | 0 | 239.4s | yes |
| S3 | W3 | stock | failed | 2/18 | 20 | 16 | 0 | 8,147 | 0 | 239.9s | yes |
| P3 | W3 | Pax | `agent_failed` | 7/18 | 207 | 203 | 9 | 161,852 | 11 | 902.3s | no |
| P4 | W4 | Pax | failed | 2/18 | 288 | 284 | 12 | 167,823 | 13 | 946.1s | yes |
| S4 | W4 | stock | failed | 3/18 | 21 | 17 | 1 | 10,338 | 0 | 88.7s | yes |

P3 is mechanically valid and has `outcome_reason: parser_error`. Its agent
exit code is 1. The other seven slots have agent exit code 0 and failed checks,
so they are false completions. All 8 slots have complete cleanup and CUDA full
offload on an RTX 4090. No trace has `mktemp`, outside-workspace, or
permission-denied text.

## Aggregate results

| Measure | Stock | Pax | All |
| --- | ---: | ---: | ---: |
| Scheduled slots | 4 | 4 | 8 |
| Valid slots | 4 | 4 | 8 |
| Fixed-sample passes | 0/4 | 0/4 | 0/8 |
| Valid-only passes | 0/4 | 0/4 | 0/8 |
| All-record checks | 7/72 (9.7%) | 16/72 (22.2%) | 23/144 (16.0%) |
| Valid-only checks | 7/72 (9.7%) | 16/72 (22.2%) | 23/144 (16.0%) |
| False completions | 4 | 3 | 7 |
| Missing records / unstarted | 0 / 0 | 0 / 0 | 0 / 0 |
| Tokens total / median / max | 37,456 / 9,350.5 / 10,608 | 426,933 / 119,635.5 / 167,823 | 464,389 / 15,223.5 / 167,823 |
| Turns total / median / max | 82 / 20.5 / 21 | 631 / 152.5 / 288 | 713 / 29.5 / 288 |
| Tool calls total | 66 | 615 | 681 |
| Failed tool calls total | 2 | 23 | 25 |
| Compactions total | 0 | 31 | 31 |
| Wall total / median / max | 810.5s / 239.7s / 242.4s | 2,507.7s / 624.0s / 946.1s | 3,318.1s / 278.0s / 946.1s |

The total token sum is 464,389. The cost per valid pass is undefined because
there are zero passes. The sample is too small for a comparative claim.
Stock shows a short, repeatable run with low resource use and a false
completion in every slot. Pax shows large token, turn, tool, compaction, and
wall-time spread. The largest Pax trial used 167,823 tokens, 288 turns, 284
tool calls, 13 compactions, and 946.1s. The total estimated run cost is `$4.65`,
below the `$12` cap.

## Feature outcomes

All 8 trials entered and completed all four prompt spans. No feature was
skipped. All trials reached `agent_end` for each feature span. Per-feature
tokens, turns, tool calls, failed tool calls, compactions, and wall time come
from the matching trace span and session boundaries.

| Feature | Entered / completed | Checks all | Tokens | Turns | Tool calls | Failed tools | Compactions | Wall total / median / max |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 Home Page | 8/8 / 8/8 | 3/32 | 52,632 | 130 | 122 | 2 | 2 | 234.1s / 13.4s / 96.0s |
| 2 Complaints Board | 8/8 / 8/8 | 15/48 | 23,613 | 61 | 53 | 0 | 0 | 96.2s / 10.2s / 24.2s |
| 3 Add Complaint | 8/8 / 8/8 | 5/24 | 52,726 | 82 | 74 | 3 | 3 | 244.1s / 13.3s / 92.6s |
| 4 Resolve and Reopen | 8/8 / 8/8 | 0/40 | 335,418 | 440 | 432 | 20 | 26 | 1,684.6s / 30.8s / 776.5s |

Feature 4 dominates the expensive failures. It contains 335,418 of the
464,389 tokens, 440 of the 713 turns, and 26 of the 31 compactions. Its check
fraction is 0/40. Feature 1 and Feature 3 also show failures in navigation,
layout, and add-form checks. No per-prompt workspace snapshot exists. Earlier
correctness is unknown. Do not claim a regression from these final grades.

The most frequent failed checks are the Phase 1 HTML and navigation checks
(8/8 failed), the shared layout check (8/8), the seed complaint details check
(8/8), the add form check (8/8), and five Phase 4 identity, resolve, reopen,
and order checks (8/8 each). The seed complaint count check passed in 7 of 8
slots.

## Cost and limits

The estimated cost is about `$4.65` from about 312 pod-minutes across four
pods at `$0.89/hr`. The Runpod billing read after termination showed `$0.93`
posted because the current-hour bucket had not settled. The previous M-01
billing settled at its wall-time estimate. Treat `$4.65` as the estimate until
the final invoice settles. All four pods were terminated after retrieval. The
pre-existing exited L4 pod was not changed.

This is an exploratory iteration. It does not replace the final M-02 baseline.
It does not authorize a remedy or M-03. The updated Medium remedies handoff
sets the next progression: measure the Easy bundle on Medium, freeze it as the
common base for Medium remedies and workflow comparisons, then carry the
resulting Medium configuration into Hard. Keep this exploratory M-02 record
separate from that future comparison.
