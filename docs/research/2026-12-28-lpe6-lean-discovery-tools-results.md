# LPE6 lean discovery and tools results

- Date: 2026-12-28
- Lesson: [LPE6 Lean discovery and tools](../lessons/easy/lpe6-lean-discovery-tools.md)
- Preregistration:
  [LPE6 lean discovery and tools preregistration](2026-12-28-lpe6-lean-discovery-tools-preregistration.md)
- Status: exploratory screen completed. No winner declaration.
- Case: `agentclinic-workshop-01-complaints-board`, hash
  `b3d9f11260efe1b354a1a327a6a46ba4d38b3eacc02b96e77bdb93c12cd76372`
  for both arms
- Fresh raw root:
  `localpowers-evidence/lpe6-lean-discovery-tools-n4-2026-12-28` from
  `~/projects/satyrn`
- Manifest:
  `localpowers-evidence/lpe6-lean-discovery-tools-n4-2026-12-28.manifest.jsonl`,
  SHA-256
  `0b206f45bffaca2d5f1c13ba762faa1c108e888de9f2dec09dd5b00f4612f48c`,
  24,124 files

The counted sample has four fresh control trials and four fresh lean trials.
The experiment does not reuse the LPE9 control records. Both arms completed the
fixed order. All eight trials were mechanically valid.

## Configuration identities

Both arms used the base case and the Phase 2 A0 v2 discovery policy:
`--no-context-files`, `--no-skills`, and `--remediations none`. The case
content does not change, so the case hash is the same in both arms. The lean
arm adds `--tool-allowlist read_file,write_file,edit_file,run_command`. The
command digest and effective configuration hash are different for the two
arms. The input digest matches because the case inputs do not change. The arm
labels are `LPE6 control` and `LPE6 lean`.

The support change is in Satyrn Agent `0fe5112` and Satyrn Evals `1c37de8`.
Satyrn Evals accepts `satyrn-evals run --tool-allowlist NAMES` for Satyrn Agent
only. Pi keeps its fixed `read`, `bash`, `edit`, and `write` tool list and
rejects the option. The default command and runtime event for existing arms do
not change. The experiment branch
`experiment/lpe6-lean-discovery-tools` points at
`1c37de8c9049a1d2e02307cd96aec30aa66e3606` and has no case commit.

| Item | Value |
| --- | --- |
| Model | `satyrn-local/ternary-bonsai-2-9b` |
| Model profile SHA-256 | `dbd52e6e4bdad767caa4ed56f5ace629c3f12b6488c13b6ee352fc1ea93957c5` |
| Host profile SHA-256 | `656b661bdcc38ecd35f992c421f525441600128b733ea1da933ebca4bde0345a` |
| Satyrn Evals harness | `1c37de8c9049a1d2e02307cd96aec30aa66e3606` |
| Satyrn Agent | `0fe511231dea4fca0afc0ee3481b76292b2f211a` |
| ds4-py | `45170e2523988d61b88c4677aa1aea5a7a21c702` |
| Control command SHA-256 | `7b61b651efd7f1e6255429c731aa88c63f3cc89d8303c0a5589d7748b95d0c88` |
| Lean command SHA-256 | `ff539d1cbda3456396af5f587bf87413a2e1d1b10a919c91c294b40e8d9175b2` |
| Inputs SHA-256 | `a435333852720e1d3de3f2b07ac491fdf14e23b9c0e6fa0204e375a8723543dc` |
| Control effective SHA-256 | `c57e85ceedec4e858a876b6b52edfb313b0a6ac168ecdb6a2a87b32f5240e70d` |
| Lean effective SHA-256 | `309a42305a06410f4c7dad826eba6690158c313687cff1c140a8ebdd48989049` |

## Lean arm verification

The model-free command check and all four lean trials confirmed the policy:

- Each lean `agent-config.json` records `tool_allowlist` as
  `["read_file", "write_file", "edit_file", "run_command"]`. The control
  `agent-config.json` has no `tool_allowlist` field.
- Each lean `configuration_effective` event records
  `context_files: false`, `skills: false`, and
  `tool_allowlist: ["read_file", "write_file", "edit_file", "run_command"]`.
  Each control event records `context_files: false` and `skills: false` with no
  `tool_allowlist` field.
- Each lean trial registers the `ToolAllowlist` capability with capability id
  `tool_allowlist` and has 12 capability registrations. Each control trial has
  11 capability registrations and no `tool_allowlist` capability.
- The lean arm received only the four allowed Satyrn Agent tools. Three of the
  four lean trials tried the hidden `list_directory` tool. Each attempt
  returned an unknown-tool retry and did not execute. The control arm used the
  default tool set, including `file_info`, `find_files`, `list_files`, and
  `search_files` in trial 8.
- Stock Satyrn Agent has no MCP, code mode, or tool search capability in this
  stack. No extension, guard, acceptance gate, or workflow hook was loaded.
- The system instruction text is 2,048 bytes in all eight trials. The default
  coding instructions still mention hidden native tools such as `search_files`
  and `start_command`. The allowlist changes the exposed tools, not that text.
- The first model request reports 714 input tokens in all eight trials. The
  record has total input tokens for the trial; the first-request value is a
  separate measure from the saved `model_usage` event.

## Fixed sample

The eight trials ran in the preregistered order. Tool calls count the
`FunctionToolResultEvent` results in the agent trace, including retried hidden
tool attempts. All trials are 2,640-byte instruction matches.

| Order | Arm | Run | Outcome | Mechanical | Checks | Turns | Tool calls | Tool errors | Tokens in | Tokens out | Tokens | Compactions | Wall |
| ---: | --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | LPE6 control | `pydantic-evals-20261228T122045Z-92dad6` | failed | valid | 11/13 | 59 | 58 | 3 | 11,724 | 8,572 | 20,296 | 1 | 169.4s |
| 2 | LPE6 lean | `pydantic-evals-20261228T122335Z-386789` | failed | valid | 6/13 | 75 | 74 | 5 | 11,844 | 10,347 | 22,191 | 1 | 227.7s |
| 3 | LPE6 lean | `pydantic-evals-20261228T122724Z-d89370` | passed | valid | 13/13 | 49 | 47 | 2 | 12,604 | 6,475 | 19,079 | 1 | 164.6s |
| 4 | LPE6 control | `pydantic-evals-20261228T123010Z-746fd2` | failed | valid | 9/13 | 46 | 45 | 2 | 17,107 | 5,345 | 22,452 | 1 | 157.4s |
| 5 | LPE6 control | `pydantic-evals-20261228T123249Z-dbb0e1` | passed | valid | 13/13 | 49 | 48 | 3 | 12,808 | 8,950 | 21,758 | 1 | 198.0s |
| 6 | LPE6 lean | `pydantic-evals-20261228T123608Z-8b0a9f` | failed | valid | 11/13 | 49 | 48 | 2 | 11,048 | 6,453 | 17,501 | 1 | 186.1s |
| 7 | LPE6 lean | `pydantic-evals-20261228T123916Z-571785` | failed | valid | 11/13 | 26 | 24 | 1 | 6,392 | 2,848 | 9,240 | 0 | 76.6s |
| 8 | LPE6 control | `pydantic-evals-20261228T124034Z-65ba2f` | failed | valid | 9/13 | 35 | 34 | 3 | 6,223 | 4,048 | 10,271 | 0 | 95.8s |

## Arm summary

| Arm | System instructions bytes | First input tokens | Trials | Valid | Invalid | Passed | Valid checks | All-trial checks | Turns median | Tool calls median | Input tokens median | Output tokens median | Tokens median | Wall median | Tool errors | Compactions | Capability registrations |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| LPE6 control | 2,048 | 714 | 4 | 4 | 0 | 1 | 42/52 (80.8%) | 42/52 (80.8%) | 47.5 | 46.5 | 12,266.0 | 6,958.5 | 21,027.0 | 163.4s | 11 | 3 | 11 |
| LPE6 lean | 2,048 | 714 | 4 | 4 | 0 | 1 | 41/52 (78.8%) | 41/52 (78.8%) | 49.0 | 47.5 | 11,446.0 | 6,464.0 | 18,290.0 | 175.4s | 10 | 3 | 12 |

Both arms passed 1 of 4 trials. The control arm passed one more check in the
aggregate. The lean arm had lower median input, output, and total tokens, and
one fewer tool error. The control arm had lower median turns and wall time.
The medians include all four trials in each arm. No guard block, guard
replacement, or timeout replacement fired. Each arm created one out-of-layout
file: `check_complaints.py` in control trial 1 and `verify.py` in lean trial 6.

## Failure patterns

Trial 5 (control) and trial 3 (lean) passed all 13 checks. The other six
trials failed these checks:

- Trial 1 (control, 11/13): the model made a plain `Complaint` class with the
  module list `complaints`. The `/complaints` route did not pass the list to
  the template, so the two card checks failed.
- Trial 2 (lean, 6/13): the model used a Pydantic `BaseModel` with
  `model_validate`, named the list `complaints`, and made the template read
  `models.complaints` while the route passed no list. The positional,
  timezone, heading, shared-layout, HTTP 200, and card checks failed.
- Trial 4 (control, 9/13): the model made a plain class and named the module
  list `_complaints`, then imported it as `COMPLAINTS`. The template expected
  `complaints`. The card, list-count, and scope-creep-seed checks failed.
- Trial 6 (lean, 11/13): the model made a plain class with timezone-aware
  timestamps and the module list `complaints`, but the route passed no list to
  the template. The two card checks failed.
- Trial 7 (lean, 11/13): the model made a plain class and the module list
  `complaints`, but the route passed no list to the template. The two card
  checks failed.
- Trial 8 (control, 9/13): the model made a plain class and named the module
  list `_complaints`, then passed no list to the template. The card,
  list-count, and scope-creep-seed checks failed. This trial used the extra
  default tools `file_info`, `find_files`, `list_files`, and `search_files`.

The model still failed template context wiring in five of the eight trials,
the module list name in two control trials, and the Phase 2 model contract in
lean trial 2. The pass trials passed the list to the template.

## Harness findings

No harness problem occurred in the counted trials. All eight trials completed
with no error block and complete sandbox cleanup. All eight instructions match
the base case instruction. No guard block, guard replacement, or timeout
replacement fired. The new allowlist option reached all four lean commands,
`agent-config.json`, runtime events, capability lists, and public records as
specified. The hidden `list_directory` attempts in the lean arm are model
behavior: each returned an unknown-tool retry from the fixed allowlist and did
not execute.

## Limits

The sample is four trials per arm on one case and one model profile. The result
is an exploratory screen, not a rate estimate. The screen does not declare a
winner.

Both arms already use the A0 v2 discovery policy with automatic skills and
context files disabled. The single factor in this experiment is the Satyrn
Agent tool allowlist, not a change from default discovery to lean discovery.
Stock Satyrn Agent has no MCP, code mode, or tool search capability. Pi keeps
its fixed flags and tool list, but this experiment does not run Pi. The
experiment does not stack another Easy lesson. No extension, guard, acceptance
gate, or workflow hook is loaded.

The system instruction text is the same default Satyrn Agent text in both
arms. It still names hidden tools such as `search_files` and `start_command`.
The first-request input token measure is the same in both arms. The total
trial input and total tokens differ more than the first request measure. The
record still has no separate model request count.

The local host supplied the model, so the cloud cost is zero. The eight trials
took 1,275.7 seconds of trial wall time in total. The runner elapsed time was
about 1,287 seconds.

## Integration and records

- The four fresh control entries are in `scorecards/entries/` with arm label
  `LPE6 control` and run ids `pydantic-evals-20261228T122045Z-92dad6`,
  `pydantic-evals-20261228T123010Z-746fd2`,
  `pydantic-evals-20261228T123249Z-dbb0e1`, and
  `pydantic-evals-20261228T124034Z-65ba2f`.
- The four fresh lean entries are in `scorecards/entries/` with arm label
  `LPE6 lean` and run ids `pydantic-evals-20261228T122335Z-386789`,
  `pydantic-evals-20261228T122724Z-d89370`,
  `pydantic-evals-20261228T123608Z-8b0a9f`, and
  `pydantic-evals-20261228T123916Z-571785`.
- The rendered page is [docs/scorecard.md](../scorecard.md).
- The support commits are Satyrn Agent `0fe5112` and Satyrn Evals `1c37de8`.
  The lesson has no case commit. The experiment branch
  `experiment/lpe6-lean-discovery-tools` points at the Satyrn Evals harness
  commit.
- Raw evidence stays outside Git under the fresh root named above. The fresh
  manifest is complete at 24,124 files.

## Interpretation

The pass-rate signal is null. Both arms passed 1 of 4 trials. The lean arm
passed 41/52 checks and the control arm passed 42/52. The lean arm had lower
median input, output, and total tokens and one fewer tool error. The control
arm had lower median turns and wall time. The screen shows no clear benefit
for the pass rate or check rate.

The tool allowlist worked as configured. The lean arm exposed only four tools,
while the control arm used extra default tools in trial 8. The instruction text
still names hidden tools, and the model tried the hidden `list_directory` tool
in three lean trials. Future work must align the exposed tool names with the
agent instructions or test the existing Pi tool profile as a matching
configuration.

The failure pattern limits the lesson. Template context wiring failed in five
trials, and list naming and Phase 2 model contract failures stayed in both
arms. The tool allowlist does not address these model contract and rendering
failures. A later combined Easy collection must watch whether an allowlist
paired with matching instructions reduces hidden-tool attempts and tokens
without increasing wall time. It must also watch whether the recurring
template context and model contract failures remain the main blocker.
