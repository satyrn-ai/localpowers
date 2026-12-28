# LPE11 model and sampling profile preregistration

- Date: 2026-12-28
- Lesson: [LPE11 Model and sampling profile](../lessons/easy/lpe11-model-profile.md)
- Status: preregistered before the first counted trial.
- Purpose: exploratory single-factor screen at n=2 per arm. The result reports
  a measured delta and its limits. It does not declare a winner.

## Case and configuration variant

Both arms run fresh trials on the base case
`agentclinic-workshop-01-complaints-board` with case hash
`b3d9f11260efe1b354a1a327a6a46ba4d38b3eacc02b96e77bdb93c12cd76372`. The case
content does not change, so both arms use the same case hash. The experiment
does not reuse any earlier control record.

This experiment declares the full model profile and compares one factor: the
sampling profile. Both arms use the same model, weights, context window, output
limit, seed, thinking level, and policy. The control arm uses the Bonsai 2 9B
non-thinking model-card sampling values. The treatment arm uses greedy
sampling. No prompt, case, workspace, or policy setting differs.

The support change is in Satyrn Agent `0cd25b0` and Satyrn Evals `04f1b01`.
Satyrn Evals accepts `--apply-model-profile` for Satyrn Agent only. It passes
the profile output limit, seed, sampling values, and thinking level to Satyrn
Agent and adds `--record-model-profile`. Satyrn Agent records the effective
model settings in `configuration_effective`, and the harness maps them into
`configuration.runtime.model_profile`. The option is default-off. Pi rejects the
option. The model profile gains optional `top_k` and `thinking` fields; existing
schema version 1 profiles load with `top_k: 0` and `thinking: off`. The
experiment branches `feat/lpe11-model-profile-support` and
`feat/lpe11-model-profile-evidence` merged into the integration branches.

| Arm | Case id | Case hash | Model profile |
| --- | --- | --- | --- |
| LPE11 model-card | `agentclinic-workshop-01-complaints-board` | `b3d9f11260efe1b354a1a327a6a46ba4d38b3eacc02b96e77bdb93c12cd76372` | Plain Satyrn Agent with `--no-context-files --no-skills`, `--remediations none`, and `--apply-model-profile` using the model-card profile (`temperature 0.7`, `top_p 0.8`, `top_k 20`). |
| LPE11 greedy | `agentclinic-workshop-01-complaints-board` | `b3d9f11260efe1b354a1a327a6a46ba4d38b3eacc02b96e77bdb93c12cd76372` | Same policy with `--apply-model-profile` using the greedy profile (`temperature 0.0`, `top_p 1.0`, `top_k 0`). |

Both arms use `--remediations none`. No extension, guard, acceptance gate, or
workflow hook is loaded. Automatic skill and context discovery stay disabled
for both arms. Stock Satyrn Agent has no MCP, code mode, or tool search
capability in this stack. The experiment does not stack any other Easy lesson.

Both profiles declare:

| Setting | Value |
| --- | --- |
| Model id | `ternary-bonsai-2-9b` |
| Weights SHA-256 | `7a89ab48f5038c704480f60781f9b8d4035351f5f6beb7d11fad80001fde23f9` |
| Context window | `20480` tokens |
| Maximum output tokens | `4096` |
| Seed | `1` |
| Thinking level | `off` |
| Control temperature / top-p / top-k | `0.7` / `0.8` / `20` |
| Treatment temperature / top-p / top-k | `0.0` / `1.0` / `0` |
| Expected effective min-p / presence penalty | `0.0` / `1.5` in both arms |

The model-card profile SHA-256 is
`21db47823f3d193599e2100adcdc3346e5a60a34bc56eb65b77d402e1cea40a5`. The
greedy profile SHA-256 is
`fb5216744651b61c68ccb0a50a9a5d3c3306a569953e3fb86941e34aecf70015`. The host
profile SHA-256 is
`656b661bdcc38ecd35f992c421f525441600128b733ea1da933ebca4bde0345a`.

The model-card command digest is
`a00d277091dba8de2f817b7e2bc8731c8337c9fab910532b8889b52e805d9848`. The greedy
command digest is
`eb451445569539ba47438cc943be1e1067c1186c32e9b52290e000fcc63c236a`. Both arms
have input digest
`a435333852720e1d3de3f2b07ac491fdf14e23b9c0e6fa0204e375a8723543dc`. The arm
labels are `LPE11 model-card` and `LPE11 greedy`. A model-free command check
confirmed that both commands include `--apply-model-profile`,
`--record-model-profile`, `--tokens 4096`, `--seed 1`, `--nothink`, and only
their declared sampling values differ. The `qualify` proof for the base case
passed with the fresh host profile before this preregistration.

## Model, agent, and configuration

| Item | Value |
| --- | --- |
| Model | `satyrn-local/ternary-bonsai-2-9b` |
| Provider | `nono` `0.16.0` |
| Inference package | `prism-b12335-2a9effa+2a9effa08` |
| Agent | `satyrn-agent` `0.1.0` at `0cd25b0` |
| ds4-py | `45170e2523988d61b88c4677aa1aea5a7a21c702` |
| Satyrn Evals harness | `04f1b01` |
| Platform | Local Mac arm64 Metal host |

The model, weights check, context window, output limit, seed, thinking level,
and non-sampling settings are fixed in both arms. The declared sampling values
are the only configuration factor.

## Fixed sample and order

The counted sample has four fresh trials, two per arm. The order is fixed
before the first trial:

1. LPE11 model-card
2. LPE11 greedy
3. LPE11 greedy
4. LPE11 model-card

Each trial starts from a fresh workspace and sandbox. A mechanically invalid
trial stays in the sample. Do not replace an invalid trial. Do not stop early
on a result. No old trial record is in the sample.

## Measurements and decision rule

Record the outcome, mechanical status, failed checks, passed checks, turns,
tool calls, failed tool calls, input tokens, output tokens, total tokens,
compactions, wall time, truncation or parse failures, guard blocks, guard
replacements, timeout replacements, capability registrations, capability ids,
and out-of-layout files. Record the configuration identity for each trial.

Also record these LPE11 measures for each trial:

- the `agent-config.json` `apply_model_profile` value;
- the `configuration.runtime.model_profile` object from the public record and
  the matching `configuration_effective` session event;
- the effective `context_window`, `max_output_tokens`, `seed`, `temperature`,
  `top_p`, `top_k`, `min_p`, `presence_penalty`, and `thinking` values;
- whether the effective sampling values match the declared profile;
- any truncation or parse failure reported by the agent trace or error block.

Check that every trial records `apply_model_profile: true` and a
`model_profile` object that matches its declared profile. Check that every
control trial records `temperature 0.7`, `top_p 0.8`, and `top_k 20`, and every
treatment trial records `temperature 0.0`, `top_p 1.0`, and `top_k 0`. Report
any harness fault or configuration mismatch.

This is an exploratory screen at n=2 per arm. It does not make a rate claim and
does not declare a winner. Report the measured delta, the invalid trials, and
the limits.

## Raw evidence and retention

The fresh raw evidence root for the four trials is
`localpowers-evidence/lpe11-model-profile-n2-2026-12-28` from
`~/projects/satyrn`, outside Git. The root holds the host profile, the two
model profiles, the trial records, and the session artifacts. After the run,
write the evidence manifest for the fresh root to
`localpowers-evidence/lpe11-model-profile-n2-2026-12-28.manifest.jsonl` with
`satyrn-evals evidence-index`. Keep the raw root while the lesson record is
open. Raw transcripts and workspaces do not go into Git.

The local host supplies the model, so the cloud cost is zero. Record the
duration of each trial and the total elapsed time.
