# LPE10 recent-context compaction preregistration

- Date: 2026-12-28
- Lesson: [LPE10 Recent-context compaction](../lessons/easy/lpe10-recent-context.md)
- Status: preregistered before the first counted trial.
- Purpose: exploratory single-factor screen at n=2 per arm. The result reports
  a measured delta and its limits. It does not declare a winner.

## Case and configuration variant

Both arms run fresh trials on the base case
`agentclinic-workshop-01-complaints-board` with case hash
`b3d9f11260efe1b354a1a327a6a46ba4d38b3eacc02b96e77bdb93c12cd76372`. The case
content does not change, so both arms use the same case hash. The experiment
does not reuse any earlier control record.

The control arm uses the default Satyrn Agent compaction tail budget:
`min(ctx // 10, 50000)` tokens, which is 2,048 tokens at the selected 20,480
token context window. The treatment arm sets the recent-context compaction
window to 8,000 tokens with
`--compaction-keep-recent-tokens 8000`. The Satyrn Evals experiment branch
`experiment/lpe10-recent-context` points at the harness commit
`4a9f50763273211851da8dd00557ec5c2d482c71` and has no case commit.

The support change is on Satyrn Agent `e9f2017` and Satyrn Evals `4a9f507`.
The change is explicit and default-off. Existing arms keep their command and
effective configuration identity. The `qualify` proof for the base case
passed with the fresh host profile before this preregistration.

| Arm | Case id | Case hash | Agent policy |
| --- | --- | --- | --- |
| LPE10 control | `agentclinic-workshop-01-complaints-board` | `b3d9f11260efe1b354a1a327a6a46ba4d38b3eacc02b96e77bdb93c12cd76372` | Plain Satyrn Agent with `--no-context-files --no-skills`, `--remediations none`, and the default compaction tail budget. |
| LPE10 recent-8000 | `agentclinic-workshop-01-complaints-board` | `b3d9f11260efe1b354a1a327a6a46ba4d38b3eacc02b96e77bdb93c12cd76372` | Same policy plus `--compaction-keep-recent-tokens 8000`. |

Both arms use `--remediations none`. No extension, guard, acceptance gate, or
workflow hook is loaded. Automatic skill and context discovery stay disabled
for both arms. Stock Satyrn Agent has no MCP, code mode, or tool search
capability in this stack. The experiment does not stack any other Easy lesson.

The control command digest is
`7b61b651efd7f1e6255429c731aa88c63f3cc89d8303c0a5589d7748b95d0c88`. The
treatment command digest is
`027ee451bd411dda5277a00c2608111a0d2032e23642d81e6da550fdd0d8726a`. Both arms
have input digest
`a435333852720e1d3de3f2b07ac491fdf14e23b9c0e6fa0204e375a8723543dc`. The arm
labels are `LPE10 control` and `LPE10 recent-8000`. The model-free command check
confirmed that only the treatment command includes
`--compaction-keep-recent-tokens 8000`.

## Model, agent, and configuration

| Item | Value |
| --- | --- |
| Model | `satyrn-local/ternary-bonsai-2-9b` |
| Weights SHA-256 | `7a89ab48f5038c704480f60781f9b8d4035351f5f6beb7d11fad80001fde23f9` |
| Model profile SHA-256 | `dbd52e6e4bdad767caa4ed56f5ace629c3f12b6488c13b6ee352fc1ea93957c5` |
| Context window | `20480` tokens |
| Maximum output tokens | `4096` |
| Host profile SHA-256 | `656b661bdcc38ecd35f992c421f525441600128b733ea1da933ebca4bde0345a` |
| Provider | `nono` `0.16.0` |
| Inference package | `prism-b12335-2a9effa+2a9effa08` |
| Agent | `satyrn-agent` `0.1.0` at `e9f2017e9a32b8563db0d3df9b3927c5322376d6` |
| ds4-py | `45170e2523988d61b88c4677aa1aea5a7a21c702` |
| Satyrn Evals harness | `4a9f50763273211851da8dd00557ec5c2d482c71` |
| Platform | Local Mac arm64 Metal host |

The configured model and context window are fixed in both arms. The compaction
setting is the only configuration factor.

## Fixed sample and order

The counted sample has four fresh trials, two per arm. The order is fixed
before the first trial:

1. LPE10 control
2. LPE10 recent-8000
3. LPE10 recent-8000
4. LPE10 control

Each trial starts from a fresh workspace and sandbox. A mechanically invalid
trial stays in the sample. Do not replace an invalid trial. Do not stop early
on a result. No old trial record is in the sample.

## Measurements and decision rule

Record the outcome, mechanical status, failed checks, passed checks, turns,
tool calls, failed tool calls, input tokens, output tokens, total tokens,
compactions, wall time, guard blocks, guard replacements, timeout replacements,
capability registrations, capability ids, and out-of-layout files. Record the
configuration identity for each trial.

Also record these LPE10 measures for each trial:

- the runtime `compaction_keep_recent_tokens` value and capability ids from the
  session evidence;
- the `compacted` event `reason`, `old_tokens`, `new_tokens`, and
  `generated_tokens` for every compaction;
- the UTF-8 summary text built from the ordered `SummaryToken` `text_bytes`
  values in the session event log for each compaction;
- whether the summary and retained tail keep the task requirements: the
  `/complaints` board, the `Complaint` constructor with positional fields and
  timezone-aware timestamps, the module-level seeded `complaints` list of three
  to five items including the exact text "Scope creep never ends.", the card
  fields, and the shared layout with the Phase 1 home page;
- any requirement that is absent from the summary and retained tail after
  compaction, and whether the final checks or final workspace show loss of that
  requirement.

Check that every treatment trial records `compaction_keep_recent_tokens=8000`
and the `recent_context_compaction` capability, and that every control trial
records neither field and keeps `LLMCompaction`. Report any harness fault or
configuration mismatch.

This is an exploratory screen at n=2 per arm. It does not make a rate claim and
does not declare a winner. Report the measured delta, the invalid trials, and
the limits.

## Raw evidence and retention

The fresh raw evidence root for the four trials is
`localpowers-evidence/lpe10-recent-context-n2-2026-12-28` from
`~/projects/satyrn`, outside Git. The root holds the host and model profiles,
the trial records, and the session artifacts. After the run, write the evidence
manifest for the fresh root to
`localpowers-evidence/lpe10-recent-context-n2-2026-12-28.manifest.jsonl` with
`satyrn-evals evidence-index`. Keep the raw root while the lesson record is
open. Raw transcripts and workspaces do not go into Git.

The local host supplies the model, so the cloud cost is zero. Record the
duration of each trial and the total elapsed time.
