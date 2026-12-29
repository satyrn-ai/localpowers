# M-01 Medium smoke plan

- Date: 2026-12-29
- Status: complete. Results are in
  [M-01 Medium smoke results](2026-12-29-m01-medium-smoke-results.md) and
  [M-01 Medium smoke fresh-worker results](2026-12-29-m01-medium-smoke-fresh-results.md).
  The design and stop rules were frozen before worker provisioning. This is a
  non-counted qualification smoke. It is not M-02 and makes no comparative
  claim. The fresh-worker retry closed the Pax four-prompt qualification gap.
- Related records: [M-01 Medium qualification preparation](2026-12-29-m01-medium-qualification-prep.md),
  [roadmap revision](2026-12-28-roadmap-easy-medium-hard-revision.md), and
  [SATYRN local integration continuation](2026-12-29-satyrn-local-integration-fixes-continuation.md).

## Question

Does the reconciled local integration stack qualify `agentclinic-medium-r2`
on a fresh Secure RTX 4090 CUDA worker and complete one non-counted stock and
one non-counted Pax four-prompt smoke trial?

## Frozen stack and inputs

- Satyrn Evals integration: `cf452f0` (code merge `411220b`; `origin/main`
  `d41d763` merged). The first fresh-stack validation exposed a Linux `/proc/self`
  regression from the Nono supervisor merge. `cf452f0` restores launcher-process
  capability application on Linux while keeping the upstream Darwin supervisor.
  The first validation smoke remains in raw evidence as an invalid attempt; no
  M-01 model trial ran before the fix.
- Satyrn Agent integration: `f6edbd6` (upstream `526070f` merged at `040b65a`;
  canonical qwen35 patch series `0001`-`0122` re-exported).
- ds4-py integration: `03849bb` (upstream `8b382dc` merged at `05137c3`).
- Model: `Ternary-Bonsai-2-9B-PTQ1_0.gguf`, SHA-256
  `3561df7ac7d26a71ffa991ac2db740b10841c3a350aa2676ccd3ff5d428b4e8b`,
  context window 20,480. Do not pass `--apply-model-profile`. Record runtime
  sampling values and seed policy; keep missing values missing.
- Case: `agentclinic-medium-r2`, hash
  `78db1fa4efcde1e72665c0a8ca11d036d0426b24176c5abfc6de49fb6f842a0a`.
  The case has four ordered prompts in one session and 18 hidden checks.
- Keep context discovery and skill discovery off in both frontends. Do not load
  a Localpowers plugin, extension, acceptance gate, loop recovery, completion
  follow-up, or remediation.
- Stock arm: `--agent satyrn-agent --tool-allowlist
  read_file,write_file,edit_file,run_command`.
- Pax arm: `--agent satyrn-agent-pax --tool-allowlist
  read_file,write_file,edit_file,shell`.
- Worker 1 runs stock. Worker 2 runs Pax. Each worker uses one identical
  canonical native library and ABI manifest after setup. Verify host profile,
  model profile, weights, native library, and installed source digests match
  before any model trial.

## Fresh stack validation before the M-01 smoke

Run these validation steps on each worker before the M-01 Medium smoke:

1. `satyrn-evals qualify --case agentclinic-medium-r2` must pass.
2. Run one short LPE7 short-prompt smoke on the assigned frontend outside the
   counted directories. Confirm CUDA full offload, Nono preflight and cleanup,
   exit code 0, mechanical validity, and no cgroup cleanup error.
3. Inspect the smoke trace for unexpected `mktemp`, outside-workspace tool
   errors, or session continuity faults.
4. Stop the block on a configuration mismatch, a host identity mismatch, a
   failed fresh-stack smoke, or if the approved spend cap would be exceeded.

Then run one `agentclinic-medium-r2` smoke trial on each worker outside any
counted M-02 directory. Record the result, grading, prompt boundaries and event
order, request counts, workspace continuity, wall time, tokens, tool calls,
and cleanup. Per-prompt workspace snapshots are not available unless the
adapter records them; record earlier correctness as unknown and limit claims to
final grades and observed stops.

## Approval, cost, and stop rules

- Owner approval: two Secure NVIDIA GeForce RTX 4090 24 GB workers in
  EUR-IS-2, `$6` maximum spend cap, agent as shutdown owner, approved on
  2026-12-29 UTC.
- Image: `runpod/pytorch:3.1.1-cu1320-torch2150-ubuntu2404`; one GPU type and
  region; cgroup v2 hosts only.
- Rate: `$0.89/hr` per worker. Use a two-hour stop per worker so the hard stop
  caps two-worker compute near `$3.56`, below the `$6` cap. Stop and terminate
  both pods after retrieval. Record actual elapsed time and estimated spend.
- Store raw evidence outside Git with a manifest SHA-256 and file count. Keep
  local paths, GPU UUIDs, and host details out of public metrics.
- Smoke results stay separate from any M-02 sample. No M-02 sample is
  authorized by this approval.
