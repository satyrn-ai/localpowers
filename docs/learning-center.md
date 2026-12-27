# Learning center

This is the first slice of the Localpowers learning center. It follows the
structure of the Small AI Learning Center, but uses Satyrn Agent and Ternary
Bonsai 2 9B as the working example. The center grows with evidence from
Localpowers cycles and retained reports.

## Contents

- [Introduction](#introduction)
- [Getting started](#getting-started)
- [Glossary](#glossary)
- [Pathologies](#pathologies)
- [Lessons](#lessons)
- [Scoreboard](#scoreboard)
- [Challenge](#challenge)

## Introduction

Small models can do useful coding work when the harness keeps the steps
small, shows the next action as a fact, and checks the result. A skill or a
prompt asks the model to follow guidance. It does not guarantee that the model
will follow it. Deterministic hooks, typed results, and repeatable checks
move the workflow shape into code.

Satyrn Agent runs the model, the tools, and the session. Satyrn Evals controls
the case, the sandbox, the trial record, and the evidence. Localpowers records
the experiments and the decisions.

## Getting started

This path uses Satyrn Agent `0.1.0` with the `Ternary-Bonsai-2-9B-PQ2_0.gguf`
weights on macOS Metal. The weights digest is
`7a89ab48f5038c704480f60781f9b8d4035351f5f6beb7d11fad80001fde23f9`. The model
profile uses context window `20480`, output limit `4096`, seed `1`, temperature
`0`, and top-p `1`.

1. Enter the Satyrn Evals integration worktree with `devenv shell` and confirm
   that `uv run --frozen satyrn-evals list-cases` lists the AgentClinic cases.
2. Prepare a schema version 3 host profile with a `toolchain_paths.satyrn-agent`
   list. The list gives the Satyrn Agent executable, its `libds4.dylib` file,
   the virtual environment, the source tree, and the Python runtime. Prepare a
   schema version 1 model profile for the Bonsai 2 9B weights.
3. Check the model profile and the selected model with:

   ```bash
   uv run --frozen satyrn-evals check-inference \
     --host-profile <host-profile.json> \
     --model-profile <model-profile.json>
   ```

4. Run one trial with Satyrn Agent and the easiest case:

   ```bash
   uv run --frozen satyrn-evals run \
     --case agentclinic-01-home-page \
     --provider nono \
     --agent satyrn-agent \
     --host-profile <host-profile.json> \
     --model-profile <model-profile.json> \
     --run-root <run-root> \
     --runs 1
   ```

5. The trial writes one public record below `<run-root>/runs/`. The record
   names the agent version, model digest, hardware offload evidence, token
   usage, checks, and cleanup state. Keep raw evidence in the local evidence
   store. Use `report --run-root <run-root>` for aggregate results and
   `evidence-index` for a hash manifest outside the raw root.

The first live preparation used the Satyrn Evals and Satyrn Agent integration
branches. The two smoke trials in the
[Satyrn Agent workshop screen](research/2026-12-27-satyrn-agent-workshop-overnight.md)
were mechanically valid on macOS Metal. The same record lists the integration
smoke-test commands and results. The home page passed 12 of 14 checks,
and Phase 2 passed 6 of 13 checks. The screen is exploratory and makes no
comparative claim.

## Glossary

Read the [Localpowers glossary](glossary.md) for project terms, and the Satyrn
Evals operator guide for terms such as host profile, model profile, and public
record.

## Pathologies

The [Localpowers research records](research/README.md) list observed failure
patterns and their evidence. Add a pathology only when a retained record shows
the failure and names its cause or its uncertainty.

## Lessons

Lessons follow the Mellum Worker lesson shape: problem, eval case, evidence,
change, validation, interpretation, and how to run it again. Each trial or
experiment gets its own writeup. The Easy group uses persuasion and project
configuration only. Start at the [lesson index](lessons/README.md); sources are
in the [Easy persuasion and configuration harvest](research/2026-12-27-easy-persuasion-configuration-harvest.md).

## Scoreboard

The scoreboard summarizes retained Satyrn Agent reports by arm, case revision,
agent version, model, host profile, checks, valid trials, invalid trials, and
budget. It includes Historical A0/A1 on case hash `1ff76d938010` and the fresh
n=2 A0 v2/A1 v2 preview on repaired case hash `b3d9f11260ef`. Both v2 arms
passed 0/2 trials; each had one valid failure and one invalid trial. The
[Phase 2 v2 n=2 result](research/2026-12-27-phase2-v2-n2-results.md) declares
no winner.

The scorecard source entries are stored in `scorecards/entries/<run-id>.json`.
Each entry holds one sanitized trial record with the arm, the effective
configuration hash, the case hash, the agent version, the host profile, the
failure, quality, and budget fields. The effective configuration hash covers
the declared arm, agent and model settings, effective command and input
digests, runtime settings, and registered capabilities. It does not depend on
host paths. A record with no runtime event states that fact and does not claim
the internal settings.

The scorecard also shows capability registration and intervention counts. A
measured trace with no event shows `0`. An absent or corrupt trace shows
`missing`. Old records keep `null` or `n/a` for the new fields. Raw evidence
stays in the local evidence store. Read the generated
[scorecard](scorecard.md) for the current trials.

## Challenge

The challenge cases and progress pages are planned for LP.8c. They wait for a
stable Satyrn Agent evidence format and a preregistered decision rule.
