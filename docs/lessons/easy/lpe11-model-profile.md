# Model and sampling profile

Pin context window, max tokens, thinking level, sampling, and model identity checks for a trial.

- **Lesson:** LPE11
- **Status:** planned experiment; no Localpowers trial yet
- **Mechanism:** configuration
- **Easy rule:** no extensions, guards, or workflow hooks

## Problem

Unstated model settings cause truncation, runaway thinking, wrong-model runs, or comparisons that cannot be reproduced.

## Eval case

AgentClinic Phase 2; plain control without extensions.

## Evidence

AgentClinic decisions pin thinking level, max tokens, compaction reserve, HTTP idle timeout, stage timeout, and a model check before every prompt. AI Dev Workshop uses a 60K context and high thinking. Mellum's recipe records effective sampling and context settings. Localpowers trial pending.

## Change

Fix one model profile with context window, max tokens, temperature/top-p/top-k, thinking mode, and model identity check. Compare only declared settings and record the effective profile.

## Validation

Compare model profiles on the same case. Measure passes, failed checks, truncation or parse failures, compactions, tokens, turns, and wall.

## Interpretation

Configuration can change quality and budget. Do not mix model-profile changes with prompt changes in one experiment.

### Run it yourself

Run the planned comparison after the preregistration names the case hash,
model profile, and configuration identity. Keep raw evidence outside Git.
