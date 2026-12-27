# Verify the whole spec

Require the model to account for every spec requirement and run the project tests before finishing.

- **Lesson:** LPE4
- **Status:** planned experiment; no Localpowers trial yet
- **Mechanism:** persuasion
- **Easy rule:** no extensions, guards, or workflow hooks

## Problem

The model finishes while a requirement is unimplemented or untested because it checks only the one thing it thought to test.

## Eval case

AgentClinic Phase 2 or the home-page case with explicit acceptance bullets; plain control without extensions.

## Evidence

Mellum Worker E3: appended line moved 5/6 to 6/6. Mellum worker prompt v5 completion rule moved rung 5 from 0/3 to 3/3. Localpowers trial pending.

## Change

Append a line that requires every spec requirement to be present and the project tests to run before completion. Add the worker rule: the task is complete only when the test command exits 0; on failure, read the output, change the code, and run again.

## Validation

Compare plain control and verification-line arm on the same case and test command. Measure passes, failed checks, test command runs, turns, tokens, and wall.

## Interpretation

This is guidance, not an acceptance gate. A stronger deterministic gate belongs in a later tier.

### Run it yourself

Run the planned comparison after the preregistration names the case hash,
model profile, and configuration identity. Keep raw evidence outside Git.
