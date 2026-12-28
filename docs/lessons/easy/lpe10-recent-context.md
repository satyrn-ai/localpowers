# Recent-context compaction

Set the recent-context compaction window to 8,000 tokens and compare it with the default.

- **Lesson:** LPE10
- **Status:** measured exploratory screen. No winner.
- **Mechanism:** configuration
- **Easy rule:** no extensions, guards, or workflow hooks
- **Case:** `agentclinic-workshop-01-complaints-board` (`b3d9f11260ef`) in
  both arms
- **Model profile:** `satyrn-local/ternary-bonsai-2-9b`, profile SHA-256
  `dbd52e6e4bdad767caa4ed56f5ace629c3f12b6488c13b6ee352fc1ea93957c5`
- **Model and context window:** context window `20480` tokens, maximum output
  `4096` tokens

## Problem

Compaction keeps too little recent context, or it compacts too early, and the
model loses the working state or spends turns recovering.

## Eval case

Both arms run the repaired AgentClinic Phase 2 case
`agentclinic-workshop-01-complaints-board` with case hash
`b3d9f11260efe1b354a1a327a6a46ba4d38b3eacc02b96e77bdb93c12cd76372`. The
experiment runs two fresh control trials and two fresh treatment trials. It
does not reuse any earlier control record. The case content does not change,
so both arms use the same case hash.

The control arm uses the default Satyrn Agent compaction tail budget of
`min(ctx // 10, 50000)` tokens. At the 20,480-token context window, that is
2,048 tokens. The treatment arm sets the recent-context compaction window to
8,000 tokens with `--compaction-keep-recent-tokens 8000`.

The support change is in Satyrn Agent `e9f2017` and Satyrn Evals `4a9f507`.
Satyrn Evals accepts `satyrn-evals run --compaction-keep-recent-tokens N` for
Satyrn Agent only. Pi rejects the option. Satyrn Agent replaces the default
`LLMCompaction` owner with a `RecentContextCompaction` owner that changes only
the retained tail budget. The option is explicit and default-off. Existing
arms keep their command, runtime event payload, and effective configuration
identity. The experiment branch `experiment/lpe10-recent-context` points at
the Satyrn Evals harness commit `4a9f507` and has no case commit.

Both arms use the same model, Satyrn Agent `0.1.0`, provider `nono` `0.16.0`,
and agent policy. The policy supplies `--no-context-files`, `--no-skills`, and
`--remediations none`. The experiment does not stack any other Easy lesson.
No extension, guard, acceptance gate, or workflow hook is loaded. Stock
Satyrn Agent has no MCP, code mode, or tool search capability in this stack.
Pi is not run in this trial.

## Evidence

AI Dev Workshop and AgentClinic Pi settings use
`compaction.keepRecentTokens = 8000`. AgentClinic also notes that Bonsai needs
a larger reserve and 32,768 recent tokens because its long thinking replies
otherwise compact too soon. Tinypowers records a prior 6-against-6 trial that
cut median execution time and compactions with the 8,000 setting. That source
evidence is in the
[Easy persuasion and configuration harvest](../../research/2026-12-27-easy-persuasion-configuration-harvest.md).

Localpowers exploratory screen at two fresh trials per arm:

- Preregistration:
  [LPE10 recent-context compaction preregistration](../../research/2026-12-28-lpe10-recent-context-preregistration.md)
- Results:
  [LPE10 recent-context compaction results](../../research/2026-12-28-lpe10-recent-context-results.md)
- Fresh raw evidence root:
  `localpowers-evidence/lpe10-recent-context-n2-2026-12-28` from
  `~/projects/satyrn`, outside Git
- Fresh manifest SHA-256:
  `6fd9138d13b74a77845bbc836b2a6026cbe14e84e284e61509b78b92180f0d04`

The control command digest is
`7b61b651efd7f1e6255429c731aa88c63f3cc89d8303c0a5589d7748b95d0c88`. The
treatment command digest is
`027ee451bd411dda5277a00c2608111a0d2032e23642d81e6da550fdd0d8726a`. Both arms
have input digest
`a435333852720e1d3de3f2b07ac491fdf14e23b9c0e6fa0204e375a8723543dc`. The arm
labels are `LPE10 control` and `LPE10 recent-8000`. The control effective
configuration hash is
`c396b9910f0bbd052a98e825d4122d18e3c697367e773b07ec7f84bc00e243ea`. The
treatment effective configuration hash is
`07793072765a945bca95c9ba398198fb6e1f001071ce5203addcbf02b627bbf8`.

## Change

Set the recent-context tail that automatic compaction retains. The source
evidence uses the Pi setting:

```text
{
  "compaction": {
    "keepRecentTokens": 8000
  }
}
```

This experiment uses the default-off Satyrn Agent option with the same
intent. The control arm keeps the default budget of 2,048 tokens at the
20,480-token context window. The treatment arm adds:

```text
satyrn-evals run --compaction-keep-recent-tokens 8000
```

The treatment command records `compaction_keep_recent_tokens: 8000` in
`agent-config.json` and in the `configuration_effective` event. It registers
`recent_context_compaction` in place of `LLMCompaction`. The control command
records neither field and keeps `LLMCompaction`. Both arms have 11 capability
registrations per trial.

## Validation

The counted sample has four fresh trials, two per arm, in a preregistered
order. One treatment trial was mechanically invalid with `agent_failed` at the
200-turn request limit and stayed in the sample. All four trials completed
with complete cleanup and no error block. All four trial instructions match
the base case instruction. No guard block, guard replacement, or timeout
replacement fired.

| Arm | Trials | Valid | Passed | Valid checks | All-trial checks | Turns median | Tokens median | Wall median | Tool errors | Completed compactions |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| LPE10 control | 2 | 2 | 0 | 19/26 (73.1%) | 19/26 (73.1%) | 47.0 | 20,896.0 | 173.4s | 4 | 2 |
| LPE10 recent-8000 | 2 | 1 | 0 | 8/13 (61.5%) | 8/26 (30.8%) | 112.0 | 38,330.5 | 551.3s | 2 | 7 |

Both arms passed 0 of 2 trials. The treatment arm passed fewer valid checks
and had higher medians for turns, tokens, and wall time. The medians include
the invalid trial. The control arm created no out-of-layout file; the
treatment invalid trial created `__init__.py`.

The control trial 1 compacted twice and kept 4,784 to 4,950 tokens. The
treatment trial 3 completed seven compactions and kept 10,668 to 11,219
tokens; 20 more compaction attempts returned `noop`. The summary text check
decodes the ordered `SummaryToken` bytes and tests eight requirement probes.
The control summaries omitted the exact `models.complaints` list name, the card
field details, and the shared-layout details. Every treatment summary named
all eight probes. Final failures still occurred in both arms: control trial 1
failed the positional constructor and timezone timestamp checks, and
treatment trial 3 failed all 13 checks after it wrote `models.complaints` inside
`models.py`. The screen does not show that summary omission caused a final
check failure.

The four sanitized entries are in `scorecards/entries/` and on the
[scorecard](../../scorecard.md) page. The two control entries use the arm label
`LPE10 control`. The two treatment entries use the arm label
`LPE10 recent-8000`.

## Interpretation

This Easy configuration lesson does not load an extension. The pass-rate
signal is null. The treatment summaries kept more requirement detail than the
control summaries, and the treatment arm kept more recent tokens after
compaction. It also completed more compactions, produced 20 `noop` attempts in
one trial, and reached the 200-turn request limit in that trial. It did not
improve pass rate, checks, tokens, turns, or wall time in this sample. The
screen does not declare a winner.

The sample is two trials per arm on one case, one model profile, and one
20,480-token context window. The 8,000-token window is a large part of that
context window, so it leaves less room for threshold recovery. The failure
pattern limits the lesson. The model still failed the positional constructor,
timezone timestamp, template context wiring, and module list checks, and one
trial looped on a broken `models.py` rewrite. A later combined Easy collection
must watch the compaction window against the context window, the `noop`
compaction attempts and request limit, and the recurring model contract and
template wiring failures. A repeated fixed sample is necessary before any
rate claim.

### Run it yourself

Use the Satyrn Evals integration commit `4a9f507` and Satyrn Agent `e9f2017`.
Start each trial from a fresh workspace with the profile files in the raw
evidence root. Run both arms in the same experiment.

```bash
uv run --frozen satyrn-evals run \
  --case agentclinic-workshop-01-complaints-board \
  --provider nono --agent satyrn-agent --arm "LPE10 control" \
  --host-profile <host-profile.json> --model-profile <model-profile.json> \
  --run-root <run-root> --runs 1

uv run --frozen satyrn-evals run \
  --case agentclinic-workshop-01-complaints-board \
  --provider nono --agent satyrn-agent --arm "LPE10 recent-8000" \
  --compaction-keep-recent-tokens 8000 \
  --host-profile <host-profile.json> --model-profile <model-profile.json> \
  --run-root <run-root> --runs 1
```
