# M-04 Per-feature acceptance contract implementation plan

- Status: Tasks 1-4 implemented and qualified on Evals `6c5ef59`, Agent
  `63c4078`, and ds4-py `45e4cc2`; acceptance case `b293b194...`; Task 5
  preregistration frozen at `docs/research/2026-12-31-m04-mr1-acceptance-preregistration.md`;
  screen C1/G1 ran on 2026-12-31 and both slots were invalid (C1 timeout,
  G1 compaction history bind fault); second rerun also invalid; final retry-feedback/framework-note repair at
  ds4-py `c22e0a4`; fixed-stack preregistration at
  `docs/research/2026-12-31-m04-mr1-acceptance-fixed-preregistration.md`.
- Date: 2026-12-30
- Spec: [M-04 per-feature acceptance contract design](../specs/2026-12-30-m04-per-feature-acceptance-contract-design.md)
- User documentation: [Feature acceptance contract](../feature-acceptance-contract.md)
- Related: [Medium remedy register](../research/2026-12-30-medium-remedy-register.md)

## Goal

Add ordered public acceptance contracts to ordered prompt-sequence cases so a
Medium Feature-edition gate can reject false completion at each feature
boundary, while keeping the hidden grader separate and the frozen Easy bundle
unchanged.

## Architecture and technical stack

Satyrn Evals owns case declarations, hashing, input digests, arm flags, public
records, and reports. Satyrn Agent owns the sandboxed runtime, prompt-sequence
execution, `RequireVerification`, and `Goal` verifier behavior. Pydantic AI
Harness supplies the existing gate capabilities. Localpowers owns the research
records, preregistration, and scorecard fields. Do not expose hidden grader
files to the agent sandbox.

## Prerequisite before counted work

Repair MR-3: the compaction history bind fault observed in M-03 F2 and F3.
Add a regression test that reproduces the missing bound transcript message and
proves compaction retains the bound transcript. Record the stack change and
run a fresh qualified M-03 control; do not reuse the two invalid M-03 slots.

## Global constraints

- Keep existing single-check `inputs.acceptance` cases and their hashes
  unchanged.
- Keep the frozen Easy bundle, Feature edition case, prompts, grader, and
  baselines unchanged; use a new acceptance case variant with its own hash.
- Keep hidden grader files outside the agent sandbox.
- Keep the gate default-off. Gate flags belong to the arm, not the case.
- Give no gate credit when the event count is zero or the capability is not
  registered.
- Keep invalid, missing, and exhausted outcomes in their recorded
  denominators. Goal exhaustion is a valid failed model outcome; request,
  wall, compaction, cleanup, parser, and grader faults remain invalid when
  mechanical faults.
- Use ASD-STE100 Simplified Technical English for documentation. Run the
  project quality gates and strict site build after each change.
- Do not push or file GitHub issues.

## Review focus

- Can a changed or weakened public acceptance file pass the gate?
- Does prompt index `i` use only acceptance step `i`, with no stale result from
  an earlier prompt?
- Do distinct acceptance file paths, prompt counts, and commands fail closed?
- Does the hidden grader still decide the result, including gate false accepts?
- Are per-feature opportunities, activations, and costs visible in records and
  reports?

## Tasks

### Task 1: Add the Feature acceptance case variant

Interfaces: Satyrn Evals `cases/` and `cases/manifest.json`.

- Copy `agentclinic-medium-r2-feature-easy` to a new local-only case with
  four public acceptance files under `workspace/acceptance/` and the ordered
  declaration.
- Keep prompts, grader, baselines, license, provenance, and `uv.lock`
  byte-identical to the Feature edition. Add only the public acceptance files
  and declaration.
- Test known-good and known-broken baselines and qualification.

Verification: case loader tests, `satyrn-evals qualify --case
agentclinic-medium-r2-feature-easy-acceptance`, quality gate, strict build.

### Task 2: Extend case loading and hashing for ordered acceptance

Interfaces: Satyrn Evals case model, loader, manifest/content hash, input
digest.

- Add ordered `acceptance_steps` validation, mutual exclusion with
  `acceptance`, count equality with prompts, path rules, command rules, and
  hashing.
- Keep existing cases without the declaration byte-identical.
- Add loader tests for valid, missing, wrong-count, escaping, duplicate, and
  both-declaration cases.

Verification: case/model/loader tests, manifest hash verification.

### Task 3: Pass ordered contracts from Evals to Satyrn Agent

Interfaces: Satyrn Evals CLI/run request; Satyrn Agent prompt-sequence runner
and acceptance gate.

- Write and hash the ordered acceptance manifest outside the agent workspace.
- Add an explicit manifest option and digest to Satyrn Agent; keep existing
  single-acceptance flags unchanged.
- Apply only step `i` at prompt `i`, reset step evidence, and preserve the
  current stop-on-first-nonzero sequence behavior.
- Add scripted-model tests for accept, reject, retry exhaustion, digest
  tamper, wrong step, and stale-result isolation.

Verification: Satyrn Agent and Satyrn Evals tests, model-free checks, local
integration quality gate.

### Task 4: Record per-feature gate evidence

Interfaces: Satyrn Evals trace mapping, public record, metrics, report,
scorecard.

- Add prompt index to acceptance events and per-feature event counts.
- Record configuration and input digests for the ordered contract.
- Keep existing aggregate event fields compatible.
- Add tests for zero-action no-credit, gate false accepts, and invalid causes.

Verification: Satyrn Evals record/report tests, scorecard tests.

### Task 5: Qualify and preregister the M-04 comparison

Interfaces: Localpowers research records and Satyrn Evals case qualification.

- Qualify the acceptance case variant with the repaired stack and fresh M-03
  control.
- Write and freeze a preregistration with matched plain Pax control and gate
  arms on the same case, fixed sample, cap, GPU, region, image, and shutdown
  owner.
- Run no paid slot before the preregistration is frozen.

Verification: qualification pass, preregistration committed before slot 1.

### Task 6: Run and record the M-04 comparison

- Run the fixed schedule on fresh qualified cgroup-v2 workers.
- Retrieve evidence, terminate all pods, report fixed and valid-only passes,
  false completions, gate false accepts, per-feature activations, and costs.
- Update the roadmap and results. Declare no winner beyond the preregistered
  rule.
