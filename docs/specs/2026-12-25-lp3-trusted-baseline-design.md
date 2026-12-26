# LP.3 trusted baseline design

- Status: approved design
- Date: 2026-12-25
- Cycle: LP.3 Trusted baseline
- Related: `ROADMAP.md`, `PATHS.md`,
  [baseline preregistration](../research/2026-12-25-lp3-baseline-preregistration.md),
  and [development process](../sdd.md).

## Purpose

This cycle records a baseline of the selected small model with no added help.
The baseline is the comparison point for later Localpowers interventions. The
run uses the approved cases, grader revisions, sandbox, and public record of
the Satyrn Evals integration branch.

## Current state

The Satyrn Evals integration worktree includes the trusted verifier isolation,
same-UID `/proc` limits, prompt sequences, model profiles, repeated runs, the
decision report, and the raw evidence index. The Localpowers model settings
select Ternary Bonsai 2 9B. No Localpowers baseline trial exists yet.

## Goals

1. Freeze the model, case, grader, agent, prompt, and host choices in one
   preregistration record before the run starts.
2. Run the baseline arm with no added help on the selected public cases.
3. Retain the public records and raw evidence outside Git with a hash manifest.
4. Record case pass counts, per-check results, mechanical status, cost, and
   timing in a result record that a reader can reproduce.

## Non-goals

1. This design does not compare an intervention arm with the baseline.
2. It does not use the local-only workshop cases because their permission is
   pending.
3. It does not use a CUDA or Linux host. The selected host is the local Mac
   Metal host.
4. It does not change the harness, the grader, the case files, or the public
   record schema.
5. It does not make a model-quality claim from one machine.

## Design

### Selected cases

The baseline uses two published MIT AgentClinic cases from the Satyrn Evals
manifest:

| Case | Input | Checks | Approved hash |
| --- | --- | ---: | --- |
| `agentclinic-01-home-page` | One instruction | 14 | `78c51fd8ce843eba221ea77f549f8c78d6b0bf417b450751ecf1edb750fcfef3` |
| `agentclinic-medium` | Four ordered prompts | 18 | `0adc516f5c811c86543116e584a5540dad763b84051b04d835c049aa464cbf77` |

The source is the MIT AgentClinic suite imported from `mellum-worker`. The
local-only workshop cases and the hard case are excluded from this baseline.

### Baseline arm and model

The baseline arm is `A0`: Pi `1.10.0` runs the case with no added help. The
sandbox disables skills, extensions, prompt templates, context files, themes,
approvals, and MCP. Pi uses only `read`, `bash`, `edit`, and `write` with
thinking off. The case supplies the only prompt text.

The model profile uses:

- Model id: `ternary-bonsai-2-9b`
- Weights: `../../models/Ternary-Bonsai-2-9B-PQ2_0.gguf` from
  `~/projects/satyrn`, SHA-256
  `7a89ab48f5038c704480f60781f9b8d4035351f5f6beb7d11fad80001fde23f9`
- Context window: `20480`
- Maximum output tokens: `4096`
- Seed: `1`
- Temperature: `0`
- Top-p: `1`

The host is the local Mac arm64 Metal host, the Nono provider (`0.16.0`), and
the Satyrn Evals integration branch at commit
`527f313f6c8718de03f333fbb5f76d52a3d75b0c`. The operator generates the host
profile and model profile before the run. The two profiles stay local and do
not go into Git. The result record includes their SHA-256 digests.

### Runs and decision rule

Run three independent trials of each case, for six trials total. Each trial
gets a fresh workspace and sandbox. A mechanical fault stays in the report as
an invalid trial. Do not rerun to replace an invalid trial.

The baseline is descriptive and makes no comparative claim. A trial passes only
when `mechanical_status` is `valid` and every expected check passes. The result
record reports:

- Mechanical validity and pass counts for each case
- Per-check pass counts and rates
- Median and range for duration
- Turns, tool calls, failed tool calls, tokens, compactions, and budget when
  measured
- Every fault stage and message
- Local cost (zero cloud cost) and run time

No intervention is selected from the baseline alone. A later comparative claim
needs a new preregistration that names the comparison arms, the same case
hashes, the model and host, the run count, and the decision rule. The candidate
escalation arms are `A1` prompt and skill changes, `A2` deterministic Pi
extensions, `A3` Pax and Pydantic AI Harness workflows, and `A4` low-level
engine policies.

### Evidence and reproducibility

The raw run root is local evidence at
`localpowers-evidence/lp3-baseline-2026-12-25` from `~/projects/satyrn`. It
stays outside Git. Write a JSON Lines manifest with
`satyrn-evals evidence-index`, record its SHA-256 in the result record, and
follow the [raw evidence policy](../evidence.md).

A clean checkout reproduces the run with the Satyrn Evals integration commit,
the two case hashes, the model digest, the generated host and model profiles,
and the recorded commands. A change to a case file, grader, model, host
profile, or model profile invalidates the preregistration before a new run
starts.

## User documentation

This cycle changes no Localpowers user-facing product behavior. It adds no
user documentation page. The design and preregistration are project records.
