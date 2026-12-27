# Satyrn Agent workshop n=6 preregistration

Date: 2026-12-27

Status: stopped after 13 of 36 trial records; partial run

This is a single-arm, descriptive registered run. It measures Satyrn Agent
`0.1.0` with Ternary Bonsai 2 9B on the six AgentClinic cases on macOS Metal.
It makes no comparative claim and selects no intervention. The smoke trials in
the separate `satyrn-agent-workshop-overnight-2026-12-27` root are not part of
this sample.

## Fixed inputs

| Item | Value |
| --- | --- |
| Cases | `agentclinic-01-home-page`, `agentclinic-workshop-01-complaints-board`, `agentclinic-workshop-02-add-complaint`, `agentclinic-workshop-03-resolve-complaint`, `agentclinic-medium`, `agentclinic-hard` |
| Trials | n=6 for each case; 36 trials total |
| Harness | Satyrn Evals `satyrn-evals/.worktrees/integration-agentclinic`, branch `integration/agentclinic-bonsai9b` at `f6d7121a2756dc5157f138bf0d3331d95d155aa0` |
| Agent | Satyrn Agent `0.1.0` at `satyrn-agent/.worktrees/integration-agentclinic`, branch `integration/agentclinic-bonsai9b` at `584a7226bc6e0536adf04bcfbd3ce4146b890772` |
| Agent library | `ternary-lib-21c1b17/libds4.dylib`, SHA-256 `f53809093d12dac9b114c5f64d2a15f0d38ec620f51f177f06d44e12ae4a2b27` |
| Model | `ternary-bonsai-2-9b`, weights digest `7a89ab48f5038c704480f60781f9b8d4035351f5f6beb7d11fad80001fde23f9` |
| Model profile SHA-256 | `dbd52e6e4bdad767caa4ed56f5ace629c3f12b6488c13b6ee352fc1ea93957c5` |
| Host profile SHA-256 | `656b661bdcc38ecd35f992c421f525441600128b733ea1da933ebca4bde0345a` |
| Environment | macOS Apple Silicon, Metal, Nono `0.16.0` |
| Raw evidence root | `localpowers-evidence/satyrn-agent-workshop-n6-2026-12-27` from `~/projects/satyrn` |

The same host and model profiles are copied into the raw evidence root. Every
trial uses `--provider nono --agent satyrn-agent --runs 1` with the selected
case. The case order is fixed: easiest case first, then Phase 2, Phase 3,
Phase 4, medium, and hard. Each case gets six trials before the next case
starts. Invalid trials are kept and count toward the six trials for that case.
They are not replaced. No early stop is allowed for a preferred outcome.

## Case hashes

| Case | Manifest SHA-256 |
| --- | --- |
| `agentclinic-01-home-page` | `78c51fd8ce843eba221ea77f549f8c78d6b0bf417b450751ecf1edb750fcfef3` |
| `agentclinic-workshop-01-complaints-board` | `1ff76d938010242a52318f477384c1f66b332001b37fe1dcddcdd49290f438ed` |
| `agentclinic-workshop-02-add-complaint` | `66970d8ecc9dde1e87b37d38275778c5db43506e18d6c2e855fe34da2ef0ef5e` |
| `agentclinic-workshop-03-resolve-complaint` | `c2b3608c6466936a43252925f95768166696c1e9347df251e61aa09044c6c84b` |
| `agentclinic-medium` | `0adc516f5c811c86543116e584a5540dad763b84051b04d835c049aa464cbf77` |
| `agentclinic-hard` | `a15b2482e7d617ef12e28193171f66000b34dce5f8af5d26cea2f7ba10fe30ca` |

## Measurements and decision rule

Record for each case and for the full sample:

- trial count, valid count, invalid count, and passed-trial count;
- per-check pass rate on valid trials;
- mean and range of valid durations;
- turns, tool calls, failed tool calls, tokens, and compactions where present;
- hardware offload evidence, trace state, and cleanup state.

The decision rule is descriptive only: report the observed values and their
limits. Do not select an intervention and do not claim a comparison with the
LP.3 Pi baseline or another model. Any later comparison must have its own
preregistration with arms, run count, measurement, and decision rule.

## Result

The run stopped at the user request after 13 trial records. It is not a
completed 36-trial registered sample.

- `agentclinic-01-home-page`: 6/6 records completed (5 valid failed, 1 invalid
  `agent_failed`).
- `agentclinic-workshop-01-complaints-board`: 6/6 records completed (2 passed,
  2 valid failed, 2 invalid `agent_failed`).
- `agentclinic-workshop-02-add-complaint`: 1/6 records completed (1 invalid
  `agent_failed`).
- The remaining cases did not start.

The Phase 2 six records were later exported to the Localpowers scorecard
entries. The home-page case hash changed after a grader fix, so its old
records stay historical and are not exported as current-compatible results.

## Retention

Keep raw evidence in the local evidence store while this record is active.
After the run, generate the report and the JSON Lines evidence manifest outside
the raw root, record their SHA-256 values in the result record, and do not put
raw telemetry or full prompts in Git.
