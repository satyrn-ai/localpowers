# Completion follow-up prompts

Send a capped Continue prompt after an empty reply or a refused finish so the model can complete the work.

- **Lesson:** LPE12
- **Status:** planned experiment; no Localpowers trial yet
- **Mechanism:** persuasion and harness configuration
- **Easy rule:** no extensions, guards, or workflow hooks

## Problem

A run stops with an empty reply or a refused finish while a small fix remains.

## Eval case

AgentClinic Phase 2; plain control without extensions.

## Evidence

AgentClinic decisions skip questions once, send `Continue.` up to three times after an empty reply, and send one `Continue.` after a refused finish. The rule comes from the workshop README. Localpowers trial pending.

## Change

Add a fixed follow-up rule to the runner: one skip of questions, up to three `Continue.` prompts after an empty reply, and one after a refused finish. Keep the cap in the configuration identity.

```text
Empty reply: Continue. (at most 3)
Refused finish: Continue. (at most 1)
Question: skip once
```

## Validation

Compare no follow-up and capped follow-up. Measure passes, empty turns, refused finishes, follow-up count, turns, tokens, and wall.

## Interpretation

This is harness guidance, not an extension. Report follow-up counts with passes so the reader sees whether the mechanism fired.

### Run it yourself

Run the planned comparison after the preregistration names the case hash,
model profile, and configuration identity. Keep raw evidence outside Git.
