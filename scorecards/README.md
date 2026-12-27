# Scorecard entries

The scorecard entries hold one small, sanitized JSON record per trial. They are
the source for the public scorecard page, which is planned for LP.8b. Raw
evidence, prompts, logs, and workspaces stay in the local evidence store.

Store each entry at:

```text
scorecards/entries/<run-id>.json
```

Export entries from a Satyrn Evals run root with:

```bash
uv run --frozen python -m localpowers.scorecard export \
  --run-root <run-root> \
  --output-dir scorecards/entries \
  --arm "<arm label>" \
  --case <case-id> \
  --host-profile-sha256 <hash>
```

`--arm` is required. The record configuration arm takes precedence over the
`--arm` label for new records. Each entry records the arm, case hash,
effective configuration hash, command hash, input content hash, runtime
settings, agent version, host profile hash, capability registration, and
intervention counts. The renderer groups summary rows by arm, case hash,
effective configuration hash, agent version, model, and host profile. Each
summary row shows separate valid-only and all-trial check rates.

Each entry keeps the failure, quality, budget, configuration, and intervention
fields:

- failure: status, mechanical status, failed checks, error stage;
- quality: checks passed/total, tool errors, out-of-layout model files;
- budget: wall time, turns, tool calls, tokens, compactions;
- configuration: arm, effective configuration hash, command hash, input
  content hash, runtime remediation and discovery settings;
- intervention: guard blocks, guard replacements, timeout replacements,
  capability registrations, and capability ids.

A missing metric is `null`, not `0`. Old entries that predate the configuration
block keep `null` for those fields. Invalid trials are kept. The exporter does
not copy raw artifacts or absolute host paths.
