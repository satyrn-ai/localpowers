# LP.3 baseline attempt 1 result

- Date: 2026-12-25
- Cycle: LP.3 Trusted baseline
- Status: completed, mechanically invalid
- Preregistration: [LP.3 baseline preregistration](2026-12-25-lp3-baseline-preregistration.md)
- Design: [LP.3 trusted baseline design](../specs/2026-12-25-lp3-trusted-baseline-design.md)

## Result

All six preregistered trials were mechanically invalid. Each trial stopped at
the `hardware` stage before any agent turn or grader check. The pinned upstream
llama.cpp `b9190` server cannot load the selected Bonsai 2 9B PQ2_0 weights.
The error message was:

```text
inference readiness failed: <urlopen error [Errno 61] Connection refused>;
runtime log: ... failed to load model '/Users/pauleveritt/models/Ternary-Bonsai-2-9B-PQ2_0.gguf' |
... exiting due to model loading error
```

No case check ran. The report decision is `inconclusive` for both cases. No
comparative claim follows from this result.

## Retained evidence

- Harness: Satyrn Evals integration branch `integration/agentclinic-bonsai9b` at `527f313f6c8718de03f333fbb5f76d52a3d75b0c`
- Model: `ternary-bonsai-2-9b`, weights digest `7a89ab48f5038c704480f60781f9b8d4035351f5f6beb7d11fad80001fde23f9`
- Model profile SHA-256: `dbd52e6e4bdad767caa4ed56f5ace629c3f12b6488c13b6ee352fc1ea93957c5`
- Host profile SHA-256: `c20af7e6ccb0542a19b9302e9f4368938c5ba4ccb16463b327a9734d8dc38575`
- Raw evidence root: `localpowers-evidence/lp3-baseline-2026-12-25` from `~/projects/satyrn`
- Manifest: `localpowers-evidence/lp3-baseline-2026-12-25.manifest.jsonl`, SHA-256 `b4df5004a7156872e6dc97d8df02dbf80a61166318dd398f3e13f89dd5f67823`, 192 files
- Report: `localpowers-evidence/lp3-baseline-2026-12-25/report.json`

Cases:

| Case | Trials | Valid | Passed | Failed | Result |
| --- | ---: | ---: | ---: | ---: | --- |
| `agentclinic-01-home-page` | 3 | 0 | 0 | 0 | `sandbox_failed`, `invalid` |
| `agentclinic-medium` | 3 | 0 | 0 | 0 | `sandbox_failed`, `invalid` |

Trial records:

- `runs/pydantic-evals-20261226T022835Z-17596e/result.json`
- `runs/pydantic-evals-20261226T023337Z-352df0/result.json`
- `runs/pydantic-evals-20261226T023838Z-d36c8e/result.json`
- `runs/pydantic-evals-20261226T024344Z-a4ea74/result.json`
- `runs/pydantic-evals-20261226T024846Z-d757a2/result.json`
- `runs/pydantic-evals-20261226T025347Z-c541d0/result.json`

## Cost and timing

Cloud cost was zero. Each trial recorded 301.6 seconds, and the total recorded
duration was 1,809.6 seconds (30.2 minutes). The duration is the inference
readiness wait; it does not measure model or agent work.

## Disposition

This attempt does not qualify as the baseline comparison point. A new
preregistration may select the PrismML llama.cpp server that loads PQ2_0
weights. The failed attempt and its raw evidence stay retained. Do not delete
them under the raw evidence policy until this result record is superseded.

## Harness follow-up

This attempt also exposed two harness gaps. `qualify` does not load model
weights, so it could not catch the unsupported Bonsai format. The readiness
loop also waited about 300 seconds after the server process had exited.

Satyrn Evals issue [#77](https://github.com/satyrn-ai/satyrn-evals/issues/77)
adds `check-inference` and immediate early-exit detection. The fix is on the
Satyrn Evals local integration branch at `7141bb5`. It is recorded in
[the local integration fixes record](2026-12-26-satyrn-local-integration-fixes.md).
The preregistered result above does not change.
