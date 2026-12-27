# Scope fence and in-process checks

State the current phase only and require in-process TestClient checks instead of a live server.

- **Lesson:** LPE8
- **Status:** planned experiment; no Localpowers trial yet
- **Mechanism:** persuasion and context
- **Easy rule:** no extensions, guards, or workflow hooks

## Problem

Future phases and live-server starts pull the model out of scope and waste the trial.

## Eval case

AgentClinic Phase 2 with Phase 1 done and Phases 3 and 4 out of scope; plain control without extensions.

## Evidence

AI Dev Workshop and AgentClinic `AGENTS.md` require `uv run --frozen python -m pytest` and in-process `TestClient(app)` checks with `follow_redirects=False`; they forbid running `uvicorn` or `python app.py`. Localpowers Phase 2 repair removed future phases and the test-writer note. Localpowers trial pending.

## Change

Keep only the current phase in the instruction and roadmap, remove future-phase details and test-writer notes, and state the in-process check rule in `AGENTS.md`.

## Validation

Compare the old scope and a scoped instruction on the same case. Measure out-of-scope routes, server starts, failed checks, passes, turns, and wall.

## Interpretation

This is a guidance lesson, not a server guard. The guard belongs to Medium; measure whether guidance alone avoids the spiral on Easy.

### Run it yourself

Run the planned comparison after the preregistration names the case hash,
model profile, and configuration identity. Keep raw evidence outside Git.
