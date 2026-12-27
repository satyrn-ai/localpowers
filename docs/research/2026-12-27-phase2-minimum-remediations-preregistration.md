# Phase 2 minimum remediations comparison preregistration

- Date: 2026-12-27
- Status: completed; see [results](2026-12-27-phase2-minimum-remediations-results.md)
- Case: `agentclinic-workshop-01-complaints-board`
- Case hash: `1ff76d938010242a52318f477384c1f66b332001b37fe1dcddcdd49290f438ed`

## Question

Does the minimum deterministic remediation arm (`A1`) change the Phase 2 pass
rate, check quality, or budget use compared with the plain Satyrn Agent arm
(`A0`)?

This is a descriptive fixed-sample comparison. It does not claim statistical
significance.

## Arms

Both arms use the same case, model profile, weights, hardware, and sandbox
provider. The fixed sample is six trials per arm. Invalid trials stay in the
sample. Do not replace invalid trials and do not stop early on a result.

### A0: plain Satyrn Agent

- Records: the six existing Phase 2 records in
  `localpowers-evidence/satyrn-agent-workshop-n6-2026-12-27`.
- Agent: Satyrn Agent `0.1.0`, integration branch commit `584a722`, no
  remediation option.
- Host profile SHA-256:
  `656b661bdcc38ecd35f992c421f525441600128b733ea1da933ebca4bde0345a`
- Model profile SHA-256:
  `dbd52e6e4bdad767caa4ed56f5ace629c3f12b6488c13b6ee352fc1ea93957c5`
- Model: `satyrn-local/ternary-bonsai-2-9b`
- Fixed sample: all six completed Phase 2 records already collected.

### A1: minimum deterministic remediation arm

- Raw root: `localpowers-evidence/satyrn-agent-workshop-phase2-a1-2026-12-27`
- Agent: Satyrn Agent `0.1.0`, integration branch commit `68adc68`, invoked
  with `--remediations minimum` through the recorded wrapper.
- Wrapper SHA-256:
  `2c2332c2ce625e7801a20b9df495201dbf1508ae61f5a4bca77b6cb3d18f25bb`
- Host profile SHA-256:
  `536aca792c17513ec5e8358a935c69feb2e8d59a6391af1dccfc40394ef6522f`
- Model profile SHA-256:
  `dbd52e6e4bdad767caa4ed56f5ace629c3f12b6488c13b6ee352fc1ea93957c5`
- Model: `satyrn-local/ternary-bonsai-2-9b`
- Remediation contents: minimum prompt instructions, server-start and
  loopback-probe guardrail, and a 60-second shell timeout bound.
- Fixed sample: six fresh trials, run sequentially with the recorded host
  profile and model profile.

The A1 host profile differs from the A0 host profile only in the
`toolchain_paths.satyrn-agent` executable entry, which points at the wrapper
that adds `--remediations minimum`.

## Records and analysis

- Run `satyrn-evals run --case agentclinic-workshop-01-complaints-board
  --provider nono --agent satyrn-agent` with the profiles above, six times,
  one trial per command, using the A1 raw root.
- Keep every result record, including invalid trials.
- Record failure status and failed checks, valid check pass rate, passed trial
  count, valid and invalid counts, wall seconds, turns, tokens, compactions,
  and tool errors for both arms.
- Report an improvement only if A1 passes more trials than A0 and does not
  have more invalid trials. Otherwise report no clear improvement or a
  regression, with the observed failure and budget detail.
- Export both arms to the Localpowers scorecard after the run. Keep raw
  evidence outside Git.
