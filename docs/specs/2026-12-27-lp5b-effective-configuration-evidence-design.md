# LP.5b Effective configuration and intervention evidence design

- Status: implemented
- Date: 2026-12-27
- Cycle: LP.5b Effective configuration and intervention evidence

## Purpose

Make a public trial record show the configuration that ran and the
interventions that fired. Keep the experiment arm separate from the agent and
the model. Keep historical evidence unchanged.

## Configuration identity

A trial configuration has these parts:

- `arm`: the explicit experiment arm label from `satyrn-evals run --arm`.
- `agent` metadata: name, version, model, and reasoning.
- Model settings: served model id, weights digest, context window, output
  limit, seed, temperature, and top-p.
- `command_sha256`: the digest of the effective agent command, its declared
  input paths and content hashes, and the model arguments that the harness
  adds for Satyrn Agent.
- `inputs_sha256`: the digest of the declared extension and skill paths and
  their content hashes.
- `runtime`: the effective settings that the agent reports at runtime. For
  Satyrn Agent these are the remediation arm, context-file policy, skill
  policy, explicit skill paths, and explicit extension paths.
- Registered capabilities: the capability identifiers from the agent runtime
  event log.

`effective_sha256` is the SHA-256 digest of the canonical JSON of these parts.
Do not include host paths or the host profile hash in `effective_sha256`.

If a runtime event is absent, the record states `runtime: null` and does not
claim those settings. Old records stay valid with an empty configuration
block.

## Satyrn Evals public record

The record keeps schema version 5. It adds an optional `configuration` block:

```json
{
  "configuration": {
    "arm": "A1 v2",
    "command_sha256": "<64 hex digits or null>",
    "inputs_sha256": "<64 hex digits or null>",
    "runtime": {
      "remediations": "minimum",
      "context_files": false,
      "skills": false,
      "skill_paths": [],
      "extension_paths": []
    },
    "effective_sha256": "<64 hex digits or null>"
  }
}
```

The trace metrics add these fields:

- `timeout_replacements`: count of guard changes that replaced a shell
  timeout.
- `capability_registrations`: count of registered capability events.
- `capability_ids`: ordered identifiers of the registered capabilities.

A measured trace with no matching event reports `0` or an empty list. An
absent or corrupt trace reports `missing`.

`satyrn-evals report` groups records by the new configuration block and the
existing model, agent, and host fields. It reports the arm and effective
configuration hash on each arm summary.

## Agent events

Satyrn Agent emits these session events:

- `configuration_effective`: one event after composition with the remediation
  mode, context and skill booleans, and explicit relative paths.
- `capability_registered`: one event for each registered capability with its
  identifier, type, and hosted flag.
- `guardrail_block`: one event with the guardrail id, tool, and reason.
- `guardrail_replace`: one event with the guardrail id, tool, changed fields,
  and `intervention`. The value is `timeout_replace` when the changed field is
  `timeout`.

Satyrn Evals maps these events into the public trace and `result.json`.

## Composition seam

ds4-py adds a runtime-checkable `CapabilityAgentExtension` protocol. An
extension that implements `compose_capabilities(model, project_dir,
components)` receives the default `AgentComponents` and returns the composed
components. `compose_runtime()` passes the hook into `AgentRuntime`, so both
the stock frontend and the Pax frontend use it.

Satyrn Agent keeps a fallback composition path for a pinned ds4-py that lacks
the seam. The fallback has the same behavior and the same events. Bump the
Satyrn Agent ds4-py pin after the ds4-py commit is published.

## Localpowers scorecard

Scorecard schema version 3 adds these fields to each entry:

- `arm`: read from `configuration.arm` when present, else the `--arm` label.
- `effective_configuration_sha256`
- `command_sha256`
- `inputs_sha256`
- `runtime_remediations`, `runtime_context_files`, `runtime_skills`
- `capability_registrations`
- `capability_ids`
- `timeout_replacements`

The summary table adds the effective configuration hash and timeout
replacements. Group rows by arm, case, case hash, effective configuration
hash, agent version, model, and host profile. Historical entries keep `null`
for the new fields and stay separate.

## Acceptance

- A Satyrn Evals trial with `--arm` writes the configuration block and
  `effective_sha256`.
- Two runs with the same harness command but different runtime settings get
  different `effective_sha256` values.
- Input content changes change `command_sha256` and `inputs_sha256`.
- Satyrn Agent emits configuration, capability, guard block, and timeout
  replacement events. Satyrn Evals maps them into public metrics.
- A measured trace reports `0` for an absent intervention and `missing` for an
  absent trace.
- Scorecard entries and summary rows separate historical and v2 arms and show
  the new configuration and intervention fields.
- The Localpowers strict site build, unit tests, quality gate, Satyrn Evals
  suite, Satyrn Agent suite, and ds4-py suite pass.
- No comparative winner claim appears in any record.

## Non-goals

- A new preregistration or new trial run.
- Changes to the Phase 2 case hash or retained raw evidence.
- A new evaluation arm.
- Capability discovery from untrusted workspace paths.
