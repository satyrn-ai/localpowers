# AgentClinic overnight exploratory screen

Date: 2026-12-26

Status: running

This is an exploratory screen of the six AgentClinic cases with Ternary
Bonsai 2 9B, Pi 1.10.0, and the PrismML server on the local Satyrn Evals
integration branch. It makes no comparative claim and does not decide a
product change. It fills overnight wall-clock time with independent trials of
the cases that the LP.3 baseline did not cover, plus additional baseline
coverage.

## Inputs

- Harness: Satyrn Evals worktree
  `satyrn-evals/.worktrees/integration-agentclinic`, branch
  `integration/agentclinic-bonsai9b` at `f6d7121a2756dc5157f138bf0d3331d95d155aa0`
- Agent: Pi `1.10.0` (`--agent pi`)
- Model: `ternary-bonsai-2-9b`, weights digest
  `7a89ab48f5038c704480f60781f9b8d4035351f5f6beb7d11fad80001fde23f9`
- Host profile SHA-256:
  `53067c181a90c7860233005c98e54d8b0d52184149637439c7b58ced97326497`
- Model profile SHA-256:
  `dbd52e6e4bdad767caa4ed56f5ace629c3f12b6488c13b6ee352fc1ea93957c5`
- Inference server: PrismML `prism-b12335-2a9effa`, revision
  `prism-b12335-2a9effa+2a9effa08`
- Raw evidence root: `localpowers-evidence/agentclinic-overnight-2026-12-26`
  from `~/projects/satyrn`

Cases:

| Case | Manifest SHA-256 |
| --- | --- |
| `agentclinic-01-home-page` | `78c51fd8ce843eba221ea77f549f8c78d6b0bf417b450751ecf1edb750fcfef3` |
| `agentclinic-workshop-01-complaints-board` | `1ff76d938010242a52318f477384c1f66b332001b37fe1dcddcdd49290f438ed` |
| `agentclinic-workshop-02-add-complaint` | `66970d8ecc9dde1e87b37d38275778c5db43506e18d6c2e855fe34da2ef0ef5e` |
| `agentclinic-workshop-03-resolve-complaint` | `c2b3608c6466936a43252925f95768166696c1e9347df251e61aa09044c6c84b` |
| `agentclinic-medium` | `0adc516f5c811c86543116e584a5540dad763b84051b04d835c049aa464cbf77` |
| `agentclinic-hard` | `a15b2482e7d617ef12e28193171f66000b34dce5f8af5d26cea2f7ba10fe30ca` |

## Run rule

The local runner at
`localpowers-evidence/agentclinic-overnight-2026-12-26/run-screen.sh` checks
inference first, then runs one trial per case in this order:

1. `agentclinic-hard`
2. `agentclinic-workshop-03-resolve-complaint`
3. `agentclinic-workshop-02-add-complaint`
4. `agentclinic-workshop-01-complaints-board`
5. `agentclinic-medium`
6. `agentclinic-01-home-page`

It repeats the order until 8 hours (28,800 seconds) have elapsed. It stops
after two consecutive mechanical faults. Each trial writes a public record
below the raw evidence root. The screen keeps invalid trials and does not
replace them. A single `agentclinic-01-home-page` smoke trial
(`pydantic-evals-20261227T030306Z-52b166`) passed the run path and is retained
as the first trial.

## Result

Started at 2026-12-26 22:04 EST with a 28,800-second budget. Expected stop is about 2026-12-27 06:04 EST. A local supervisor restarts the runner with the remaining time if it stops early. T3 check-ins are scheduled at 00:00, 02:00, 04:00, and 06:10 EST. Pending the overnight run. Record the number of valid and invalid trials,
per-case pass counts, check rates, durations, and manifest SHA-256 after the
runner stops. Keep raw evidence outside Git.
