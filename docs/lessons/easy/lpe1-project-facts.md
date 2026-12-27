# Project facts and test command

Add a short project facts section so the model runs the real test command and respects project limits.

- **Lesson:** LPE1
- **Status:** planned experiment; no Localpowers trial yet
- **Mechanism:** persuasion and context
- **Easy rule:** no extensions, guards, or workflow hooks

## Problem

The model runs the wrong test command, installs packages, or starts a server because the project facts are not in front of it.

## Eval case

AgentClinic Phase 2 on the repaired case, or the next fixed Localpowers case; plain control without extensions.

## Evidence

Mellum Worker project facts: 1/12 passed without facts, 9/12 with the `AGENTS.md` section, and 7/12 with fallback only. Median requests fell from 50 to 26. Localpowers trial pending.

## Change

Add a plain `## Project facts` block in `AGENTS.md` with `Test command:`, `Run Python with:`, `Do not: start servers`, `Do not: install packages`, and `Keep existing tests`. Keep it under 600 characters.

```text
## Project facts
- Test command: uv run --frozen python -m pytest tests
- Run Python with: uv run --frozen python
- Do not: start servers
- Do not: install packages or add dependencies
- Keep existing tests.
```

## Validation

Compare plain control and facts arm on the same case hash. Measure passes, failed checks, wrong test commands, requests, turns, tokens, wall, and tool errors.

## Interpretation

This is an Easy persuasion/context lesson. It does not load an extension. Repeat any screen before treating it as a rate.

### Run it yourself

Run the planned comparison after the preregistration names the case hash,
model profile, and configuration identity. Keep raw evidence outside Git.
