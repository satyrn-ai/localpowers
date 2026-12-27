# 2026-12-27 - Record effective configuration and interventions

## Decision

Satyrn Evals public trial records and Localpowers scorecard entries record the
arm label, the effective configuration identity, the effective command digest,
the input content digest, the runtime configuration, capability registration,
and the guard and timeout interventions.

The effective configuration identity is a SHA-256 digest of the declared arm,
agent and model settings, effective command and input identity, runtime
settings that the agent reports, and registered capabilities. Separate
configurations by that identity. Do not separate them by the host profile hash
alone.

Historical trial records keep no configuration block and report the new
intervention metrics as `null` or `missing`. Do not rewrite retained records.

## Context and rationale

The A1 v2 arm used a wrapper executable in the host profile. The wrapper added
`--remediations minimum` outside the harness command. The A0 v2 and A1 v2
records had the same `command_sha256` and differed only by host profile hash.
A reader could not tell from the public record which configuration ran or
which interventions were active.

Satyrn Agent now reports its effective runtime settings and registered
capabilities in the session event log. Satyrn Evals maps those events into the
public record and trace metrics. A supported composition seam in ds4-py lets
Satyrn Agent apply inputs and capability policy without a process-global
hook.

Related records: [LP.5b design](../specs/2026-12-27-lp5b-effective-configuration-evidence-design.md),
[LP.3b review](../research/2026-12-27-learning-center-consolidated-review.md),
Satyrn Evals `#98`, `#103`, `#114`, `#116`, and ds4-py `#95`.

### Options considered

- Record the arm as a Localpowers label only: rejected because the Satyrn
  Evals public record cannot separate two configurations with the same command
  digest.
- Hash the host profile only: rejected because the host profile holds paths
  and changes with host setup, and it does not name the active behavior.
- Record the arm, effective command and input digests, runtime settings, and
  registered capabilities: chosen because the record shows what ran and keeps
  the identity stable across hosts.

## Impact and next steps

- Satyrn Evals adds the optional `configuration` block to the public record
  and keeps schema version 5 for historical compatibility.
- Satyrn Evals adds the `--arm` option, the effective command and input
  digests, and the timeout, capability, and intervention metrics.
- Satyrn Agent emits `configuration_effective` and `capability_registered`
  events and marks timeout replacements.
- ds4-py adds a `CapabilityAgentExtension` composition hook.
- Localpowers scorecard schema version 3 records and groups by arm and
  effective configuration identity.
- The Historical A0/A1 and A0 v2/A1 v2 rows stay separate. This change makes
  no comparative claim.
- Replace this decision through a new ADR that supersedes it.
