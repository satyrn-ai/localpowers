# Phase 2 v2 n=2 exploratory preregistration

- Date: 2026-12-27
- Status: preregistered before the first trial
- Purpose: verify the experiment machinery and produce an illustrative
  Learning Center comparison; no winner declaration
- Case: `agentclinic-workshop-01-complaints-board`
- Case hash: `b3d9f11260efe1b354a1a327a6a46ba4d38b3eacc02b96e77bdb93c12cd76372`
  (repaired grader and task contract)
- Satyrn Agent commit: `235efea`
- Satyrn Evals commit: `b538f21`
- Model: `satyrn-local/ternary-bonsai-2-9b`
- Model profile SHA-256:
  `dbd52e6e4bdad767caa4ed56f5ace629c3f12b6488c13b6ee352fc1ea93957c5`
- Weights SHA-256:
  `7a89ab48f5038c704480f60781f9b8d4035351f5f6beb7d11fad80001fde23f9`
- Native library SHA-256:
  `f53809093d12dac9b114c5f64d2a15f0d38ec620f51f177f06d44e12ae4a2b27`

## Arms

Both arms use the same case, model, hardware, sandbox, tool policy, and
explicit discovery policy. Satyrn Evals passes `--no-context-files` and
`--no-skills` for every Satyrn Agent trial.

- **A0 v2**: plain Satyrn Agent, default `--remediations none`.
  Host profile SHA-256:
  `656b661bdcc38ecd35f992c421f525441600128b733ea1da933ebca4bde0345a`.
- **A1 v2**: minimum remediation arm through the recorded wrapper:
  `--remediations minimum`, timeout cap fix, and guardrail block/replace
  events. Wrapper SHA-256:
  `2c2332c2ce625e7801a20b9df495201dbf1508ae61f5a4bca77b6cb3d18f25bb`.
  Host profile SHA-256:
  `536aca792c17513ec5e8358a935c69feb2e8d59a6391af1dccfc40394ef6522f`.

The host profile pair differs only in the `toolchain_paths.satyrn-agent`
executable entry. Both profiles point at the same integration executable and
native library.

## Fixed sample and order

Four fresh trials in one fixed counterbalanced order:

1. A0 v2
2. A1 v2
3. A1 v2
4. A0 v2

Two trials per arm. Invalid trials stay in the sample. Do not replace an
invalid trial and do not stop early on a result.

Raw evidence root: `localpowers-evidence/phase2-v2-n2-2026-12-27`.

## Measurements and decision

Record status, mechanical status, failed checks, checks passed over valid
trials and over all trials, wall time, turns, tokens, compactions, tool
errors, `guard_blocks`, and `guard_replacements`.

This is an exploratory n=2 block. It verifies the counterbalanced runner,
the repaired case, the explicit input policy, and intervention telemetry. It
does not select a winner and does not make a comparative claim. Export each
arm to the scorecard separately with its arm label.
