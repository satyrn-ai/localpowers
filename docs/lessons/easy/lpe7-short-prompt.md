# Short prompt from the spec

Use a short task line that points to the spec instead of repeating the roadmap in the prompt.

- **Lesson:** LPE7
- **Status:** planned experiment; no Localpowers trial yet
- **Mechanism:** persuasion and configuration
- **Easy rule:** no extensions, guards, or workflow hooks

## Problem

A long prompt duplicates the spec and adds context before the model reads the project.

## Eval case

AgentClinic Phase 2 or home page with a spec file; plain control without extensions.

## Evidence

Mellum Worker Easy uses one-line phase prompts. Its worker prompt v5 is 643 characters against a full profile prompt of about 17k characters; the shorter prompt cut prefill cost in the recipe measurements. Localpowers trial pending.

## Change

Replace the inline multi-phase prompt with one task line and a pointer to the project spec. Compare it with the current prompt on the same spec and case.

## Validation

Compare inline prompt and short spec-pointing prompt. Measure prompt bytes, requests, input tokens, compactions, passes, failed checks, turns, and wall.

## Interpretation

Do not remove acceptance detail from the spec. Test only how the task line refers to it.

### Run it yourself

Run the planned comparison after the preregistration names the case hash,
model profile, and configuration identity. Keep raw evidence outside Git.
