# LP.3 baseline PrismML preregistration

- Date: 2026-12-25
- Cycle: LP.3 Trusted baseline
- Status: proposed, not started
- Approval: User selected the PrismML host path after the first attempt failed
- Design: [LP.3 trusted baseline design](../specs/2026-12-25-lp3-trusted-baseline-design.md)
- Prior attempt result: [LP.3 baseline attempt 1 result](2026-12-25-lp3-baseline-results.md)

## Change from the first preregistration

The first preregistration used the upstream llama.cpp `b9190` server. That
server cannot load the selected Bonsai 2 9B PQ2_0 weights, and all six trials
failed at model load. This preregistration changes only the inference server
to the pinned PrismML llama.cpp fork and records the new host and model
profiles. The model, cases, agent arm, prompt inputs, run count, order,
measurements, decision rule, and evidence policy stay unchanged.

## Dataset or suite

| Case | Input | Checks | Content hash |
| --- | --- | ---: | --- |
| `agentclinic-01-home-page` | `instruction.md` | 14 | `78c51fd8ce843eba221ea77f549f8c78d6b0bf417b450751ecf1edb750fcfef3` |
| `agentclinic-medium` | `prompts/01.md` through `prompts/04.md` | 18 | `0adc516f5c811c86543116e584a5540dad763b84051b04d835c049aa464cbf77` |

The cases are the MIT AgentClinic cases from the Satyrn Evals manifest. The
local-only workshop cases and the hard case remain excluded.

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
| Harness | Satyrn Evals integration branch `integration/agentclinic-bonsai9b` at `54f5476` |
| Inference server | PrismML llama.cpp `prism-b12335-2a9effa`, revision `prism-b12335-2a9effa+2a9effa08` |
| Inference executable | `../pauleveritt/agentclinic/.cache/engines/prism/llama-prism-b12335-2a9effa/llama-server` from `~/projects/satyrn` |
| Platform | Local Mac arm64 Metal host |

The baseline arm `A0` gives no added help. The sandbox disables skills,
extensions, prompt templates, context files, themes, approvals, and MCP. Pi
uses the fixed tools `read`, `bash`, `edit`, and `write` with thinking off.

The model profile SHA-256 is
`dbd52e6e4bdad767caa4ed56f5ace629c3f12b6488c13b6ee352fc1ea93957c5`.
The PrismML host profile SHA-256 is
`53067c181a90c7860233005c98e54d8b0d52184149637439c7b58ced97326497`.
The profile files stay local and do not go into Git. Both cases passed
`qualify` with this host profile before the run.

## Run count and order

Run three independent trials of `agentclinic-01-home-page`, then three
independent trials of `agentclinic-medium`. Each trial starts with a fresh
workspace and sandbox. A mechanically invalid trial stays in the report and is
not replaced. Do not start a comparison run from an invalid baseline.

## Metrics and decision rule

The run records mechanical status, `status`, case pass counts and rates,
per-check counts and rates, median and range of duration, turns, tool calls,
failed tool calls, tokens, compactions, budget when measured, every fault stage
and message, elapsed time, and local cost (zero).

The baseline decision rule is descriptive. A trial passes only when
`mechanical_status` is `valid` and every expected check passes. The result
makes no comparative claim and selects no intervention from the baseline
alone. A later comparison must preregister the arms, case hashes, model, host,
run count, and decision rule before the deciding run.

## Raw evidence and retention

The raw run root is `localpowers-evidence/lp3-baseline-2026-12-25-prism` from
`~/projects/satyrn`, outside Git. The result record links the raw root and
records the manifest SHA-256 from `satyrn-evals evidence-index`. Apply
[ADR 0003](../adr/0003-raw-evidence-outside-git.md) to retention.
