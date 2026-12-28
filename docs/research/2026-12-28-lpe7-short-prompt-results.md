# LPE7 short prompt results

- Date: 2026-12-28
- Lesson: [LPE7 Short prompt from the spec](../lessons/easy/lpe7-short-prompt.md)
- Preregistration:
  [LPE7 short prompt preregistration](2026-12-28-lpe7-short-prompt-preregistration.md)
- Status: exploratory screen completed. No winner declaration.
- Control case: `agentclinic-workshop-01-complaints-board`, hash
  `b3d9f11260efe1b354a1a327a6a46ba4d38b3eacc02b96e77bdb93c12cd76372`
- Short prompt case: `agentclinic-workshop-01-complaints-board-lpe7-short-prompt`,
  hash `a8e51aa1f0829cb653a08e989b729c601e17be6af0f9f4e3f16cf61bcce2a08f`
- Fresh raw root:
  `localpowers-evidence/lpe7-short-prompt-n4-2026-12-28` from
  `~/projects/satyrn`
- Manifest:
  `localpowers-evidence/lpe7-short-prompt-n4-2026-12-28.manifest.jsonl`,
  SHA-256
  `1587b5ded485b2a7042c69b9edeea6a6c33fdd3e816d9e9872ef5b2a71c44a43`,
  24,958 files

The counted sample has four fresh control trials and four fresh short prompt
trials. The experiment does not reuse the LPE5 control records. Both arms
completed the fixed order. Three trials were mechanically invalid with
`agent_failed`, and all three stayed in the sample.

## Configuration identities

Both arms used the Phase 2 A0 v2 agent policy. The command digest and input
digest match across all eight records. The arm labels are `LPE7 control` and
`LPE7 short prompt`. The effective configuration hash differs only by the arm
label. The case content differs only in `instruction.md` and in the matching
`case.yaml` id, and the case hash records that difference.

| Item | Value |
| --- | --- |
| Model | `satyrn-local/ternary-bonsai-2-9b` |
| Model profile SHA-256 | `dbd52e6e4bdad767caa4ed56f5ace629c3f12b6488c13b6ee352fc1ea93957c5` |
| Host profile SHA-256 | `656b661bdcc38ecd35f992c421f525441600128b733ea1da933ebca4bde0345a` |
| Satyrn Evals harness | `613c3ab93429ce1d846148851e2f9fc155328a93` |
| Satyrn Evals case branch | `fba4a3cbead12d8d1a4b43b0258e5397cccce341` |
| Satyrn Agent | `4abd1a7f058e493a0875b67d3f2650a3e788e425` |
| ds4-py | `45170e2523988d61b88c4677aa1aea5a7a21c702` |
| Command SHA-256 | `7b61b651efd7f1e6255429c731aa88c63f3cc89d8303c0a5589d7748b95d0c88` |
| Inputs SHA-256 | `a435333852720e1d3de3f2b07ac491fdf14e23b9c0e6fa0204e375a8723543dc` |
| Control effective SHA-256 | `9aca2138fa5ecd5dd440f4feb93a7dc39680686e2e85b363410f307e3e54a03b` |
| Short prompt effective SHA-256 | `f885bc1d01ffd190832b618f600b902df05dcdd07b5b5869387235a04db50aa4` |

The Satyrn Evals case branch stays local-only in the manifest. No harness
source changed in this experiment.

## Instruction match

All eight trial `instruction.md` artifacts match their case instruction. The
four control artifacts are 2,640 bytes and start with `# Mission`. The four
short prompt artifacts are 114 bytes and contain this text:

```text
Implement Phase 2 of the AgentClinic app as specified in specs/roadmap.md. Follow the project notes in AGENTS.md.
```

The prompt size change is 2,526 fewer bytes, or 95.7% fewer bytes. Both arms
have byte-identical workspace and grader files. Both instructions name
`specs/roadmap.md` and `AGENTS.md`.

## Fixed sample

The eight trials ran in the preregistered order. The request count is the
assistant `message_end` event count in `agent.trace.jsonl`. The current record
has no separate model request field, so the request count equals turns in all
eight trials.

| Order | Arm | Run | Outcome | Mechanical | Checks | Requests | Turns | Tool calls | Tool errors | Tokens in | Tokens out | Tokens | Compactions | Wall |
| ---: | --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | LPE7 control | `pydantic-evals-20261228T095121Z-dbe8fa` | failed | valid | 7/13 | 32 | 32 | 31 | 1 | 11,744 | 4,814 | 16,558 | 1 | 127.4s |
| 2 | LPE7 short prompt | `pydantic-evals-20261228T095329Z-ac37ea` | agent_failed | invalid | 8/13 | 200 | 200 | 198 | 1 | 15,700 | 26,692 | 42,392 | 3 | 557.7s |
| 3 | LPE7 short prompt | `pydantic-evals-20261228T100249Z-0fa122` | failed | valid | 11/13 | 43 | 43 | 41 | 1 | 9,577 | 4,967 | 14,544 | 0 | 112.8s |
| 4 | LPE7 control | `pydantic-evals-20261228T100443Z-1f70f4` | agent_failed | invalid | 4/13 | 200 | 200 | 200 | 6 | 10,695 | 40,661 | 51,356 | 3 | 714.4s |
| 5 | LPE7 control | `pydantic-evals-20261228T101639Z-3a42d1` | failed | valid | 7/13 | 59 | 59 | 58 | 0 | 12,510 | 13,320 | 25,830 | 1 | 264.0s |
| 6 | LPE7 short prompt | `pydantic-evals-20261228T102105Z-c7bf3d` | failed | valid | 8/13 | 20 | 20 | 23 | 0 | 5,194 | 1,900 | 7,094 | 0 | 60.6s |
| 7 | LPE7 short prompt | `pydantic-evals-20261228T102207Z-e04fdd` | failed | valid | 9/13 | 23 | 23 | 22 | 0 | 6,756 | 2,808 | 9,564 | 0 | 73.7s |
| 8 | LPE7 control | `pydantic-evals-20261228T102322Z-708c47` | agent_failed | invalid | 8/13 | 200 | 200 | 200 | 3 | 69,347 | 28,695 | 98,042 | 7 | 824.8s |

## Arm summary

The medians include all counted trials, including invalid trials.

| Arm | Prompt bytes | Trials | Valid | Invalid | Passed | Valid checks | All-trial checks | Out-of-layout files | Turns median | Tool calls median | Input tokens median | Output tokens median | Tokens median | Wall median | Tool errors | Compactions | Guard blocks | Guard replacements | Timeout replacements |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| LPE7 control | 2,640 | 4 | 2 | 2 | 0 | 14/26 (53.8%) | 26/52 (50.0%) | 0 | 129.5 | 129.0 | 12,127.0 | 21,007.5 | 38,593.0 | 489.2s | 10 | 12 | 0 | 0 | 0 |
| LPE7 short prompt | 114 | 4 | 3 | 1 | 0 | 28/39 (71.8%) | 36/52 (69.2%) | 0 | 33.0 | 32.0 | 8,166.5 | 3,887.5 | 12,054.0 | 93.3s | 2 | 3 | 0 | 0 | 0 |

Both arms passed 0 of 4 trials. The short prompt arm passed 10 more checks in
the aggregate, with one more valid trial. The short prompt arm used fewer
turns, tool calls, input tokens, output tokens, total tokens, compactions, tool
errors, and wall time in the aggregate and in the medians. Neither arm created
an out-of-layout file. No guard block, guard replacement, or timeout replacement
fired. Both arms recorded 11 capability registrations per trial.

## Failure patterns

Every trial in both arms failed both card checks,
`test_complaints_board_shows_one_card_per_complaint` and
`test_complaints_board_cards_show_agent_name_text_and_date`. The common cause
was template context wiring. In several trials the route rendered the template
without the complaint list, or the template looped over a different name than
the route supplied. In trial 2 the route supplied the `Complaint` class. In
trial 8 the route referred to `models` without a matching import. Trial 4 left
`templates/complaints.html` absent and referred to `models.complaints`.

The failed model checks also recurred. Some trials used a Pydantic `BaseModel`
with a `__post_init__` method that Pydantic does not call, and Pydantic models
reject positional construction by default. Other trials used a module-level
list with a different name, such as `COMPLAINTS`, or defined a broken
`models.complaints` assignment.

The three invalid trials reached the 200-turn request limit and stopped with
`agent_failed`. Valid trial 3 passed 11 of 13 checks and failed only the two
card checks. Valid trials 6 and 7 failed the two card checks and the
positional constructor and timezone-aware timestamp checks. Trial 6 also
failed the scope-creep seed check. Control valid trials 1 and 5 passed 7 of 13
checks.

## Harness findings

No harness problem occurred in the counted trials. All eight trials completed
with complete cleanup and no error block. No guard block, guard replacement, or
timeout replacement fired. Both arms recorded 11 capability registrations per
trial. No harness source change occurred in this experiment.

## Limits

The sample is four trials per arm on one case and one model profile. The result
is an exploratory screen, not a rate estimate. Both arms passed 0 of 4 trials,
so the screen does not measure a pass-rate change. The short prompt arm has one
fewer invalid trial than the control arm, and both arms have invalid trials in
the medians. A repeated fixed sample is necessary before any rate claim.

The agent-visible difference is only `instruction.md`. Both arms include the
same base workspace, the same `specs/roadmap.md`, the same `AGENTS.md`, and the
same grader. The experiment does not stack LPE1, LPE2, LPE3, LPE4, LPE5, or any
other lesson. No extension, guard, acceptance gate, or workflow hook is loaded.
Automatic context discovery stays disabled for both arms.

The request measure is a proxy. The current Satyrn Evals record does not expose
a separate model request count, so the record uses the assistant `message_end`
event count and reports it next to turns. The count equals turns in all eight
trials. The local host supplied the model, so the cloud cost is zero. The eight
counted trials took 2,735.4 seconds in total. The runner elapsed time was about
2,748 seconds.

## Integration and records

- The four fresh control entries are in `scorecards/entries/` with arm label
  `LPE7 control` and run ids `pydantic-evals-20261228T095121Z-dbe8fa`,
  `pydantic-evals-20261228T100443Z-1f70f4`,
  `pydantic-evals-20261228T101639Z-3a42d1`, and
  `pydantic-evals-20261228T102322Z-708c47`.
- The four fresh short prompt entries are in `scorecards/entries/` with arm
  label `LPE7 short prompt` and run ids
  `pydantic-evals-20261228T095329Z-ac37ea`,
  `pydantic-evals-20261228T100249Z-0fa122`,
  `pydantic-evals-20261228T102105Z-c7bf3d`, and
  `pydantic-evals-20261228T102207Z-e04fdd`.
- The rendered page is [docs/scorecard.md](../scorecard.md).
- The experiment used the Satyrn Evals branch
  `experiment/lpe7-short-prompt` at `fba4a3c`. No harness source changed.
- Raw evidence stays outside Git under the fresh root named above. The fresh
  manifest is complete at 24,958 files.

## Interpretation

The signal is a weak positive lead for prompt cost and for check coverage, and
it is neutral on pass rate. The short prompt cut instruction bytes by 95.7% and
produced lower turns, tool calls, tokens, compactions, and wall time in the
medians. It also passed more checks, and it had one fewer invalid trial. This
is consistent with the Mellum Worker prompt-size finding. The result does not
show a pass-rate improvement because both arms passed 0 of 4 trials.

The failure pattern limits the lesson. All eight trials failed both card
checks, and most failures came from template context wiring or card rendering,
not from prompt length. A shorter prompt can reduce time and context cost, but
it does not make the model complete the template context and model contract.
The invalid trials also show that both arms can spend the full 200-turn budget.

The sample is four trials per arm on one case and one model profile. The
invalid trials stay in the sample, and the treatment arm has one fewer invalid
trial. The baseline is fresh, but it is still one time window and one model.
A later combined Easy collection must watch whether the short prompt keeps its
cost gain when it adds other lessons, whether the model reads the workspace
spec after the prompt stops repeating it, whether the invalid rate stays lower,
and whether any combination fixes the template context and model contract
failures that every trial in this screen had.
