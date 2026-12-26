# LP.3 baseline PrismML result

- Date: 2026-12-25
- Cycle: LP.3 Trusted baseline
- Status: completed baseline with one invalid trial
- Design: [LP.3 trusted baseline design](../specs/2026-12-25-lp3-trusted-baseline-design.md)
- Preregistration: [LP.3 baseline PrismML preregistration](2026-12-25-lp3-baseline-prism-preregistration.md)
- Prior attempt: [LP.3 baseline attempt 1 result](2026-12-25-lp3-baseline-results.md)

## Result

The PrismML server loaded the Bonsai 2 9B PQ2_0 weights and completed five of
six trials as mechanically valid. No trial passed every expected check.

| Case | Trials | Valid | Invalid | Passed | Failed valid | Pass rate |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `agentclinic-01-home-page` | 3 | 2 | 1 | 0 | 2 | 0.0 |
| `agentclinic-medium` | 3 | 3 | 0 | 0 | 3 | 0.0 |

The `agentclinic-01-home-page` result has only two valid trials. The third
trial has `status: sandbox_failed`, `mechanical_status: invalid`, and
`agent_exit_code: 125` with no error block. The preregistration forbids a
replacement trial, so the result reports this limit.

### Per-check outcome

For `agentclinic-01-home-page`, the two valid trials passed only
`test_app_module_exposes_the_fastapi_application` and
`test_home_renders_the_shared_layout` (2 of 14 checks each). Twelve checks
failed in both valid trials, including the HTML doctype, language, viewport,
favicon, Bootstrap assets, tagline, navigation, title, and reload guard checks.

For `agentclinic-medium`, all three valid trials passed only
`test_complaint_model_contract_is_preserved` (1 of 18 checks each). The other
17 checks failed in all three valid trials, including the home page checks,
the complaints board checks, add-complaint checks, and resolve/reopen checks.

The baseline fails the task as implemented by Pi without help. It selects no
intervention. A later comparison must preregister a comparison arm and use
the same case hashes, model, host, and decision rule.

## Retained evidence

- Harness: Satyrn Evals integration branch `integration/agentclinic-bonsai9b` at `54f5476`
- Model: `ternary-bonsai-2-9b`, weights digest `7a89ab48f5038c704480f60781f9b8d4035351f5f6beb7d11fad80001fde23f9`
- Model profile SHA-256: `dbd52e6e4bdad767caa4ed56f5ace629c3f12b6488c13b6ee352fc1ea93957c5`
- Host profile SHA-256: `53067c181a90c7860233005c98e54d8b0d52184149637439c7b58ced97326497`
- Inference server: PrismML `prism-b12335-2a9effa`, revision `prism-b12335-2a9effa+2a9effa08`
- Raw evidence root: `localpowers-evidence/lp3-baseline-2026-12-25-prism` from `~/projects/satyrn`
- Manifest: `localpowers-evidence/lp3-baseline-2026-12-25-prism.manifest.jsonl`, SHA-256 `679b15ea4189dcb28aab68c1cfb61d45b882abc3476f1e93303fa6ccf9eea71a`, 15,738 files
- Report: `localpowers-evidence/lp3-baseline-2026-12-25-prism/report.json`

Trial records:

- `runs/pydantic-evals-20261226T030525Z-a049cb/result.json`
- `runs/pydantic-evals-20261226T030623Z-1f2931/result.json`
- `runs/pydantic-evals-20261226T030724Z-0d8702/result.json`
- `runs/pydantic-evals-20261226T030832Z-4fba04/result.json`
- `runs/pydantic-evals-20261226T031228Z-4d4029/result.json`
- `runs/pydantic-evals-20261226T031622Z-fe119d/result.json`

## Metrics

Valid trials had these ranges:

- Duration: 57.9 seconds to 235.7 seconds. Mean was 59.0 seconds for
  `agentclinic-01-home-page` and 234.9 seconds for `agentclinic-medium`.
- Turns: 25 for the two valid `agentclinic-01-home-page` trials and 29 for
  each `agentclinic-medium` trial.
- Tool calls: 24 for `agentclinic-01-home-page` and 25 for
  `agentclinic-medium`.
- Failed tool calls: 6 in `agentclinic-01-home-page` and 1 in
  `agentclinic-medium`.
- Tokens in the public records: `agentclinic-01-home-page` recorded about
  175,000 total tokens with about 14,200 input and 2,900 output tokens;
  `agentclinic-medium` recorded about 176,200 total tokens with about 9,100
  input and 7,800 output tokens.
- Compactions: 0 in every valid trial.
- Cloud cost: zero.

Total recorded duration for all six trials was 883.6 seconds (14.7 minutes).
The valid trials totaled 822.7 seconds (13.7 minutes).

## Disposition

The baseline is recorded with one invalid trial and a 0.0 case pass rate on
both cases. The failed and completed evidence stays in the local evidence
store. Do not delete it under the raw evidence policy until a later result
supersedes it. The next Localpowers intervention must preregister its arm,
measurement, and decision rule before a deciding run.
