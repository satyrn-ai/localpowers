# MR-2 loop detector screen 6 preregistration

- Date: 2026-12-31
- Status: FROZEN before screen 6 slot 1. No paid screen 6 slot has started at
  freeze time. RunPod execution awaits the owner's explicit ok. Screen 5
  exposed a post-compaction baseline/nudge binder fault in the treatment arm.
  ds4-py `9a85927` repairs that fault. Screens 4 and 5 stay unchanged and keep
  their original denominators.
- Purpose: measure the existing Harness `DetectLoops` capability on the Feature
  edition after the model-free replay showed that it catches exact repeated
  calls and identical results and does not trigger on legitimate edit-then-test
  reruns.
- Related records:
  [screen 5 results](2026-12-31-mr2-loop-detector-screen5-results.md),
  [screen 5 preregistration](2026-12-31-mr2-loop-detector-screen5-preregistration.md),
  [MR-2 replay](2026-12-31-mr2-loop-replay.md),
  [Medium remedy register](2026-12-30-medium-remedy-register.md), and
  [overnight work plan](2026-12-31-overnight-work-plan.md).

## Question and boundary

Does enabling the built-in `detect_loops` plugin in the minimal Pax launch
change repeated tool-call behavior, grading, or expensive failures compared
with plain Pax on the same Feature edition? This is a separate M-04 loop
follow-up. Do not combine it with the MR-1 acceptance gate. The replay is
model-free evidence only. This is a fresh n=1 per arm screen, not a winner
test. Make no detector effect claim. Run a larger block only if the screen is
valid and shows usable opportunities.

## Stack and arms

| Item | Frozen value |
| --- | --- |
| Satyrn Evals | `7eb534a357dea0b69301328fad27c96390fd9410` |
| Satyrn Agent | `25b9154e95848fe92e1d0ccf4d61aa044e0dddeb` |
| ds4-py | `9a85927b04bdeacdeacda0af5fe6b2b0d2628f31` |
| Deployment archive | `mr2-code-clean-7eb534a-9a85927.tgz` (5,747,695 bytes), SHA-256 `4e795353ab6bbe0381ddc083ef13708bd01e5f844652436f5bdbaf565bce194b` |
| Tree manifest | 1,848 entries, SHA-256 `0e90bce6dfe59a25876b1914877e3b9977cd1437886192a5dc7b442fbe010e1e` |
| Case | `agentclinic-medium-r2-feature-easy`, hash `d2db34d56d090b404887876dc6182856ad356a2348c166333e66293146a6ddd8` |
| Model | `satyrn-local/ternary-bonsai-2-9b`, context 20,480 |
| Weights SHA-256 | `3561df7ac7d26a71ffa991ac2db740b10841c3a350aa2676ccd3ff5d428b4e8b` |
| Model profile SHA-256 | `14889906891bb7b0d768a37d44dc4aa3dc2b084125648a92537f5b6ff16fb3f4` |
| Host profile SHA-256 | `604841f2f8dfa3c0e329d0d027ce4891b6380b1e23f9a1bd6015c5f26c87b6fd` |
| Agent and allowlist | `satyrn-agent-pax`; `read_file,write_file,edit_file,shell` |

The screen 6 stack pins ds4-py `9a85927`, which repairs the screen 5 T1
post-compaction baseline/nudge binder fault. Screens 4 and 5 remain unchanged
and keep their original denominators.

Both arms use the same screen 6 archive. The treatment keeps the default
`DS4_PAX_DETECT_LOOPS=1` and loads the built-in `detect_loops` plugin with its
default action `nudge`, default call thresholds (`repeated_result_threshold=3`,
`repeated_call_threshold=5`, `alternating_calls_threshold=3`), `window=10`, and
its existing `stream_channels=('thinking',)`. Control sets
`DS4_PAX_DETECT_LOOPS=0` for its run so the same launcher omits `-x detect_loops`
and keeps the minimal launch. The only arm difference is that environment
setting. Both arms use the same case, checks, grading, model, budget, and four
prompts; neither uses `--require-verification` or `--acceptance-goal`.

## Schedule, budget, and gates

Run one fresh slot per arm in parallel: W1 control C1 (with
`DS4_PAX_DETECT_LOOPS=0`) and W2 treatment T1 (default enabled). Do not start
until the owner gives an explicit ok. Keep invalid or missing slots in the
fixed two-slot denominator; no replacement slot. Counted slots keep four
prompts, request limit 200, and a 1,800-second agent timeout. Use Secure RTX
4090 24 GB in EUR-IS-2, image
`runpod/pytorch:3.1.1-cu1320-torch2150-ubuntu2404` (corrected tag in final
record), 50 GB disk, two-hour pod lifetime, `$0.89/hr`, expected `$1–2`, block
cap `$4`. Assistant is shutdown owner; terminate both pods after evidence
retrieval.

Before slot 1, both workers must pass setup, digest verification, both case
qualifications, and the short validation smoke (`agentclinic-medium-r2-feature-easy`,
one prompt, request limit 40, 300 s timeout) with mechanical validity, CUDA
full offload, complete cleanup, no forbidden trace text, and matching
identities. Stop a worker on qualification or validation failure.

## Measures and decision rule

Report fixed-sample and valid-only passes, all-record and valid-only checks,
false completions, tokens, turns, tool calls, compactions, wall time, cost,
outcome reasons, and repeated-call patterns from the trace. When intervention
events are present in saved session evidence, report detections and nudges;
when not observable, record that gap instead of inferring detections from
behavior. Compare the treated arm with control on the same stack. Keep invalid
or unobservable slots in the denominator. This screen is a fresh screen, not a
winner test. It makes no detector effect claim.
