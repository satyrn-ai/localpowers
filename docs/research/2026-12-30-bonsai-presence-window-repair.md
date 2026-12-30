# Bonsai 2 9B presence-window seeding repair

- Date: 2026-12-30
- Status: repaired at Satyrn Agent `3a7a775`; canonical native library
  rebuilt; no new paid batch launched. Historical blocks on the pre-fix native
  library keep their recorded identities and need explicit deviation labels.
- Evidence: `localpowers-evidence/presence-repair-2026-12-30`; manifest
  SHA-256 `9a3b5f4befb9cd8c52df25e48d31fe129bdcd6a82d07ac3ae4899186866a367f`.
- Related: [M-03 repaired control results](2026-12-30-m03-repaired-control-results.md),
  [Easy-to-Medium transfer results](2026-12-30-easy-to-medium-transfer-results.md),
  [M-02 plain Medium baseline results](2026-12-30-m02-plain-medium-baseline-results.md),
  and [Medium remedy register](2026-12-30-medium-remedy-register.md).

## Observation

An upstream review of `satyrn-agent#106` found that local qwen35 patch `0117`
(originally `0116` before the later renumbering) seeded the Bonsai 2 9B
64-token presence window inside `ds4_session_note_output` instead of
`ds4_session_begin_sampling`.

The ds4-py decode loop samples a token, evals it into the checkpoint, and then
calls `ds4_session_note_output`. With the old seeding point, the first token
after `ds4_session_begin_sampling` was sampled with an empty presence bias.
The seed then read a checkpoint that already contained the sampled token and
recorded the token a second time. The ring held 63 distinct penalized tokens
instead of 64, and the oldest prompt token left the window one step early.

## Effective sampling condition

The condition is active on the current Satyrn Agent stack, not only on an
explicit non-zero override:

- The frozen model-profile JSON has `temperature: 0.0`, `top_p: 1.0`, and no
  `presence_penalty` field.
- Satyrn Evals launches `satyrn-agent` with `--nothink` and does not set
  `apply_model_profile`; the model profile does not set presence penalty.
- Satyrn Agent applies its Bonsai 2 9B family profile in
  `src/satyrn_agent/capabilities/sampling.py`: non-thinking mode uses
  `presence_penalty = 1.5` and thinking mode uses `1.0`.
- `SamplingOverrides` and the config schema have no `presence_penalty` field,
  so a model profile or config override cannot set it to zero.
- Both stock and Pax Satyrn Agent commands run with thinking off, so both arms
  on the pre-fix stack carry the deviation.

## Repair and verification

Satyrn Agent commit `3a7a775` adds qwen35 patch `0123`. It seeds the ring from
the last up to 64 checkpoint tokens in `ds4_session_begin_sampling`, immediately
after clearing `presence_bias`, and leaves `ds4_session_note_output` to record
only the generated token. The unused `presence_window_seeded` field is removed.

The host regression in `tests/test_bonsai25_host.c` follows the real order:
64 prompt tokens in the checkpoint, `begin_sampling`, a first-sample assertion
that all 64 prompt tokens are penalized, a checkpoint push for a sampled token,
and `note_output` with assertions that the oldest prompt token leaves and the
remaining 63 prompt tokens plus the sampled token form the 64-token window.
The new test failed on the old code at the first-sample assertion and passed
after the fix. `make -C .ds4/tree test-bonsai25-host` passed.

Reconstruction and gates:

- `ds4-check --model qwen35` passed on all 123 qwen35 patches; the materialized
  tree hash is `e9704d1ec3c76f383533d1b73f179a543406e5d8`.
- The Satyrn Evals integration lock and record were updated at `5af3393`.
  Evals: 908 passed, 28 skipped, 98 subtests; `prek run --all-files` and
  `zensical build --strict --clean` passed.
- Satyrn Agent `prek run --all-files` passed. The full test suite passed 895
  tests with 35 skipped using the reviewed local ds4-py `0f17468` overlay; the
  model-free suite passed 804 tests. The model-free coverage command remains
  below its 100% gate at 97.59% because of pre-existing uncovered acceptance
  and fallback branches; this native change adds no Python source.
- The shell tool suite reaches a pre-existing macOS test-harness problem where
  `/usr/bin/git` resolves through `xcrun` back into the test's `git` shim; it
  was not caused by this patch.

The canonical CUDA library was rebuilt on a fresh Secure NVIDIA GeForce RTX
4090 24 GB pod in EUR-IS-2 with image
`runpod/pytorch:3.1.1-cu1320-torch2150-ubuntu2404`, CUDA 13.2, `sm_89`, from
the reconstructed patch tree. The pod ran from 15:55:33 UTC to about 16:00 UTC
and was deleted after retrieval; estimated cost is about `$0.07`.

| New native identity | Value |
| --- | --- |
| Native library SHA-256 | `6451555ddf64adf1aa9ba38ee310d4e6bb6026a929bc37e78484b192176c972d` |
| ABI manifest SHA-256 | `d9af52db69a15712231d1fce8fbb6c622196f5934718ecccbcf048d5f25b79ce` |
| `libds4.so.gz` SHA-256 | `80d933a91e565ce963c2362958022621ccb8dd0c3da8aff00da16e21b4299ecf` |
| `libds4.abi.json.gz` SHA-256 | `90ef386d973ac35a9a78dcece6ba97a51d853260e9062c781fda8dabc62b2462` |
| `ds4py check` | 80 bindings including Satyrn extension bindings; 58 required ok; layouts ok |
| Deployment archive | `presence-code-clean.tgz`, SHA-256 `96e13b1be589ab8332210a0c45f3f83b723d6bb9c867abda62c24c7769dcd4a5`, 1,805 files |
| Tree manifest SHA-256 | `70d4ffef0931f537bc441f78de4f6d353018828a06259176feb8c6e1a2a2a259` |

The deployment archive combines Evals `5af3393`, Agent `3a7a775`, and ds4-py
`0f17468`. The local Metal library at `.ds4/ds4py/lib/libds4.dylib` was rebuilt
from the same tree and has SHA-256
`d650866b746804e9badd9e1dc9be574ef9f395950df0ba9691538dd33106f913`.

## Historical blocks and next steps

The pre-fix seed shipped as patch `0116` in Agent commit `87d0926` and
`30171e0`, then as patch `0117` in `caaaadd`. Recorded blocks on those patch
sets include E-04 CUDA repeat, E-05 Easy lesson repeats, M-01 fresh-worker
smoke, M-02 plain Medium baseline, Easy-to-Medium transfer, original M-03, and
the M-03 repaired control. Their recorded native library SHA-256 values stay
unchanged. Do not pool them silently with runs on the new library. This record
does not rewrite their original results.

Any new counted batch needs a new preregistration that names the new native
identity and the pre-fix deviation. A fresh M-03 control on the new stack is a
prerequisite before M-04 quality work; the owner decides whether to rerun
affected cohorts or label the pre-fix blocks explicitly.
