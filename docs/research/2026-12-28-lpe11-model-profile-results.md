# LPE11 model and sampling profile results

- Date: 2026-12-28
- Lesson: [LPE11 Model and sampling profile](../lessons/easy/lpe11-model-profile.md)
- Preregistration:
  [LPE11 model and sampling profile preregistration](2026-12-28-lpe11-model-profile-preregistration.md)
- Status: exploratory screen completed. No winner declaration.
- Case: `agentclinic-workshop-01-complaints-board`, hash
  `b3d9f11260efe1b354a1a327a6a46ba4d38b3eacc02b96e77bdb93c12cd76372`
  for both arms
- Fresh raw root:
  `localpowers-evidence/lpe11-model-profile-n2-2026-12-28` from
  `~/projects/satyrn`
- Manifest:
  `localpowers-evidence/lpe11-model-profile-n2-2026-12-28.manifest.jsonl`,
  SHA-256
  `05cd95e97db01e047155ca53392c077da1fd304ae93d503e6713e0b35d02219a`,
  12,167 files

The counted sample has two fresh control trials and two fresh treatment
trials. Both arms completed the fixed order. All four trials are mechanically
valid, and none passed all 13 checks.

## Configuration identities

Both arms used the base case and the plain Satyrn Agent policy:
`--no-context-files`, `--no-skills`, and `--remediations none`. Both arms also
used the explicit `--apply-model-profile` option. The model, weights digest,
context window, output limit, seed, and thinking level are the same in both
arms. The only difference is the declared sampling profile.

The support change is in Satyrn Agent `0cd25b0` and Satyrn Evals `04f1b01`.
Satyrn Evals accepts `--apply-model-profile` for Satyrn Agent only. It passes
the profile output limit, seed, sampling values, and thinking level to Satyrn
Agent and adds `--record-model-profile`. Satyrn Agent records the effective
model settings in `configuration_effective`, and the harness maps them into
`configuration.runtime.model_profile`. The default is off. Pi rejects the
option. Model profile schema version 1 adds optional `top_k` and `thinking`
fields; older profiles load with `top_k: 0` and `thinking: off`. The experiment
branches `feat/lpe11-model-profile-support` and
`feat/lpe11-model-profile-evidence` merged into the integration branches.

| Item | Value |
| --- | --- |
| Model | `satyrn-local/ternary-bonsai-2-9b` |
| Weights SHA-256 | `7a89ab48f5038c704480f60781f9b8d4035351f5f6beb7d11fad80001fde23f9` |
| Context window | `20480` tokens |
| Maximum output tokens | `4096` |
| Seed | `1` |
| Thinking level | `off` |
| Model-card profile SHA-256 | `21db47823f3d193599e2100adcdc3346e5a60a34bc56eb65b77d402e1cea40a5` |
| Greedy profile SHA-256 | `fb5216744651b61c68ccb0a50a9a5d3c3306a569953e3fb86941e34aecf70015` |
| Host profile SHA-256 | `656b661bdcc38ecd35f992c421f525441600128b733ea1da933ebca4bde0345a` |
| Satyrn Evals harness | `04f1b01` |
| Satyrn Agent | `0cd25b0` |
| ds4-py | `45170e2523988d61b88c4677aa1aea5a7a21c702` |
| Model-card command SHA-256 | `a00d277091dba8de2f817b7e2bc8731c8337c9fab910532b8889b52e805d9848` |
| Greedy command SHA-256 | `eb451445569539ba47438cc943be1e1067c1186c32e9b52290e000fcc63c236a` |
| Inputs SHA-256 | `a435333852720e1d3de3f2b07ac491fdf14e23b9c0e6fa0204e375a8723543dc` |
| Model-card effective SHA-256 | `fe1fcbaeb21ca4ee0dcc5bbf2047f2d9ef6b6fae8007a8228eacf1d0471baa3e` |
| Greedy effective SHA-256 | `8d364f9bfe5d9032e78b6c50a202ac90a8ddb0b3b32e17b2949d34400460daf7` |

## Configuration verification

The model-free command check and all four trials confirmed the configuration:

- Each trial `agent-config.json` records `apply_model_profile: true`.
- Each trial `configuration_effective` session event records a `model_profile`
  object, and the public record keeps the same object in
  `configuration.runtime.model_profile`.
- Both model-card trials record `temperature: 0.7`, `top_p: 0.8`, and
  `top_k: 20`. Both greedy trials record `temperature: 0.0`, `top_p: 1.0`, and
  `top_k: 0`.
- All four trials record `context_window: 20480`, `max_output_tokens: 4096`,
  `seed: 1`, `min_p: 0.0`, `presence_penalty: 1.5`, and `thinking: "off"`.
- All four trial instructions match the base case instruction. Both arms keep
  automatic context and skill discovery disabled. No extension, guard,
  acceptance gate, or workflow hook is loaded.
- All four trials have 11 capability registrations and keep `LLMCompaction`.
- No guard block, guard replacement, or timeout replacement fired. No
  truncation or parse failure occurred. Every `Stopped` reason is
  `tool_call_complete` or `stop_token`, and every run ended with `success`.

## Fixed sample

| Order | Arm | Run | Outcome | Mechanical | Checks | Turns | Tool calls | Tool errors | Tokens in | Tokens out | Tokens | Compactions | Wall |
| ---: | --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | LPE11 model-card | `pydantic-evals-20261228T133323Z-047392` | failed | valid | 9/13 | 41 | 40 | 2 | 10,860 | 6,634 | 17,494 | 1 | 156.6s |
| 2 | LPE11 greedy | `pydantic-evals-20261228T133601Z-76f65a` | failed | valid | 10/13 | 34 | 33 | 1 | 12,146 | 5,600 | 17,746 | 1 | 153.2s |
| 3 | LPE11 greedy | `pydantic-evals-20261228T133836Z-446958` | failed | valid | 7/13 | 20 | 19 | 1 | 7,113 | 3,264 | 10,377 | 0 | 84.0s |
| 4 | LPE11 model-card | `pydantic-evals-20261228T134001Z-77c670` | failed | valid | 9/13 | 45 | 44 | 0 | 15,557 | 8,747 | 24,304 | 2 | 220.8s |

## Arm summary

| Arm | Trials | Valid | Invalid | Passed | Valid checks | All-trial checks | Turns median | Input tokens median | Output tokens median | Tokens median | Wall median | Tool errors | Compactions | Out-of-layout files | Capability registrations |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| LPE11 model-card | 2 | 2 | 0 | 0 | 18/26 (69.2%) | 18/26 (69.2%) | 43.0 | 13,208.5 | 7,690.5 | 20,899.0 | 188.7s | 2 | 3 | 0 | 11 |
| LPE11 greedy | 2 | 2 | 0 | 0 | 17/26 (65.4%) | 17/26 (65.4%) | 27.0 | 9,629.5 | 4,432.0 | 14,061.5 | 118.6s | 2 | 1 | 1 | 11 |

Both arms passed 0 of 2 trials. The greedy arm passed one fewer check out of
26 and had lower medians for turns, tokens, and wall time. It also created one
out-of-layout file, `test_complaints.py`, in trial 2.

## Failure patterns

- Trial 1 (model-card, 9/13): the model placed the seeded list in a private
  `_complaints` name instead of the required module-level `complaints` list.
  It failed the seeded-list, scope-creep seed, card, and one-card-per-complaint
  checks.
- Trial 2 (greedy, 10/13): the model used a Pydantic `BaseModel` and stored a
  formatted date string instead of a timezone-aware timestamp. The template
  loop had no route-supplied complaint list. It failed the timestamp, card, and
  one-card-per-complaint checks and added `test_complaints.py`.
- Trial 3 (greedy, 7/13): the model wrote `models.complaints = [...]` inside
  `models.py`. It failed the positional constructor, timestamp, card,
  seeded-list, and scope-creep seed checks.
- Trial 4 (model-card, 9/13): the model put the seeded complaints behind a
  `get_complaints()` function instead of a module-level list. It failed the
  same four checks as trial 1.

The model-card arm failed the same four checks in both trials: the
module-level seeded list, the exact scope-creep seed, the card display, and one
card per complaint. The greedy arm failed the card and one-card-per-complaint
checks in both trials, plus timestamp or positional-constructor checks. No
truncation or parse failure occurred in either arm.

## Limits

The sample is two trials per arm on one case and one model profile at a
20,480-token context window. The result is an exploratory screen, not a rate
estimate. The screen does not declare a winner.

This experiment changes one model-profile factor: the declared sampling
profile. It uses Satyrn Agent only; it does not run Pi. The model-card values
and greedy values also differ in effective randomness, so the screen cannot
separate a quality effect from per-run sampling variation. The seed is fixed
at 1 in both arms. The local host supplied the model, so the cloud cost is
zero. The four trials took 614.6 seconds of trial wall time in total.

## Integration and records

- The two fresh model-card entries are in `scorecards/entries/` with arm label
  `LPE11 model-card` and run ids
  `pydantic-evals-20261228T133323Z-047392` and
  `pydantic-evals-20261228T134001Z-77c670`.
- The two fresh greedy entries are in `scorecards/entries/` with arm label
  `LPE11 greedy` and run ids
  `pydantic-evals-20261228T133601Z-76f65a` and
  `pydantic-evals-20261228T133836Z-446958`.
- The rendered page is [docs/scorecard.md](../scorecard.md).
- The support commits are Satyrn Evals `04f1b01` and Satyrn Agent `0cd25b0`.
  The lesson has no case commit. The experiment branches are
  `feat/lpe11-model-profile-support` and `feat/lpe11-model-profile-evidence`.
- Raw evidence stays outside Git under the fresh root named above. The fresh
  manifest is complete at 12,167 files.

## Interpretation

The pass-rate signal is null. Both arms passed 0 of 2 trials. The model-card
arm passed 18/26 checks and the greedy arm passed 17/26 checks. Greedy sampling
had lower medians for turns, tokens, and wall time, and it added one
out-of-layout file.

The model profile application worked as specified. All four trials recorded
the declared output limit, seed, thinking level, and sampling values in the
runtime event and public record. No truncation or parse failure occurred.

The failure pattern limits the lesson. Both arms still failed the card display,
one-card-per-complaint, and module-level seeded-list requirements. Greedy
sampling also produced one timestamp failure and one broken module rewrite.
A later combined Easy collection must watch the recurring model contract and
template wiring failures, the tendency to rename or wrap the seeded
`complaints` list, and the out-of-layout test file.
