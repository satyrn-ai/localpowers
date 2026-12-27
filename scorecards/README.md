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

`--arm` is required. Each entry records the arm, case hash, agent version, and
host profile hash. The renderer groups summary rows by all of them and shows
separate valid-only and all-trial check rates.

Each entry keeps the failure, quality, and budget fields:

- failure: status, mechanical status, failed checks, error stage;
- quality: checks passed/total, tool errors, out-of-layout model files;
- budget: wall time, turns, tool calls, tokens, compactions.

A missing metric is `null`, not `0`. Invalid trials are kept. The exporter does
not copy raw artifacts or absolute host paths.
