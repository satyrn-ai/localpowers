# LPE12 completion follow-up prompts results

- Date: 2026-12-28
- Lesson: [LPE12 Completion follow-up prompts](../lessons/easy/lpe12-completion-followups.md)
- Preregistration:
  [LPE12 completion follow-up prompts preregistration](2026-12-28-lpe12-completion-followups-preregistration.md)
- Status: exploratory screen completed. No winner declaration.
- Case: `agentclinic-workshop-01-complaints-board`, hash
  `b3d9f11260efe1b354a1a327a6a46ba4d38b3eacc02b96e77bdb93c12cd76372`
  for both arms
- Fresh raw root:
  `localpowers-evidence/lpe12-completion-followups-n2-2026-12-28` from
  `~/projects/satyrn`
- Manifest:
  `localpowers-evidence/lpe12-completion-followups-n2-2026-12-28.manifest.jsonl`,
  SHA-256
  `713bc10ac98f34bb933ca8aaadc75de9b25eb70e37aa1058257680b8a3d28221`,
  12,308 files

The counted sample has two fresh control trials and two fresh treatment
trials. Both arms completed the fixed order. Three trials are mechanically
valid. One treatment trial was mechanically invalid with a cleanup fault and
stayed in the sample.

## Configuration identities

Both arms used the base case and the plain Satyrn Agent policy:
`--no-context-files`, `--no-skills`, and `--remediations none`. The control
arm left the fixed completion follow-up rule off. The treatment arm added
`--completion-followups`. The model, model profile, host profile, case,
instruction, and agent policy stayed the same in both arms. Model-profile
application stayed off in both arms.

The support change is in Satyrn Agent `d6a232c` and Satyrn Evals `dd1c6a3`.
Satyrn Evals accepts `--completion-followups` for Satyrn Agent only and
forwards the flag. Satyrn Agent runs the fixed rule in the same session and
emits `completion_check` and `completion_followup` events. The harness maps the
caps into `configuration.runtime.completion_followups` and maps the events
into the trace metrics. The default is off. Pi rejects the option. The
experiment branch `experiment/lpe12-completion-followups` points at Satyrn
Evals commit `dd1c6a3` and has no case commit.

| Item | Value |
| --- | --- |
| Model | `satyrn-local/ternary-bonsai-2-9b` |
| Weights SHA-256 | `7a89ab48f5038c704480f60781f9b8d4035351f5f6beb7d11fad80001fde23f9` |
| Model profile SHA-256 | `dbd52e6e4bdad767caa4ed56f5ace629c3f12b6488c13b6ee352fc1ea93957c5` |
| Context window | `20480` tokens |
| Model-profile application | off in both arms |
| Host profile SHA-256 | `656b661bdcc38ecd35f992c421f525441600128b733ea1da933ebca4bde0345a` |
| Satyrn Evals harness | `dd1c6a37f81c80b5a9f329976c3194d0de0bfa65` |
| Satyrn Agent | `d6a232c28d59459af926e81587d54fe96bb44e5b` |
| ds4-py | `45170e2523988d61b88c4677aa1aea5a7a21c702` |
| Control command SHA-256 | `7b61b651efd7f1e6255429c731aa88c63f3cc89d8303c0a5589d7748b95d0c88` |
| Treatment command SHA-256 | `3496dd3099e79c965eb5b9d90c48adec9fbfb2a4a45665d3dfaaed17c87346b8` |
| Inputs SHA-256 (both arms) | `a435333852720e1d3de3f2b07ac491fdf14e23b9c0e6fa0204e375a8723543dc` |
| Control effective SHA-256 | `202ceb7164a50be04fecf1af1d63dee41eec50896187959745a2553ac14cb15e` |
| Treatment effective SHA-256 | `4d4af712338fdd521463f01609d0b14fcbd8f05ca10a3b3410b49daf85d6c706` |

The control digest matches the LPE10 control command digest, which confirms that
the default command did not change.

## Configuration verification

The model-free command check and all four trials confirmed the configuration:

- Each treatment `agent-config.json` records the completion follow-up caps and
  prompt texts. Each control `agent-config.json` omits the field.
- Each treatment `configuration_effective` session event and
  `configuration.runtime.completion_followups` record the same object with
  empty-reply cap 3, refused-finish cap 1, question cap 1, the continue prompt
  `Continue.`, and the skip-questions prompt.
- Each control trial omits the runtime completion follow-up object.
- All four trial instructions match the base case instruction. Both arms keep
  automatic context and skill discovery disabled. No extension, guard,
  acceptance gate, or workflow hook is loaded.
- All four trials have 11 capability registrations and keep `LLMCompaction`.
- No guard block, guard replacement, or timeout replacement fired. No
  truncation or parse failure occurred.

## Fixed sample

The follow-up trigger columns count `completion_check` reasons. The follow-up
column counts sent prompts. The control arm does not run the rule, so its
counts are zero and it emits no completion check events.

| Order | Arm | Run | Outcome | Mechanical | Checks | Turns | Tool calls | Tool errors | Tokens in | Tokens out | Tokens | Compactions | Follow-ups | Triggers (empty/refused/question) | Wall |
| ---: | --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: |
| 1 | LPE12 control | `pydantic-evals-20261228T135436Z-56e952` | failed | valid | 4/13 | 30 | 29 | 0 | 9,822 | 6,060 | 15,882 | 1 | 0 | 0/0/0 | 141.3s |
| 2 | LPE12 follow-ups | `pydantic-evals-20261228T135659Z-f3b776` | failed | valid | 9/13 | 46 | 44 | 2 | 10,521 | 6,382 | 16,903 | 1 | 0 | 0/0/0 | 171.5s |
| 3 | LPE12 follow-ups | `pydantic-evals-20261228T135951Z-dbd0c4` | sandbox_failed | invalid | 13/13 | 49 | 48 | 2 | 13,110 | 7,121 | 20,231 | 1 | 0 | 0/0/0 | 188.3s |
| 4 | LPE12 control | `pydantic-evals-20261228T140301Z-2e8bf2` | failed | valid | 8/13 | 68 | 67 | 2 | 23,692 | 9,134 | 32,826 | 2 | 0 | 0/0/0 | 285.8s |

## Arm summary

The medians include all counted trials, including the invalid treatment trial.

| Arm | Trials | Valid | Invalid | Passed | Valid checks | All-trial checks | Turns median | Input tokens median | Output tokens median | Tokens median | Wall median | Tool errors | Compactions | Out-of-layout files | Follow-ups | Trigger checks |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| LPE12 control | 2 | 2 | 0 | 0 | 12/26 (46.2%) | 12/26 (46.2%) | 49.0 | 16,757.0 | 7,597.0 | 24,354.0 | 213.5s | 2 | 3 | 2 | 0 | 0 |
| LPE12 follow-ups | 2 | 1 | 1 | 0 | 9/13 (69.2%) | 22/26 (84.6%) | 47.5 | 11,815.5 | 6,751.5 | 18,567.0 | 179.9s | 4 | 2 | 0 | 0 | 2 |

Both arms passed 0 of 2 trials. The treatment arm has one valid trial at 9/13
and one invalid trial with 13/13 checks passed. The follow-up rule sent zero
prompts in both treatment trials. Each treatment trial recorded one
`completion_check` with reason `complete`. Empty turns, refused finishes,
question turns, and follow-up prompts are all zero. No cap was exceeded.

## Failure patterns

- Trial 1 (control, 4/13): the model created a `models/` package with
  `models/__init__.py` and `models/complaints.py` instead of the module-level
  `models.py` layout. It failed the complaints route, heading, layout, card,
  positional constructor, timestamp, seeded-list, and scope-creep seed checks.
  It created two out-of-layout files.
- Trial 2 (follow-ups, 9/13): the model used a Pydantic model with a custom
  `create()` method. It failed the positional constructor, timestamp, card,
  and one-card-per-complaint checks. It created no out-of-layout file.
- Trial 3 (follow-ups, invalid): all 13 checks passed, but the agent exited
  125 after a cleanup fault. The error is `The command process tree monitor
  failed: [Errno 5] task_name_for_pid returned an empty port for process
  99860` at stage `cleanup`. The trial is mechanically invalid and stayed in
  the sample. It created `tests/test_complaints.py` and no out-of-layout file.
- Trial 4 (control, 8/13): the model passed the models module to the template
  but did not wire the complaint list to the template route. It failed the
  timestamp, card, one-card-per-complaint, seeded-list, and scope-creep seed
  checks. It created `tests/test_complaints.py` and no out-of-layout file.

## Harness findings

The support change worked as specified. The control command digest and
effective configuration hash match the preregistration and omit the new field.
Both treatment trials record the fixed caps and prompt texts in
`agent-config.json`, the session event, and the public record. Each treatment
trial records one completion check with reason `complete`. No follow-up
prompt was sent. The mechanism did not fire in the counted trials, so the
sample does not show a follow-up effect.

No guard block, guard replacement, timeout replacement, truncation, or parse
failure occurred. The trial 3 fault is a cleanup stage monitor failure. It
made the trial mechanically invalid even though all 13 checks passed.

### Cleanup monitor fault follow-up

The trial 3 cleanup fault is a race in the Darwin process monitor. A process
can exit between the process lookup and the task port lookup. In that exit
window, `task_name_for_pid` can return `KERN_SUCCESS` with an empty port while
`proc_pidinfo` still reports a live process. The kernel clears the process task
before it sets the process state to zombie. The monitor treated this normal
exit window as a harness fault.

Satyrn Evals commit `5f2b059` retries the empty task port. If the port stays
empty, the monitor treats the task as detached and exiting. The monitor still
tracks and kills live processes that return a task port. The regression tests
cover a detached child during a scan, a transient empty port for a live child,
and a tracked process that detaches during cleanup. The fix is on the Satyrn
Evals integration branch at `4b8d012`. The full Satyrn Evals suite had 758
passed tests and 21 skipped tests. The quality gate and strict documentation
build also passed.

The LPE12 fixed sample stays as recorded. Trial 3 stays mechanically invalid,
and the raw evidence does not change. No rerun is necessary for the recorded
exploratory result because the follow-up rule sent zero prompts in both
treatment trials. A new comparative claim or a rate estimate needs a new
preregistered sample with the fixed harness.

## Limits

The sample is two trials per arm on one case and one plain agent policy. The
result is an exploratory screen, not a rate estimate. The invalid trial stays
in the sample. The screen does not declare a winner.

This experiment changes one factor: the fixed capped completion follow-up
rule. It runs Satyrn Agent only. It does not run Pi. The plain arm has no
finish check, so the refused-finish branch cannot fire. The model did not
produce an empty reply, printed tool call, or question reply in either
treatment trial. The follow-up rule therefore did not change these runs. The
check, turn, token, and wall differences come from model variation and the
invalid trial, not from an observed follow-up prompt. The sample also cannot
separate the cleanup monitor fault from the treatment.

The local host supplied the model, so the cloud cost is zero. The four trials
took 786.9 seconds of trial wall time in total.

## Integration and records

- The two fresh control entries are in `scorecards/entries/` with arm label
  `LPE12 control` and run ids
  `pydantic-evals-20261228T135436Z-56e952` and
  `pydantic-evals-20261228T140301Z-2e8bf2`.
- The two fresh treatment entries are in `scorecards/entries/` with arm label
  `LPE12 follow-ups` and run ids
  `pydantic-evals-20261228T135659Z-f3b776` and
  `pydantic-evals-20261228T135951Z-dbd0c4`.
- The rendered page is [docs/scorecard.md](../scorecard.md).
- The support commits are Satyrn Agent `d6a232c` and Satyrn Evals `dd1c6a3`.
  The lesson has no case commit. The experiment branch is
  `experiment/lpe12-completion-followups`.
- Raw evidence stays outside Git under the fresh root named above. The fresh
  manifest is complete at 12,308 files.

## Interpretation

The pass-rate signal is null. Both arms passed 0 of 2 trials. The treatment
arm has one valid trial at 9/13 and one invalid trial with 13/13 checks passed.
The control arm passed 12/26 checks. The follow-up rule did not fire in either
treatment trial: there were no empty replies, printed tool calls, questions,
or refused finishes. The screen cannot credit the treatment difference to the
follow-up rule.

The configuration change worked as specified and stayed default-off. The
refused-finish branch is covered by model-free tests, and the plain arm has no
finish check that can emit that refusal. The one invalid trial stays in the
sample. Its failure is a cleanup stage process monitor fault.

The sample is two trials per arm on one case and one model profile. The model
still failed the recurring positional constructor, timezone timestamp, card
display, and one-card-per-complaint checks. One control trial also drifted to
a `models/` package. A later combined Easy collection must watch these
recurring model contract and template wiring failures, out-of-layout files,
the cleanup monitor fault on this macOS host, and whether the follow-up
triggers fire at all before crediting the completion follow-up rule. A
repeated fixed sample or a case that produces empty replies or questions is
necessary before any rate claim.
