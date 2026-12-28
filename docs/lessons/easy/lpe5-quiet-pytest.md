# Quiet pytest output

Configure pytest to emit short, predictable output so test results use less context and fewer tokens.

- **Lesson:** LPE5
- **Status:** measured exploratory screen. No winner.
- **Mechanism:** configuration
- **Easy rule:** no extensions, guards, or workflow hooks
- **Case:** `agentclinic-workshop-01-complaints-board`
  (`b3d9f11260ef`) and
  `agentclinic-workshop-01-complaints-board-lpe5-quiet` (`e8fcd1db48c9`)
- **Model profile:** `satyrn-local/ternary-bonsai-2-9b`, profile SHA-256
  `dbd52e6e4bdad767caa4ed56f5ace629c3f12b6488c13b6ee352fc1ea93957c5`

## Problem

Verbose pytest output and warnings add context, tokens, and compaction pressure without improving the model's decision.

## Eval case

The control arm uses the repaired AgentClinic Phase 2 case
`agentclinic-workshop-01-complaints-board` with case hash
`b3d9f11260efe1b354a1a327a6a46ba4d38b3eacc02b96e77bdb93c12cd76372`. Its
`workspace/pyproject.toml` has no `[tool.pytest.ini_options]` block.

The quiet arm uses a new revision on the Satyrn Evals branch
`experiment/lpe5-quiet-pytest` at commit
`404b0bdde074337878b0f77ff10014a61623bc41`. The case hash is
`e8fcd1db48c9d120f7a2f4b52afa31073413a6feaf2fc00245fd3babea13aa09`.
The quiet revision copies the base case files. The agent-visible difference is
only the `[tool.pytest.ini_options]` block in `workspace/pyproject.toml`. The
`case.yaml` id also changes to match the manifest entry.

Both arms use the same model, Satyrn Agent `0.1.0`, provider `nono` `0.16.0`,
and agent policy. The policy supplies `--no-context-files` and `--no-skills`
and uses `--remediations none`. Both arms include the same base project notes.
The two cases stay local-only in the manifest. The Satyrn Evals harness is
`c6cd700`, and this experiment changes no harness source.

## Evidence

AgentClinic and AI Dev Workshop starter projects use `testpaths = ["tests"]`,
`addopts = "-q --tb=short"`, `verbosity_assertions = 0`, and warning filters
for Starlette and FastAPI. That evidence is in the
[Easy persuasion and configuration harvest](../../research/2026-12-27-easy-persuasion-configuration-harvest.md).

Localpowers exploratory screen at two trials per arm:

- Preregistration:
  [LPE5 quiet pytest preregistration](../../research/2026-12-27-lpe5-quiet-pytest-preregistration.md)
- Results:
  [LPE5 quiet pytest results](../../research/2026-12-27-lpe5-quiet-pytest-results.md)
- Raw evidence root:
  `localpowers-evidence/lpe5-quiet-pytest-n2-2026-12-27` from
  `~/projects/satyrn`, outside Git
- Manifest SHA-256:
  `809e590ccd7103e9e282550807067cf7c63c3de208e067973edee9a7e3355f99`

The first n=3 attempt stopped during trial 1 before the public trial record
existed. The partial run `pydantic-evals-20261228T024746Z-4686ec` has no
`runs/<run>/result.json` file. That attempt and its root are discarded. They do
not count in the sample or the denominator.

## Change

Add `[tool.pytest.ini_options]` with the quiet output settings and warning filters to `pyproject.toml`.

```text
[tool.pytest.ini_options]
testpaths = ["tests"]
addopts = "-q --tb=short"
verbosity_assertions = 0
filterwarnings = [
  "ignore::DeprecationWarning:starlette.*",
  "ignore::DeprecationWarning:fastapi.*",
]
```

## Validation

The counted sample has four trials in a preregistered order. All four trials
were mechanically valid. No trial had a cleanup error.

| Arm | Trials | Valid | Passed | Valid checks | All-trial checks | Turns median | Tokens median | Wall median | Tool errors | Compactions |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| LPE5 control | 2 | 2 | 0 | 18/26 (69.2%) | 18/26 (69.2%) | 71.0 | 39,008.5 | 340.5s | 5 | 5 |
| LPE5 quiet | 2 | 2 | 0 | 16/26 (61.5%) | 16/26 (61.5%) | 48.5 | 16,679.5 | 156.9s | 2 | 1 |

The quiet arm ran fewer test commands and produced fewer test output bytes. The
full-session measure pairs each unique `tool_call_id` across all complete
session snapshots. The preregistered latest-snapshot measure reports only
retained output and undercounts after compaction. Both measures appear in the
results record.

| Arm | Test commands | Test output bytes | Test commands (latest snapshot) | Test output bytes (latest snapshot) |
| --- | ---: | ---: | ---: | ---: |
| LPE5 control | 24 | 75,736 | 10 | 35,521 |
| LPE5 quiet | 10 | 10,010 | 5 | 4,011 |

No guard block, guard replacement, or timeout replacement fired. Both arms
recorded 11 capability registrations per trial. Both arms passed 0 of 2
trials. The quiet arm passed 2 fewer checks in the aggregate.

The arm labels are `LPE5 control` and `LPE5 quiet`. The command hash is
`7b61b651efd7f1e6255429c731aa88c63f3cc89d8303c0a5589d7748b95d0c88` for both
arms. The input hash is
`a435333852720e1d3de3f2b07ac491fdf14e23b9c0e6fa0204e375a8723543dc` for both
arms. The control effective configuration hash is
`59b4f1a0d00a7ba4003a0edf1e902b4e641276844734ca0cd98c1a413d2e1f4e`. The
quiet effective configuration hash is
`7413aa2b9c304de3ecd444cc5087b9f5ba9f4885c792ab5092097fc5dc3a243b`.

The four sanitized entries are in `scorecards/entries/` and on the
[scorecard](../../scorecard.md) page.

## Interpretation

This Easy configuration lesson does not load an extension. The quiet
configuration produced fewer test commands, test output bytes, turns, tokens,
compactions, tool errors, and wall time in this small sample. Both arms passed
0 of 2 trials, and the quiet arm passed fewer checks in the aggregate. The
screen does not support a claim that quiet pytest improves pass rate. It does
not declare a winner.

The sample is two trials per arm on one case, one model profile, and a
configuration with automatic context discovery disabled. It is an exploratory
screen, not a rate. The preregistered latest-snapshot test output measure
undercounts after compaction, so the results record both measures. A repeated
fixed sample is necessary before any rate claim.

### Run it yourself

Use the Satyrn Evals branch `experiment/lpe5-quiet-pytest` at `404b0bd` for the
quiet case revision. Start each trial from a fresh workspace with the profile
files in the raw evidence root.

```bash
uv run --frozen satyrn-evals run \
  --case agentclinic-workshop-01-complaints-board \
  --provider nono --agent satyrn-agent --arm "LPE5 control" \
  --host-profile <host-profile.json> --model-profile <model-profile.json> \
  --run-root <run-root> --runs 1

uv run --frozen satyrn-evals run \
  --case agentclinic-workshop-01-complaints-board-lpe5-quiet \
  --provider nono --agent satyrn-agent --arm "LPE5 quiet" \
  --host-profile <host-profile.json> --model-profile <model-profile.json> \
  --run-root <run-root> --runs 1
```
