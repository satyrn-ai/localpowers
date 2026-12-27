# Effective configuration and intervention evidence

- Date: 2026-12-27
- Cycle: LP.5b Effective configuration and intervention evidence
- Status: implemented; no new trial run and no comparative claim

## Purpose

Record the configuration that ran and the interventions that fired. Keep the
arm separate from the agent and model. Keep historical evidence unchanged.

## Changes

Satyrn Evals `3021b39` adds the `--arm` option and the optional `configuration`
block to the public record. The block records `arm`, `command_sha256`,
`inputs_sha256`, `runtime`, and `effective_sha256`. The command digest now
covers the effective command, declared input paths and content hashes, and the
Satyrn Agent model arguments. The input digest covers the declared input paths
and content hashes.

The trace metrics add `timeout_replacements`, `capability_registrations`, and
`capability_ids`. A measured trace with no matching event reports `0` or an
empty list. An absent or corrupt trace reports `missing`. The arm report
summary adds the arm label and effective configuration hash. The record schema
stays version 5, so old records still load with null configuration values.

Satyrn Evals `d92eb36` adds the Phase 2 grader regression fixtures in
`tests/cases/test_agentclinic_phase2_grader.py`. They cover the real known-good
and known-broken baselines, the A1 `d52c72` `__post_init__` timezone variant,
keyword seeds and list appends, module-qualified dataclasses, a plain class,
ISO card dates, `kw_only` rejection, a naive `__post_init__` timestamp, a
source-only timezone name, the A0 v2 `BaseModel` variant, a board that omits
the complaint list, and a two-seed list. The case hash and raw evidence stay
unchanged.

Satyrn Agent `69678b8` emits `configuration_effective`,
`capability_registered`, `guardrail_block`, and `guardrail_replace` events.
The replace event marks `timeout_replace` when the timeout field changes. The
extension uses the ds4-py capability composition seam when it exists and keeps
the fallback for the pinned ds4-py that lacks the seam.

ds4-py `45170e2` adds the runtime-checkable `CapabilityAgentExtension`
protocol and the `compose_capabilities()` hook. `compose_runtime()` passes the
hook to `AgentRuntime`, so the stock and Pax frontends use the same
composition.

Localpowers scorecard schema version 3 adds the configuration, runtime, and
intervention fields. The exporter reads the record arm before the label, and
the renderer groups rows by arm, case hash, effective configuration, agent
version, model, and host profile. The 16 retained entries were exported again
from the same raw roots. They keep their arm labels and report `null` or `n/a`
for the new fields because their raw records predate the configuration block.

## Verification

- ds4-py: 3321 passed, 23 skipped with `HOME` set to a temporary empty
  directory; quality gate and `ty check` passed. The portable suite fails some
  existing tests when the host home directory supplies skill files.
- Satyrn Agent: 800 passed, 35 skipped; quality gate and `ty check` passed.
  The targeted event tests also passed against the local ds4-py seam source.
- Satyrn Evals: 702 passed, 21 skipped, 34 subtests; quality gate and
  `ty check` passed.
- Localpowers: 6 passed; quality gate and strict Zensical build passed.
- Scorecard entries were exported with the Localpowers exporter from the
  retained raw roots `satyrn-agent-workshop-n6-2026-12-27`,
  `satyrn-agent-workshop-phase2-a1-2026-12-27`, and
  `phase2-v2-n2-2026-12-27`. No raw evidence changed.

## Retained configuration identities

- Historical A0 and Historical A1 stay on case hash `1ff76d938010`.
- A0 v2 and A1 v2 stay on case hash `b3d9f11260ef`.
- The scorecard keeps each arm in a separate row. No new arm ran.

## Remaining risk

The Satyrn Agent integration branch keeps the ds4-py pin at public commit
`fb813a8`, so that branch uses the kept composition fallback until the ds4-py
commit is published and the pin is bumped. Both paths emit the same events.

The effective configuration identity covers the settings that the agent
reports. A wrapper that changes behavior without a reported setting still
changes the host profile hash, but it does not change the effective
configuration identity. Record wrapper settings through a declared agent
event when a new wrapper changes behavior.
