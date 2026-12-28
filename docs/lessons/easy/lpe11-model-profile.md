# Model and sampling profile

Pin context window, max tokens, thinking level, sampling, and model identity checks for a trial.

- **Lesson:** LPE11
- **Status:** measured exploratory screen. No winner.
- **Mechanism:** configuration
- **Easy rule:** no extensions, guards, or workflow hooks
- **Case:** `agentclinic-workshop-01-complaints-board` (`b3d9f11260ef`) in
  both arms
- **Model profile:** `satyrn-local/ternary-bonsai-2-9b`, context window
  `20480` tokens, maximum output `4096` tokens, seed `1`, thinking `off`
- **Profiles:** model-card sampling (`temperature 0.7`, `top_p 0.8`,
  `top_k 20`) and greedy sampling (`temperature 0.0`, `top_p 1.0`, `top_k 0`)

## Problem

Unstated model settings cause truncation, runaway thinking, wrong-model runs,
or comparisons that cannot be reproduced.

## Eval case

Both arms run the repaired AgentClinic Phase 2 case
`agentclinic-workshop-01-complaints-board` with case hash
`b3d9f11260efe1b354a1a327a6a46ba4d38b3eacc02b96e77bdb93c12cd76372`. The
experiment runs two fresh model-card trials and two fresh greedy trials. It
does not reuse any earlier control record. The case content does not change,
so both arms use the same case hash.

Both arms declare the full model profile and apply it with
`satyrn-evals run --apply-model-profile`. They use the same model, weights
digest, context window, output limit, seed, and thinking level. They also use
the same plain Satyrn Agent policy: `--no-context-files`, `--no-skills`, and
`--remediations none`. The single factor is the declared sampling profile:

| Arm | Temperature | Top-p | Top-k |
| --- | ---: | ---: | ---: |
| LPE11 model-card | `0.7` | `0.8` | `20` |
| LPE11 greedy | `0.0` | `1.0` | `0` |

Both arms record effective `min_p: 0.0` and `presence_penalty: 1.5` from the
Bonsai 2 9B non-thinking profile. The experiment does not stack any other Easy
lesson. No extension, guard, acceptance gate, or workflow hook is loaded. Pi
is not run in this trial.

The support change is in Satyrn Evals `04f1b01` and Satyrn Agent `0cd25b0`.
Satyrn Evals accepts `--apply-model-profile` for Satyrn Agent only and rejects
it for Pi. It passes the profile output limit, seed, sampling values, and
thinking level to Satyrn Agent and adds `--record-model-profile`. Satyrn Agent
records the effective model settings in `configuration_effective`, and the
harness maps them into `configuration.runtime.model_profile`. The model profile
adds optional `top_k` and `thinking` fields; existing schema version 1
profiles load with `top_k: 0` and `thinking: off`. The option is explicit and
default-off. Existing arms keep their command and effective configuration
identity.

## Evidence

AgentClinic decisions pin thinking level, max tokens, compaction reserve, HTTP
idle timeout, stage timeout, and a model check before every prompt. AI Dev
Workshop uses a 60K context and high thinking. Mellum's recipe records
effective sampling and context settings. That source evidence is in the
[Easy persuasion and configuration harvest](../../research/2026-12-27-easy-persuasion-configuration-harvest.md).

Localpowers exploratory screen at two fresh trials per arm:

- Preregistration:
  [LPE11 model and sampling profile preregistration](../../research/2026-12-28-lpe11-model-profile-preregistration.md)
- Results:
  [LPE11 model and sampling profile results](../../research/2026-12-28-lpe11-model-profile-results.md)
- Fresh raw evidence root:
  `localpowers-evidence/lpe11-model-profile-n2-2026-12-28` from
  `~/projects/satyrn`, outside Git
- Fresh manifest SHA-256:
  `05cd95e97db01e047155ca53392c077da1fd304ae93d503e6713e0b35d02219a`

The model-card profile SHA-256 is
`21db47823f3d193599e2100adcdc3346e5a60a34bc56eb65b77d402e1cea40a5`. The
greedy profile SHA-256 is
`fb5216744651b61c68ccb0a50a9a5d3c3306a569953e3fb86941e34aecf70015`. The
model-card command digest is
`a00d277091dba8de2f817b7e2bc8731c8337c9fab910532b8889b52e805d9848`. The greedy
command digest is
`eb451445569539ba47438cc943be1e1067c1186c32e9b52290e000fcc63c236a`. Both arms
have input digest
`a435333852720e1d3de3f2b07ac491fdf14e23b9c0e6fa0204e375a8723543dc`. The
model-card effective configuration hash is
`fe1fcbaeb21ca4ee0dcc5bbf2047f2d9ef6b6fae8007a8228eacf1d0471baa3e`. The
greedy effective configuration hash is
`8d364f9bfe5d9032e78b6c50a202ac90a8ddb0b3b32e17b2949d34400460daf7`.

## Change

Declare the full model profile and apply it to Satyrn Agent:

```text
satyrn-evals run --apply-model-profile
```

`agent-config.json` records `apply_model_profile: true`. The session
`configuration_effective` event and the public record
`configuration.runtime.model_profile` record the effective context window,
output limit, seed, temperature, top-p, top-k, min-p, presence penalty, and
thinking level. Both arms record the declared sampling values exactly.

The control arm keeps the documented Bonsai 2 9B non-thinking model-card
sampling values. The treatment arm uses greedy sampling. All other declared
profile values stay fixed.

## Validation

The counted sample has four fresh trials, two per arm, in a preregistered
order. All four trials are mechanically valid. All four trials completed with
complete cleanup and no error block. All four trial instructions match the
base case instruction. Both arms record 11 capability registrations and keep
`LLMCompaction`. No guard block, guard replacement, timeout replacement,
truncation, or parse failure occurred.

| Arm | Trials | Valid | Passed | Valid checks | Turns median | Tokens median | Wall median | Tool errors | Compactions | Out-of-layout files |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| LPE11 model-card | 2 | 2 | 0 | 18/26 (69.2%) | 43.0 | 20,899.0 | 188.7s | 2 | 3 | 0 |
| LPE11 greedy | 2 | 2 | 0 | 17/26 (65.4%) | 27.0 | 14,061.5 | 118.6s | 2 | 1 | 1 |

Both arms passed 0 of 2 trials. The greedy arm passed one fewer check out of
26. It had lower medians for turns, tokens, and wall time, and it created
`test_complaints.py` as an out-of-layout file in one trial.

Both model-card trials failed the same four checks: the module-level seeded
list, the exact `"Scope creep never ends."` seed, the card display, and one
card per complaint. One greedy trial failed the timestamp, card, and
one-card-per-complaint checks. The other greedy trial failed the positional
constructor, timestamp, card, seeded-list, and scope-creep seed checks.

The four sanitized entries are in `scorecards/entries/` and on the
[scorecard](../../scorecard.md) page. The two model-card entries use the arm
label `LPE11 model-card`. The two greedy entries use the arm label
`LPE11 greedy`.

## Interpretation

This Easy configuration lesson does not load an extension. The pass-rate
signal is null. Both arms passed 0 of 2 trials. The model-card arm passed 18/26
checks and the greedy arm passed 17/26. Greedy sampling used fewer turns,
tokens, and wall time in this sample, and it added one out-of-layout file. The
screen does not declare a winner.

The model profile application worked as specified. All four trials recorded
the declared output limit, seed, thinking level, and sampling values in the
runtime event and public record. No truncation or parse failure occurred.

The sample is two trials per arm on one case and one model profile at a
20,480-token context window. The 0.7 versus 0.0 temperature change also changes
effective randomness, so the screen cannot separate a quality effect from
per-run variation. The failure pattern limits the lesson. Both arms still
failed the card display, one-card-per-complaint, and module-level seeded-list
requirements. Greedy sampling also produced one timestamp failure and one
broken module rewrite. A later combined Easy collection must watch the
recurring model contract and template wiring failures, the tendency to rename
or wrap the seeded `complaints` list, and the out-of-layout test file. A
repeated fixed sample is necessary before any rate claim.

### Run it yourself

Use the Satyrn Evals integration commit `04f1b01` and Satyrn Agent `0cd25b0`.
Start each trial from a fresh workspace with the profile files in the raw
evidence root. Run both arms in the same experiment.

```bash
uv run --frozen satyrn-evals run \
  --case agentclinic-workshop-01-complaints-board \
  --provider nono --agent satyrn-agent --arm "LPE11 model-card" \
  --apply-model-profile \
  --host-profile <host-profile.json> \
  --model-profile <model-profile-model-card.json> \
  --run-root <run-root> --runs 1

uv run --frozen satyrn-evals run \
  --case agentclinic-workshop-01-complaints-board \
  --provider nono --agent satyrn-agent --arm "LPE11 greedy" \
  --apply-model-profile \
  --host-profile <host-profile.json> \
  --model-profile <model-profile-greedy.json> \
  --run-root <run-root> --runs 1
```
