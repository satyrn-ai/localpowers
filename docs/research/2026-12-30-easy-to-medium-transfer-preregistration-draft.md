# Easy-to-Medium transfer comparison preregistration draft

- Date: 2026-12-30
- Status: draft for owner review. No transfer slot ran. No spend is approved.
  Freeze the case revision, hashes, sample, schedule, and cap before slot 1.
- Purpose: measure whether the measured Easy bundle transfers to the plain
  Medium sequence. This is the transfer comparison that precedes Medium remedy
  selection. It is separate from the completed exploratory M-02 iteration.
- Related records:
  [M-02 plain Medium baseline results](2026-12-30-m02-plain-medium-baseline-results.md),
  [M-02 plain Medium baseline preregistration](2026-12-29-m02-plain-medium-baseline-preregistration.md),
  [E-04 CUDA repeat results](2026-12-29-e04-cuda-repeat-results.md),
  [LPE Easy collection results](2026-12-28-lpe-easy-collection-results.md),
  and [M-01 Medium smoke fresh-worker results](2026-12-29-m01-medium-smoke-fresh-results.md).
- Re-planning source: current `MEDIUM-REMEDIES-HANDOFF.tmp.md` local handoff.

## Question and progression

The progression is cumulative. Measure the Easy bundle on Medium. Freeze the
measured Easy bundle as the common base for Medium remedies and both workflow
comparisons. Carry the resulting Medium configuration, including the Easy
bundle, into Hard.

The question is whether fresh plain Pax and fresh Pax with the Easy bundle
differ on the same four-prompt `agentclinic-medium-r2` task and grader. The
comparison is exploratory at first. It makes no significance claim and selects
no Medium remedy.

## Proposed arms and case revision

Both arms use the same four Medium prompts, the same 18 checks, the same
grader, the same model, the same host profile, the same native library, and
the same Pax tool allowlist. They differ only in the Easy bundle inputs and
project settings.

| Arm | Case | Agent policy |
| --- | --- | --- |
| Plain Pax control | `agentclinic-medium-r2`, hash `78db1fa4efcde1e72665c0a8ca11d036d0426b24176c5abfc6de49fb6f842a0a` | Pax, `read_file,write_file,edit_file,shell`, no context discovery, no skills, no plugins or gates |
| Pax plus Easy bundle | Proposed `agentclinic-medium-r2-easy` revision | Same Pax policy and same four prompts and grader |

The Easy bundle source is
`agentclinic-workshop-01-complaints-board-lpe-collection`, hash
`2004b1433558ed4022a3f52961e214184e8cbf8f2f01c9b0bb102b66f9916e9b`.
That case changes five files from the plain workshop case: `case.yaml`,
`instruction.md`, workspace `AGENTS.md`, workspace `pyproject.toml`, and
workspace `specs/roadmap.md`.

Proposed transfer of the bundle to Medium:

1. Copy `prompts/01.md` through `prompts/04.md`, all grader files, baselines,
   provenance, license, and the 18 expected checks byte-for-byte from
   `agentclinic-medium-r2`.
2. Add the Easy project notes to workspace `AGENTS.md`. Keep the existing
   dependency and test configuration. Do not install packages or edit
   `pyproject.toml` or `uv.lock`. Keep changes scoped to the current phase and
   do not weaken existing tests. State that project tests cover earlier phases
   only, so each phase also needs an in-process `TestClient(app)` check with
   `follow_redirects=False`. Do not start servers, `uvicorn`, or
   `python app.py`.
3. Copy the quiet pytest options from the Easy collection workspace
   `pyproject.toml`. Do not change dependencies or `uv.lock`.
4. Adapt the Easy `specs/roadmap.md` wording to the four Medium phases. Keep
   every Medium task requirement. Keep the precise contract language from the
   Easy bundle where it applies: exact `models.py` variable name `complaints`,
   no shadowing, no `__init__.py` files, in-process checks with
   `follow_redirects=False`, and no live server.
5. Do not copy the single-prompt Easy `instruction.md` into the four-prompt
   Medium case. The fixed Medium prompts are the task. Record this difference
   from the E-04 Easy collection treatment. Record any further differences in
   the new case revision.
6. Qualify the new case revision and record its case hash before slot 1. Do
   not change the case files after slot 1.

Open owner decision: approve this adapted case revision, a smaller bundle with
only `AGENTS.md` and quiet pytest settings, or another way to express the Easy
inputs on Medium. If the control must use a byte-identical case hash to the
treatment, the Evals case-input mechanism needs a separate design before this
draft can freeze.

## Fixed stack and proposed sample

Use the current integration stack after the PR #113 and ds4-py #98 sync:
Satyrn Evals `d3d01cc` (code `c9ae111`), Satyrn Agent `caaaadd`, ds4-py
`93e3a8b`. Freeze the exact revision before slot 1. Use the same model,
weights, host profile, model profile, native library, and schema as M-01 and
M-02.

Proposed exploratory sample: n=4 per arm, 8 slots total. Four fresh Secure
RTX 4090 24 GB workers run one control slot and one treatment slot each. Use
two-hour stops. Fixed schedule:

| Worker | Order 1 | Order 2 |
| --- | --- | --- |
| W1 | C1 | T1 |
| W2 | T2 | C2 |
| W3 | C3 | T3 |
| W4 | T4 | C4 |

`C1` to `C4` are plain Pax control slots. `T1` to `T4` are Pax plus Easy
bundle slots. Every slot runs all four Medium prompts in one process and one
conversation. Do not reuse M-02 slots as controls. Keep invalid, missing, and
unstarted slots in the denominator. No retries and no replacements.

Proposed cap: `$8`, pending owner approval. With four workers at `$0.89/hr`
and two-hour stops, maximum compute is about `$7.12`. Expected spend is about
`$3` to `$3.50` including setup and validation.

## Qualification and stop rules

Before any counted slot, verify the archive tree, installed source digests,
model-free four-prompt Pax check, model digest, and canonical native library.
Run `satyrn-evals qualify` for the control and treatment cases on every worker.
Run one LPE7 short-prompt validation smoke per case or frontend outside
counted directories. Require mechanical validity, CUDA full offload, complete
cleanup, and no `mktemp`, outside-workspace, or permission-denied trace text.

Stop the block on a configuration mismatch, host identity mismatch, failed
qualification or validation, or risk to the cap. If a slot writes no
`result.json`, keep it in the 8-slot denominator and continue the worker's
fixed order when the host works. Do not move slots to another worker.

## Reporting rule

Report valid passes per scheduled slot and per valid slot for each arm. Report
all-record and valid-only check fractions, false completions, invalid and
missing causes, feature entry and completion counts, and per-feature and total
tokens, turns, tool calls, failed tool calls, compactions, wall time, and
cost. Use `8 * 18` scheduled check positions for the all-record fraction.
No per-prompt workspace snapshots are available. Mark earlier correctness
unknown and do not claim a regression without comparable snapshots.

An exploratory comparison does not declare an Easy-to-Medium winner. Freeze a
measured Easy bundle only after the transfer evidence supports it. If an Easy
component transfers poorly, record the regression and measure any proposed
change to the bundle separately. A final M-02 baseline remains separate.
