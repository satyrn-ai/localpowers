# Quiet pytest output

Configure pytest to emit short, predictable output so test results use less context and fewer tokens.

- **Lesson:** LPE5
- **Status:** planned experiment; no Localpowers trial yet
- **Mechanism:** configuration
- **Easy rule:** no extensions, guards, or workflow hooks

## Problem

Verbose pytest output and warnings add context, tokens, and compaction pressure without improving the model's decision.

## Eval case

AgentClinic Phase 2 with the project test suite; plain control without extensions.

## Evidence

AgentClinic and AI Dev Workshop starter projects use `testpaths = ["tests"]`, `addopts = "-q --tb=short"`, `verbosity_assertions = 0`, and warning filters for Starlette and FastAPI. Localpowers trial pending.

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

Compare plain project and quiet-pytest project on the same case. Measure test output bytes, input and output tokens, compactions, tool errors, turns, and wall.

## Interpretation

This changes context cost, not the hidden grade. Keep the test command and hidden checks unchanged.

### Run it yourself

Run the planned comparison after the preregistration names the case hash,
model profile, and configuration identity. Keep raw evidence outside Git.
