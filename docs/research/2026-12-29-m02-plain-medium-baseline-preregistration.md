# M-02 plain Medium baseline preregistration

- Date: 2026-12-29
- Status: complete. Preregistered before the first counted slot and amended
  before slot 1 by owner decision to n=4 per frontend, 8 slots total. Results
  are in [M-02 plain Medium baseline results](2026-12-30-m02-plain-medium-baseline-results.md).
  This block is an exploratory M-02 plain Medium iteration. It is not the final
  M-02 baseline. A final M-02 baseline needs a separate preregistration and
  approval. This record fixes the stack, case, sample, frontend schedule, cost
  cap, stop rules, and reporting rules. It is descriptive. It makes no
  comparative claim and no significance claim.
- Approval: owner approved the M-02 plain Medium baseline on the current stack
  with a `$12` maximum spend cap on 2026-12-29 UTC. The agent owns shutdown.
- Related records:
  [M-01 Medium smoke fresh-worker results](2026-12-29-m01-medium-smoke-fresh-results.md),
  [M-01 Medium smoke plan](2026-12-29-m01-medium-smoke-plan.md),
  [roadmap revision](2026-12-28-roadmap-easy-medium-hard-revision.md), and
  [SATYRN local integration continuation](2026-12-29-satyrn-local-integration-fixes-continuation.md).

## Question and fixed inputs

The question is where the first failure occurs across the four plain Medium
features for stock Satyrn Agent and Satyrn Agent through Pax. The baseline
precedes any selected remedy. Do not select a remedy from Easy results.

| Item | Frozen value |
| --- | --- |
| Satyrn Evals | `3f59e78` (code `7e2f888`) |
| Satyrn Agent | `caaaadd` |
| ds4-py | `65584c7` |
| Nono Python package | `0.16.0+satyrn.1` |
| Model | `satyrn-local/ternary-bonsai-2-9b`, context window 20,480 |
| Weights SHA-256 | `3561df7ac7d26a71ffa991ac2db740b10841c3a350aa2676ccd3ff5d428b4e8b` |
| Model profile SHA-256 | `14889906891bb7b0d768a37d44dc4aa3dc2b084125648a92537f5b6ff16fb3f4` |
| Case | `agentclinic-medium-r2`, SHA-256 `78db1fa4efcde1e72665c0a8ca11d036d0426b24176c5abfc6de49fb6f842a0a` |
| Prompts and checks | Four ordered prompts in one session, 18 hidden checks |
| Stock arm | `--agent satyrn-agent --tool-allowlist read_file,write_file,edit_file,run_command` |
| Pax arm | `--agent satyrn-agent-pax --tool-allowlist read_file,write_file,edit_file,shell` |

Keep context discovery and skill discovery off in both frontends. Do not load a
Localpowers plugin, extension, acceptance gate, loop recovery, completion
follow-up, or remediation. Do not pass `--apply-model-profile`. Record runtime
sampling values and seed policy. Keep missing values missing.

The deployment archive is built from pinned Git commits with
`scripts/build-deployment-archive.py`. Both workers use one canonical native
library and ABI manifest. Verify the tree, host profile, model profile,
weights, native library, and installed source digests before any counted slot.

## Fixed sample and schedule

The sample is 8 independent slots: 4 stock and 4 Pax. All 8 slots are fixed
before slot 1. No slot is replaced, retried, or added. Keep invalid trials,
missing records, and unstarted slots in the scheduled denominator. Do not make
a comparative claim from this exploratory iteration.

Four fresh Secure NVIDIA GeForce RTX 4090 24 GB workers run in EUR-IS-2,
image `runpod/pytorch:3.1.1-cu1320-torch2150-ubuntu2404`, cgroup v2. Each
worker runs one stock slot and one Pax slot. The schedule below is fixed.
Within each worker the slots run in the listed order.

| Worker | Order 1 | Order 2 |
| --- | --- | --- |
| W1 | S1 | P1 |
| W2 | P2 | S2 |
| W3 | S3 | P3 |
| W4 | P4 | S4 |

`S1` to `S4` are the stock slots. `P1` to `P4` are the Pax slots. Each slot is
one complete four-prompt trial outside any smoke or validation directory.

## Fresh stack validation before slot 1

Run these checks on every worker before its first counted slot:

1. Verify the clean archive and tracked tree manifest.
2. Verify the installed ds4-py and Satyrn Agent source digests and the
   model-free four-prompt Pax check.
3. Run `satyrn-evals qualify --case agentclinic-medium-r2` and require pass.
4. Run one LPE7 short-prompt validation smoke on each frontend outside counted
   directories. Require mechanical validity, CUDA full offload, complete
   cleanup, and no `mktemp`, outside-workspace, or permission-denied trace
   text.

If a check fails, stop the block before the first counted slot. Keep all
validation and setup records outside Git. Record the exact host, profile, and
native library digests.

## Stop rules and missing records

- Stop the block on a configuration mismatch, host identity mismatch, failed
  fresh-stack validation, or risk of exceeding the `$12` cap.
- If a counted slot writes no `result.json`, keep it as a missing record in the
  8-slot denominator. Do not retry or replace it. Continue the worker's fixed
  order when the host remains usable.
- If one worker cannot continue after a harness fault, stop that worker and
  mark its unstarted slots as unstarted. Do not move slots to another worker.
- Stop and terminate all workers after evidence retrieval. Do not change the
  sample or schedule after slot 1.

## Measurements and reporting

For every scheduled slot, report the worker, frontend, run id, mechanical
status, status, check result, false completion, invalid or missing cause,
cleanup state, and cost. A false completion is agent exit code 0 with at least
one failed check. Keep unobserved checks separate from failed checks.

Report valid passes per scheduled slot and per valid slot. Report all-record
and valid-only check fractions. The all-record fraction uses `8 * 18`
scheduled check positions. The valid-only fraction uses the 18 checks of each
valid record. Give per-check outcomes and failure causes. Do not infer a
regression without comparable earlier and later check evidence. Per-prompt
workspace snapshots are not available, so mark earlier correctness unknown.

Count features from the prompt spans in `agent.trace.jsonl`. Feature `n` is
entered when the nth `agent_start` exists and completed when the nth
`agent_end` exists. Report entered and completed counts per feature. Separate
skipped features from attempted failures.

Report per-feature and total tokens, model turns, tool calls, failed tool
calls, compactions, wall time, and cost. Per-feature values come from the
trace spans between `agent_start` and the matching `agent_end`. Per-feature
wall time comes from the matching session event boundaries when present.
Mark a value missing when the evidence cannot supply it. Report the median,
total, maximum, and coverage for resources where applicable. Report actual
observed stop points and total wall time. Separate setup and validation cost
from counted-slot cost.

## Cost and evidence

Four Secure RTX 4090 workers cost `$0.89/hr` each. Each worker has a two-hour
stop. Maximum compute for four workers is about `$7.12`, below the `$12` cap.
Estimated spend for the 8-slot exploratory iteration is about `$2.50` to
`$3.50` including setup and validation. Stop and terminate all pods after
evidence retrieval. Do not create a new network volume. Use the existing
`satyrn-evals-models` global volume. Leave the pre-existing exited L4 pod
untouched.

Store raw evidence outside Git under
`localpowers-evidence/m02-plain-medium-baseline-2026-12-29`, with a manifest
and SHA-256 hash. Keep local host paths, GPU UUIDs, and host details out of
public metrics.
