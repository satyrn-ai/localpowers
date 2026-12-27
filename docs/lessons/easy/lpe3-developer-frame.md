# Developer frame

Prepend a meticulous, spec-driven Python developer role to the system prompt.

- **Lesson:** LPE3
- **Status:** planned experiment; no Localpowers trial yet
- **Mechanism:** persuasion
- **Easy rule:** no extensions, guards, or workflow hooks

## Problem

A model that finds the right layout still ships careless, unchecked mistakes and declares done early.

## Eval case

AgentClinic Phase 2 or the home-page case; plain control without extensions.

## Evidence

Mellum Worker E2: role prompt moved 2/3 to 3/3 at n=3, then n=6 read 4/6. Localpowers trial pending.

## Change

Prepend the role sentence: You are an experienced, meticulous python developer working in a spec driven paradigm.

## Validation

Compare plain control and role arm on the same case. Measure passes, failed checks, turns, output tokens, and wall. Use at least n=3 for a screen and repeat before a rate claim.

## Interpretation

The role changes posture, not knowledge. Mellum showed that n=3 can flatter a role; report the sample size.

### Run it yourself

Run the planned comparison after the preregistration names the case hash,
model profile, and configuration identity. Keep raw evidence outside Git.
