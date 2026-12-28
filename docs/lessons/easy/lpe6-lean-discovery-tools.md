# Lean discovery and tools

Turn off automatic skills, context, MCP, code mode, and tool search, and expose only the simple file and shell tools.

- **Lesson:** LPE6
- **Status:** measured exploratory screen. No winner.
- **Mechanism:** configuration
- **Easy rule:** no extensions, guards, or workflow hooks
- **Case:** `agentclinic-workshop-01-complaints-board` (`b3d9f11260ef`) in
  both arms
- **Model profile:** `satyrn-local/ternary-bonsai-2-9b`, profile SHA-256
  `dbd52e6e4bdad767caa4ed56f5ace629c3f12b6488c13b6ee352fc1ea93957c5`

## Problem

A large prompt and extra discovery make small models read noise, call unexpected tools, and spend context before the task starts.

## Eval case

Both arms run the repaired AgentClinic Phase 2 case
`agentclinic-workshop-01-complaints-board` with case hash
`b3d9f11260efe1b354a1a327a6a46ba4d38b3eacc02b96e77bdb93c12cd76372`. The
experiment runs four fresh control trials and four fresh lean trials. It does
not reuse the LPE9 control records. The lean configuration variant uses an
explicit Satyrn Agent tool allowlist on the same case content.

The support change is on Satyrn Agent `0fe5112` and Satyrn Evals `1c37de8`.
The experiment branch `experiment/lpe6-lean-discovery-tools` points at the
Satyrn Evals harness commit
`1c37de8c9049a1d2e02307cd96aec30aa66e3606` and has no case commit.

Both arms use the model, Satyrn Agent `0.1.0`, provider `nono` `0.16.0`,
and A0 v2 discovery policy. The policy supplies `--no-context-files`,
`--no-skills`, and `--remediations none`. The lean arm adds
`--tool-allowlist read_file,write_file,edit_file,run_command`. The experiment
does not stack LPE1, LPE2, LPE3, LPE4, LPE5, LPE7, LPE8, LPE9, or any other
lesson. No extension, guard, acceptance gate, or workflow hook is loaded.
Stock Satyrn Agent has no MCP, code mode, or tool search capability in this
stack. Pi keeps its fixed flags and tool list but is not run in this trial.

## Evidence

Mellum Worker replaces the system prompt and disables project/global context,
skills, and extensions with seven file tools. AgentClinic's no-extension arm
disables MCP, code mode, and tool search, adds `find` and `grep`, and keeps
8,000 recent tokens. That source evidence is in the
[Easy persuasion and configuration harvest](../../research/2026-12-27-easy-persuasion-configuration-harvest.md).

Localpowers exploratory screen at four fresh trials per arm:

- Preregistration:
  [LPE6 lean discovery and tools preregistration](../../research/2026-12-28-lpe6-lean-discovery-tools-preregistration.md)
- Results:
  [LPE6 lean discovery and tools results](../../research/2026-12-28-lpe6-lean-discovery-tools-results.md)
- Fresh raw evidence root:
  `localpowers-evidence/lpe6-lean-discovery-tools-n4-2026-12-28` from
  `~/projects/satyrn`, outside Git
- Fresh manifest SHA-256:
  `0b206f45bffaca2d5f1c13ba762faa1c108e888de9f2dec09dd5b00f4612f48c`

The control command digest is
`7b61b651efd7f1e6255429c731aa88c63f3cc89d8303c0a5589d7748b95d0c88`. The lean
command digest is
`ff539d1cbda3456396af5f587bf87413a2e1d1b10a919c91c294b40e8d9175b2`. Both arms
have input digest
`a435333852720e1d3de3f2b07ac491fdf14e23b9c0e6fa0204e375a8723543dc`. The arm
labels are `LPE6 control` and `LPE6 lean`.

## Change

Use explicit discovery flags and a small tool allowlist; keep only the tools
needed for the case. On Satyrn Agent, keep `--no-context-files --no-skills`
and add `--tool-allowlist read_file,write_file,edit_file,run_command`. On Pi,
keep `--no-extensions --no-skills --no-context-files --no-mcp` and the read,
bash, edit, write tools. The tool list stays fixed once selected.

```text
Pi: --no-extensions --no-skills --no-prompt-templates --no-themes --no-context-files --no-approve --no-mcp --tools read,bash,edit,write
Satyrn Agent: --no-context-files --no-skills --tool-allowlist read_file,write_file,edit_file,run_command
```

The new allowlist option is explicit and default-off. Existing arms keep their
command, runtime event payload, and effective configuration identity.

## Validation

The counted sample has eight fresh trials, four per arm, in a preregistered
order. All eight trials were mechanically valid and completed with no error
block and complete cleanup. No guard block, guard replacement, or timeout
replacement fired. All lean trials recorded the four-tool allowlist and the
`tool_allowlist` capability. The control trials had 11 capability
registrations and the lean trials had 12.

| Arm | System instructions bytes | First input tokens | Trials | Valid | Passed | Valid checks | Turns median | Tokens in median | Tokens median | Wall median | Tool errors | Capabilities |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| LPE6 control | 2,048 | 714 | 4 | 4 | 1 | 42/52 (80.8%) | 47.5 | 12,266.0 | 21,027.0 | 163.4s | 11 | 11 |
| LPE6 lean | 2,048 | 714 | 4 | 4 | 1 | 41/52 (78.8%) | 49.0 | 11,446.0 | 18,290.0 | 175.4s | 10 | 12 |

Both arms passed 1 of 4 trials. The lean arm passed one fewer check in the
aggregate and had lower median input, output, and total tokens and one fewer
tool error. The control arm had lower median turns and wall time. Each arm
created one out-of-layout file.

The model tried the hidden `list_directory` tool in three of four lean trials.
Each attempt returned an unknown-tool retry and did not execute. The control
arm used extra default tools, including `file_info`, `find_files`,
`list_files`, and `search_files`, in trial 8. The default system instructions
still name hidden tools such as `search_files` and `start_command`.

## Interpretation

This is a configuration lesson. The pass-rate signal is null. The lean arm
exposed only four tools as configured, but the screen shows no clear benefit
for pass rate or check rate. Automatic discovery stayed disabled in both arms,
so this screen measures the tool allowlist, not a default-discovery control.
The model's hidden-tool attempts and the unchanged instruction text limit the
configuration. A later combined Easy collection must watch whether an
allowlist paired with matching instructions reduces hidden-tool attempts and
tokens without increasing wall time, and whether the recurring template
context and model contract failures remain the main blocker.

The sample is four trials per arm on one case and one model profile. The screen
is not a rate estimate and does not declare a winner.

### Run it yourself

Use the Satyrn Evals integration commit `1c37de8` and Satyrn Agent
`0fe5112`. Start each trial from a fresh workspace with the profile files in
the raw evidence root. Run both arms in the same experiment. Do not reuse the
LPE9 control records.

```bash
uv run --frozen satyrn-evals run \
  --case agentclinic-workshop-01-complaints-board \
  --provider nono --agent satyrn-agent --arm "LPE6 control" \
  --host-profile <host-profile.json> --model-profile <model-profile.json> \
  --run-root <run-root> --runs 1

uv run --frozen satyrn-evals run \
  --case agentclinic-workshop-01-complaints-board \
  --provider nono --agent satyrn-agent --arm "LPE6 lean" \
  --tool-allowlist read_file,write_file,edit_file,run_command \
  --host-profile <host-profile.json> --model-profile <model-profile.json> \
  --run-root <run-root> --runs 1
```
