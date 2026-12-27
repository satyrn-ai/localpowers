# Recent-context compaction

Set Pi's recent-context compaction window to 8,000 tokens and compare it with the default.

- **Lesson:** LPE10
- **Status:** planned experiment; no Localpowers trial yet
- **Mechanism:** configuration
- **Easy rule:** no extensions, guards, or workflow hooks

## Problem

Compaction keeps too little recent context, or compacts too early, and the model loses the working state or spends turns recovering.

## Eval case

AgentClinic Phase 2 or the home-page case with a long enough session to compact; plain control without extensions.

## Evidence

AI Dev Workshop and AgentClinic Pi settings use `compaction.keepRecentTokens = 8000`. AgentClinic notes Bonsai needs a larger reserve and 32,768 recent tokens; its long thinking replies otherwise compact too soon. Localpowers trial pending.

## Change

Set `keepRecentTokens` to 8,000 in the Pi settings for one arm and compare with the default on the same model and case.

```text
{
  "compaction": {
    "keepRecentTokens": 8000
  }
}
```

## Validation

Compare compaction settings. Measure compactions, turns, tokens, passes, failed checks, wall, and any loss of task requirements after compaction.

## Interpretation

This is a configuration experiment. Record the model and context window with the setting; a compaction value may not transfer across model families.

### Run it yourself

Run the planned comparison after the preregistration names the case hash,
model profile, and configuration identity. Keep raw evidence outside Git.
