# No-bend project facts

Add plain Do not bullets so the model keeps dependencies, test configuration, and existing tests unchanged.

- **Lesson:** LPE9
- **Status:** planned experiment; no Localpowers trial yet
- **Mechanism:** persuasion and context
- **Easy rule:** no extensions, guards, or workflow hooks

## Problem

The model bends the project by installing packages, adding test configuration files, or weakening tests to get green.

## Eval case

AgentClinic Phase 2; plain control without extensions.

## Evidence

Mellum Worker's learn records detect `bent-project` patterns: added `__init__.py`, `conftest.py`, `pytest.ini`, `setup.cfg`, `pyproject.toml`, `uv.lock`, or `pip`/`uv add` commands. The facts section suggests plain `Do not:` bullets. Localpowers trial pending.

## Change

Add plain `Do not:` project facts for new dependencies, test config files, and weakened tests. Keep the bullet labels exact and plain text.

```text
Do not: install packages or add dependencies
Do not: add __init__.py, conftest.py, pytest.ini, or setup.cfg
Do not: weaken or remove existing tests
```

## Validation

Compare plain control and no-bend facts arm on the same case. Measure package/config writes, changed or removed tests, passes, failed checks, tool errors, and wall.

## Interpretation

This is guidance. A deterministic write fence is a later-tier guard.

### Run it yourself

Run the planned comparison after the preregistration names the case hash,
model profile, and configuration identity. Keep raw evidence outside Git.
