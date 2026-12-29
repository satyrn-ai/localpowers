# E-05 Easy lesson repeats preregistration

- Date: 2026-12-29
- Status: completed. The 192-slot block ran on 2026-12-29 UTC. See
  [E-05 Easy lesson repeats results](2026-12-29-e05-easy-lesson-repeats-results.md).
  The design fields did not change after slot 1. All pods were terminated after
  evidence retrieval.
- Cycle: E-05 Repeat the Easy lessons.
- Related records: `ROADMAP.md`, [roadmap revision](2026-12-28-roadmap-easy-medium-hard-revision.md),
  [E-04 CUDA controls results](2026-12-29-e04-cuda-controls-results.md),
  [E-03 LP5c corrections](2026-12-29-e03-lp5c-corrections.md), and the
  [Easy lessons index](../lessons/README.md).

## Question

Do the 12 Easy lesson questions repeat on the pinned CUDA stack, and which
lesson pairs show a pass, check, or cost direction with fresh controls?

E-05 is a descriptive set of 12 independent two-arm comparisons. It does not
make a significance claim and does not select a bundle for Medium. No lesson
stacks on an earlier lesson.

## Pinned stack and host

- Four Secure NVIDIA GeForce RTX 4090 24 GB workers in EUR-IS-2, cgroup v2.
- Image `runpod/pytorch:3.1.1-cu1320-torch2150-ubuntu2404`, driver 595.112.13,
  CUDA 13.2, 80 GB container disk, 30 GB `/workspace`.
- Model `Ternary-Bonsai-2-9B-PTQ1_0.gguf`, SHA-256
  `3561df7ac7d26a71ffa991ac2db740b10841c3a350aa2676ccd3ff5d428b4e8b`,
  context window 20,480.
- Source pins: Satyrn Evals `400066d`, Satyrn Agent `30171e0`, ds4-py
  `caa0efa`, ds4 patch tree `b28aef393a2d`.
- Frontend: stock Satyrn Agent. A separate Pax lesson block is not part of this
  192-slot campaign. LPE12 completion follow-ups are not supported with Pax in
  the current stack; record that unsupported combination as a gap.
- All arms use `--provider nono`, `--agent satyrn-agent`, automatic context and
  skill discovery off, `--remediations none`, no extension, guard, acceptance
  gate, completion gate, or workflow hook. The base host and model profiles are
  shared except for the two LPE11 profiles.
- No arm applies the base model profile. LPE11 applies its declared model-card
  or greedy profile with `--apply-model-profile`; all other arms leave it off.

## Lesson register

| Pair | Question | Control | Treatment | Case ids | Arm flags other than base |
| --- | --- | --- | --- | --- | --- |
| LPE1 | Do project facts and test command persist? | Facts block removed | Facts block present | `...-lpe1-control`, `...-lpe1-facts` | none |
| LPE2 | Does naming the layout help? | Base case | Layout revision | base, `...-lpe2-layout` | none |
| LPE3 | Does a developer frame in the system prefix help? | Base case | Corrected system-prefix revision | base, `...-lpe3-developer-frame-system-prefix` | none |
| LPE4 | Does verifying the whole spec help? | Base case | Verification revision | base, `...-lpe4-verify-spec` | none |
| LPE5 | Does quiet pytest output reduce cost? | Base case | Quiet pytest revision | base, `...-lpe5-quiet` | none |
| LPE6 | Does a lean tool allowlist help? | Default tool set | Explicit allowlist | base, base | treatment `--tool-allowlist read_file,write_file,edit_file,run_command` |
| LPE7 | Does the short spec-pointing prompt help? | Base case | Short-prompt revision | base, `...-lpe7-short-prompt` | none |
| LPE8 | Does the scope fence and in-process rule help? | Base case | Scope-in-process revision | base, `...-lpe8-scope-in-process` | none |
| LPE9 | Do no-bend project facts help? | Base case | No-bend revision | base, `...-lpe9-no-bend` | none |
| LPE10 | Does recent-context compaction help under context pressure? | Default compaction | Tail budget 8000 | base, base | treatment `--compaction-keep-recent-tokens 8000` |
| LPE11 | Does the sampling profile change result or cost? | Model-card profile | Greedy profile | base, base | both `--apply-model-profile` with their declared profile |
| LPE12 | Do completion follow-up prompts act? | Plain replies | Follow-ups on | base, base | treatment `--completion-followups` |

The common case prefix is `agentclinic-workshop-01-complaints-board`. The
control and treatment case hashes are the loaded manifest hashes; they are
recorded by generated preflight identities, not by hand.

## Sample, order, and workers

The fixed sample has 192 fresh slots: 8 control and 8 treatment slots for each
of the 12 pairs. Each worker gets 48 slots. For every lesson each worker sees
each arm twice in this fixed four-round pattern:

- Worker 1: control, treatment, treatment, control
- Worker 2: treatment, control, control, treatment
- Worker 3: control, treatment, control, treatment
- Worker 4: treatment, control, treatment, control

Rounds are ordered 1 to 4. Within each round, lessons run in order LPE1 to
LPE12. Global slot numbering is round-major, then lesson, then worker. Each
worker plan keeps its 48 slots in that order. A started slot is never rerun.
Invalid and missing records stay in the fixed denominator of 8 per arm for
that pair.

## Limits and stop rules

- One trial, one private workspace, one agent process, one GPU per worker.
- Keep one pinned GPU SKU, image, driver, host profile, model, and shared
  native library for all 192 slots. No substitution inside the block.
- Stop a worker on a configuration mismatch. Keep the started record and report
  the pair as incomplete if a cap or host stop prevents remaining slots.
- The maximum spend cap is $20. Each worker stops by 5.5 hours to stay under
  the cap. The shutdown owner is the agent.

## Measures and inactive mechanisms

For each pair report fixed-sample valid passes out of 8, valid-only passes with
the valid and invalid counts, check fractions for all and valid records,
missing records, invalid causes, and cost measures. Report turns, tool calls,
failed tool calls, input tokens, output tokens, total tokens, compactions, and
wall seconds for all and valid records. Record the effective configuration,
case and input digests, host and model profiles, native library digest, and
whether treatment mechanisms were present.

An inactive mechanism is a lesson treatment whose expected event or setting is
absent. Do not credit an inactive mechanism. LPE3 must record the system-prefix
input digest and that the model received it. LPE6 must prove the tool allowlist
capability and actual tool profile difference. LPE9 must report if the control
never changes tests, lockfile, or configuration. LPE10 must report context
pressure evidence, in particular compactions and token pressure; if absent,
record the limit. LPE11 must preserve both applied runtime sampling profiles.
LPE12 must record follow-up event counts; if zero, record that no follow-up ran.
LPE12 with Pax is recorded as an unsupported combination gap.

## Decision framing

Each pair is described, not declared a winner. A treatment has a positive
descriptive pass direction when its fixed-sample valid passes exceed its fresh
control. Minimum practical benefit is one additional valid pass in eight with
no loss of check quality; allowable cost is no material increase in the median
tokens or wall time. These are reporting frames, not optional stopping rules.
Publish all 12 pairs, including null, negative, invalid, and inactive results.

## Status fields to fill before slot 1

- Owner cost approval: approved E-05 contingency on 2026-12-29 UTC: four Secure RTX 4090 EUR-IS-2 workers, six-hour stop, $20 maximum cap, agent shutdown owner; actual stop capped at 5.5 hours
- Host profile digest: `534bb23d6106c63cdfcedd66b0a043034615fd7bef4d771fadb55c00e1c7f567` on all four workers
- Base model profile digest: `14889906891bb7b0d768a37d44dc4aa3dc2b084125648a92537f5b6ff16fb3f4`
- LPE11 model-card profile digest: `f1e4bf4802011b80508576f26fbad0517ddd4fca241d8d45110e2965e2c8525d`
- LPE11 greedy profile digest: `d0a1790d1f1009cc79a2c1a2be3824ceb3bf32ff3cc7a50d3f991d370bef528b`
- Native library digest: `971194554a1999879c1e79019bf7dca4472c08dac58805707dc4f289363763e2`, built once from patch tree `b28aef393a2d` and copied to all four workers
- Runner block ID and plan paths: `e05-easy-repeats-20261229`; four worker plans are in the raw evidence archives under `plan.json` per worker
- Raw evidence root and manifest digest: `localpowers-evidence/e05-easy-repeats-2026-12-29` with manifest SHA-256 `847959d6732127254b7025fa1dc4d26c7854923147ea11dd667a71736c668a3b` and 8 files

## Dated note (2026-12-29)

The original design fields, sample, order, arms, measures, decision framing, and
cap do not change. E-05 has eight comparisons with equal fixed pass counts:
LPE2, LPE3, LPE4, LPE5, LPE6, LPE7, LPE8, and LPE12. LPE3 belongs in that
group. Regrades stay separate from original scores and keep original validity
and costs. Missing measures stay marked as unavailable. No Easy result
automatically enters M-02.
