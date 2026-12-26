# LP.3 baseline preregistration

- Date: 2026-12-25
- Cycle: LP.3 Trusted baseline
- Status: proposed, not started
- Approval: Awaiting human approval before the baseline run
- Design: [LP.3 trusted baseline design](../specs/2026-12-25-lp3-trusted-baseline-design.md)

## Dataset or suite

The baseline uses two published MIT AgentClinic cases from the Satyrn Evals
integration branch:

| Case | Input | Checks | Content hash |
| --- | --- | ---: | --- |
| `agentclinic-01-home-page` | `instruction.md` | 14 | `78c51fd8ce843eba221ea77f549f8c78d6b0bf417b450751ecf1edb750fcfef3` |
| `agentclinic-medium` | `prompts/01.md` through `prompts/04.md` | 18 | `0adc516f5c811c86543116e584a5540dad763b84051b04d835c049aa464cbf77` |

The source is the MIT AgentClinic suite from `mellum-worker` commit
`f6e5f48a706b8e98e74d82e526c1934f022e169a` and
`7d4576ec814335d333ce7acd38f1b10caf7726cb`. Each case holds its
`SUITE-LICENSE` file and approved provenance record. The local-only workshop
cases and the hard case are not in this baseline.

## Model, provider, and harness

| Item | Value |
| --- | --- |
| Model id | `ternary-bonsai-2-9b` |
| Weights path | `../../models/Ternary-Bonsai-2-9B-PQ2_0.gguf` from `~/projects/satyrn` |
| Weights SHA-256 | `7a89ab48f5038c704480f60781f9b8d4035351f5f6beb7d11fad80001fde23f9` |
| Context window | `20480` |
| Maximum output tokens | `4096` |
| Seed | `1` |
| Temperature | `0` |
| Top-p | `1` |
| Provider | `nono` `0.16.0` |
| Agent | Pi `1.10.0`, baseline arm `A0` |
| Harness | Satyrn Evals integration branch `integration/agentclinic-bonsai9b` at `527f313f6c8718de03f333fbb5f76d52a3d75b0c` |
| Platform | Local Mac arm64 Metal host, Nono provider |

The baseline arm `A0` gives no added help. The sandbox disables skills,
extensions, prompt templates, context files, themes, approvals, and MCP. Pi
uses the fixed tools `read`, `bash`, `edit`, and `write` with thinking off.
The case supplies the only prompt text.

The operator generates the host profile and model profile before the run. The
two profile files stay local and do not go into Git. Their SHA-256 digests are
recorded in the result record. A change to either profile before the run
requires a new preregistration.

## Run count and order

Run three independent trials of each case, for six trials total. Run the three
`agentclinic-01-home-page` trials first, then the three
`agentclinic-medium` trials. Each trial starts with a fresh workspace and
sandbox.

Do not replace a mechanically invalid trial. Keep it in the report and record
its fault stage and message. If fewer than three valid trials exist for a case,
the result record reports that limit. Do not start a comparison run from an
invalid baseline without a new preregistration.

## Metrics and decision rule

The run records:

- Mechanical status and `status` for each trial
- Case pass count and case pass rate (a case passes only when
  `mechanical_status` is `valid` and all expected checks pass)
- Per-check pass counts and pass rates
- Median and range of duration
- Turns, tool calls, failed tool calls, tokens, compactions, and budget when
  measured
- Every fault stage and message
- Local elapsed time and cloud cost (zero)

The baseline decision rule is descriptive. It reports the observed pass rate
and failures for the preregistered cases and makes no comparative claim. No
intervention is selected from the baseline alone. A later comparison must
preregister the comparison arms, the case hashes, the model, the host, the run
count, and the decision rule before the deciding run starts.

## Raw evidence and retention

The raw run root is `localpowers-evidence/lp3-baseline-2026-12-25` from
`~/projects/satyrn`, outside Git. The result record links the run root and
records the manifest SHA-256 written by `satyrn-evals evidence-index`. Keep the
raw root until the baseline result record is published or superseded, then
apply [ADR 0003](../adr/0003-raw-evidence-outside-git.md).

## Cost and latency

The run uses the local Mac host, so the cloud cost is zero. The expected local
duration is unknown until the first trial completes. Record the actual
duration for every trial and the total elapsed time in the result record.
