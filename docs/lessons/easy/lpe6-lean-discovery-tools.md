# Lean discovery and tools

Turn off automatic skills, context, MCP, code mode, and tool search, and expose only the simple file and shell tools.

- **Lesson:** LPE6
- **Status:** planned experiment; no Localpowers trial yet
- **Mechanism:** configuration
- **Easy rule:** no extensions, guards, or workflow hooks

## Problem

A large prompt and extra discovery make small models read noise, call unexpected tools, and spend context before the task starts.

## Eval case

AgentClinic Phase 2; plain control without extensions.

## Evidence

Mellum Worker replaces the system prompt and disables project/global context, skills, and extensions with seven file tools. AgentClinic's no-extension arm disables MCP, code mode, and tool search, adds `find` and `grep`, and keeps 8,000 recent tokens. Localpowers trial pending.

## Change

Use explicit discovery flags and a small tool allowlist; keep only the tools needed for the case. On Satyrn Agent, use the explicit policy flags; on Pi, keep `--no-extensions --no-skills --no-context-files --no-mcp` and the read, bash, edit, write tools.

```text
Pi: --no-extensions --no-skills --no-prompt-templates --no-themes --no-context-files --no-approve --no-mcp --tools read,bash,edit,write
Satyrn Agent: --no-context-files --no-skills
```

## Validation

Compare default discovery with lean policy on the same case and model. Measure system prompt size, input tokens, tool errors, turns, passes, and wall.

## Interpretation

This is a configuration lesson. Keep the tool list fixed once selected; a policy change is a new configuration identity.

### Run it yourself

Run the planned comparison after the preregistration names the case hash,
model profile, and configuration identity. Keep raw evidence outside Git.
