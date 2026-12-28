# LPE3 developer frame results

- Date: 2026-12-28
- Lesson: [LPE3 Developer frame](../lessons/easy/lpe3-developer-frame.md)
- Preregistration:
  [LPE3 developer frame preregistration](2026-12-28-lpe3-developer-frame-preregistration.md)
- Status: superseded and invalid. Kept as historical evidence. The corrected
  run uses the
  [system-prefix preregistration](2026-12-28-lpe3-developer-frame-system-prefix-preregistration.md).

## Superseded record

This first screen is invalid. Both treatment trials were mechanically invalid
because of harness problems: trial 1 hit the 1,200-second timeout, and trial 2
hit the 200-request limit and had a cleanup monitor race. The screen had no
valid treatment trials. The raw evidence root and its manifest stay as
historical evidence. Do not delete them. The corrected LPE3 screen applies the
role sentence to the system prompt prefix with the merged harness fixes.
- Shared control case: `agentclinic-workshop-01-complaints-board`, hash
  `b3d9f11260efe1b354a1a327a6a46ba4d38b3eacc02b96e77bdb93c12cd76372`
- Developer frame case:
  `agentclinic-workshop-01-complaints-board-lpe3-developer-frame`, hash
  `ae831f361d5b7943c348a4272ae8be18796f0a36579165c1e743deef7307ecac`
- Fresh raw root:
  `localpowers-evidence/lpe3-developer-frame-n2-shared-control-2026-12-28`
  from `~/projects/satyrn`
- Manifest:
  `localpowers-evidence/lpe3-developer-frame-n2-shared-control-2026-12-28.manifest.jsonl`,
  SHA-256
  `0a18cf36ab6d50ecb46dcaf6969f3762997c9edce4bf5aaf17fd1bd827bcc2e1`,
  6,184 files
- Shared baseline root:
  `localpowers-evidence/lpe5-quiet-pytest-n2-2026-12-27`
- Shared baseline manifest:
  `localpowers-evidence/lpe5-quiet-pytest-n2-2026-12-27.manifest.jsonl`,
  SHA-256
  `809e590ccd7103e9e282550807067cf7c63c3de208e067973edee9a7e3355f99`,
  12,405 files

The counted sample has two shared control records and two fresh developer frame
trials. The shared control records are the LPE5 control runs
`pydantic-evals-20261228T025503Z-7db85d` and
`pydantic-evals-20261228T030903Z-668080` from the retained LPE5 root. The
baseline is reused. No fresh control trials ran.

## Configuration identities

Both arms used the Phase 2 A0 v2 agent policy. The command digest and input
digest match across all four records. The shared control records use arm label
`LPE5 control`. The fresh developer frame records use arm label
`LPE3 developer frame`. The effective configuration hash input differs only in
the arm label. A fresh LPE3 control would differ from the shared control only
by the arm label in the effective configuration hash. The case content differs
by the prepended role sentence and is recorded in the case hash.

| Item | Value |
| --- | --- |
| Model | `satyrn-local/ternary-bonsai-2-9b` |
| Model profile SHA-256 | `dbd52e6e4bdad767caa4ed56f5ace629c3f12b6488c13b6ee352fc1ea93957c5` |
| Host profile SHA-256 | `656b661bdcc38ecd35f992c421f525441600128b733ea1da933ebca4bde0345a` |
| Satyrn Evals harness | `c6cd700a9ec84dbaa374af9ec44a3ba852e5a590` |
| Satyrn Evals case branch | `be95770ae2d8bffe60a802836be527d4dbc794a2` |
| Satyrn Agent | `69678b81b5df7e915589fced9b09d8fe4f62ee26` |
| ds4-py | `45170e2523988d61b88c4677aa1aea5a7a21c702` |
| Command SHA-256 | `7b61b651efd7f1e6255429c731aa88c63f3cc89d8303c0a5589d7748b95d0c88` |
| Inputs SHA-256 | `a435333852720e1d3de3f2b07ac491fdf14e23b9c0e6fa0204e375a8723543dc` |
| Shared control effective SHA-256 | `59b4f1a0d00a7ba4003a0edf1e902b4e641276844734ca0cd98c1a413d2e1f4e` |
| LPE3 developer frame effective SHA-256 | `e60190fad5cb83bf4590c1cba5ff37336e2717d59176cddfb8704722dc59d487` |

## Fixed sample

The two fresh developer frame trials ran in the preregistered order. Both
treatment trials were mechanically invalid with complete cleanup. No record has
an error block in trial 1. Trial 2 has a `cleanup` error block. No guard block,
guard replacement, or timeout replacement fired. Both arms recorded 11
capability registrations per trial. The role sentence is present in the trial
`instruction.md` artifact for both treatment trials.

| Order | Arm | Run | Outcome | Mechanical | Checks | Turns | Tool calls | Tool errors | Tokens in | Tokens out | Tokens | Compactions | Wall |
| --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Shared 1 | LPE5 control | `pydantic-evals-20261228T025503Z-7db85d` | failed | valid | 11/13 | 106 | 105 | 3 | 35,490 | 17,315 | 52,805 | 4 | 521.8s |
| Shared 2 | LPE5 control | `pydantic-evals-20261228T030903Z-668080` | failed | valid | 7/13 | 36 | 35 | 2 | 20,605 | 4,607 | 25,212 | 1 | 159.1s |
| Frame 1 | LPE3 developer frame | `pydantic-evals-20261228T083517Z-e8f5a7` | stopped | invalid | 0/13 | 140 | 140 | 2 | 23,634 | 69,039 | 92,673 | 6 | 1,284.4s |
| Frame 2 | LPE3 developer frame | `pydantic-evals-20261228T085643Z-733631` | sandbox_failed | invalid | 4/13 | 200 | 200 | 0 | 8,485 | 7,629 | 16,114 | 1 | 201.2s |

## Arm summary

| Arm | Trials | Valid | Invalid | Passed | Valid checks | All-trial checks | Out-of-layout files | Turns median | Tool calls median | Tokens median | Output tokens median | Wall median | Tool errors | Compactions | Guard blocks | Guard replacements | Timeout replacements |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| LPE5 control | 2 | 2 | 0 | 0 | 18/26 (69.2%) | 18/26 (69.2%) | 2 | 71.0 | 70.0 | 39,008.5 | 10,961.0 | 340.5s | 5 | 5 | 0 | 0 | 0 |
| LPE3 developer frame | 2 | 0 | 2 | 0 | n/a | 4/26 (15.4%) | 1 | 170.0 | 170.0 | 54,393.5 | 38,334.0 | 742.8s | 2 | 7 | 0 | 0 | 0 |

Both arms passed 0 of 2 trials. The developer frame arm has no valid trial, so
its valid check rate is not available. The shared control arm passed 18 of 26
checks in two valid trials. The developer frame arm passed 4 of 26 checks in
the all-trial count. The medians include both developer frame trials.

The failed shared control checks were the positional constructor and
timezone-aware timestamp checks in run `7db85d`. Run `668080` failed the two
card checks, the positional constructor, the timezone-aware timestamp, the
seeded-list count, and the scope-creep seed.

Developer frame trial 1 timed out at the 1,200-second agent limit with exit
code 124 and status `stopped`. It ended during a compaction. It left the app
with an import error (`NameError: name 'models' is not defined`) and all 13
checks failed. It created `models.py`, `templates/complaints.html`,
`test_import.py`, and `tests/test_complaints.py`, and it modified `app.py`.
The file `test_import.py` is outside the approved layout.

Developer frame trial 2 hit the 200-request limit with exit code 125 and
status `sandbox_failed`. The public record has an error block with stage
`cleanup` and message
`The command process tree monitor failed: [Errno 5] task_name_for_pid returned an empty port for process 78700`.
The sandbox cleanup block reports complete with no error. The trial passed the
4 Phase 1 home checks and failed the 9 Phase 2 checks. It created and modified
no workspace files. It made 193 `search_files` calls, 5 `read_file` calls, one
`find_files` call, and one `file_info` call.

The shared control arm produced 2 out-of-layout files in one trial
(`models/__init__.py` and `models/complaints.py` in run `668080`). The
developer frame arm produced 1 out-of-layout file in one trial
(`test_import.py` in run `e8f5a7`).

## Harness findings

The LPE3 lesson writeup describes a role prepend to the system prompt. The
Satyrn Evals case format has no system-prompt input, and the Satyrn Evals
Satyrn Agent command does not pass `--system`. This experiment did not change
the harness. The treatment prepended the role sentence to `instruction.md`,
the first task prompt. The system prompt stayed the same in both arms. This
screen measures a developer-frame task prompt, not a system-prompt prepend. A
system-prompt test needs a harness or case-input change and a new configuration
identity.

Developer frame trial 2 reached the 200-request limit and also reported a
cleanup stage error. The error message is
`The command process tree monitor failed: [Errno 5] task_name_for_pid returned an empty port for process 78700`.
The error block makes the trial mechanically invalid, but the sandbox cleanup
block reports complete with no error. This conflict is a harness finding for
the parent thread and a future Satyrn Evals issue. The trial stays in the
sample. No harness change is part of this experiment.

The agent timeout in trial 1 is a budget result from the fixed 1,200-second
agent limit. The status is `stopped` and the mechanical status is `invalid`.
No error block records the timeout.

## Limits

The sample is two trials per arm on one case and one model profile. The result
is an exploratory screen, not a rate estimate. The baseline is reused from the
LPE5 fixed sample, and no fresh control trials ran. The shared control records
are from an earlier time window than the fresh developer frame trials. A fresh
control would differ from the shared control only by the arm label in the
effective configuration hash, but the reuse is a limit.

Both developer frame trials are mechanically invalid. The fixed sample keeps
both invalid trials. No replacement trial ran, and no stopping rule changed the
sample. The experiment does not support a claim that the developer frame
improves or reduces pass rate, checks, turns, tokens, or wall time. The
medians include invalid trials, so they are descriptive only.

Both arms include the same base project notes and workspace. The
agent-visible difference is only the prepended role sentence in
`instruction.md`. The experiment does not stack LPE1, LPE2, LPE5, or any other
lesson. No extension, guard, acceptance gate, or workflow hook is loaded.
Automatic context discovery stays disabled for both arms. The treatment applies
the role to the task prompt, not the system prompt.

No harness change was made in this experiment. A repeated fixed sample needs a
decision about the cleanup monitor failure. A system-prompt prepend needs a
separate case-input or harness change. The local host supplied the model, so
the cloud cost is zero. The two fresh developer frame trials took 1,485.7
seconds in total. The runner elapsed time was about 1,490 seconds.

## Scorecard and retained records

The two fresh entries are in `scorecards/entries/` with run ids
`pydantic-evals-20261228T083517Z-e8f5a7` and
`pydantic-evals-20261228T085643Z-733631` and the arm label
`LPE3 developer frame`. The two shared control entries are the retained LPE5
control entries with run ids
`pydantic-evals-20261228T025503Z-7db85d` and
`pydantic-evals-20261228T030903Z-668080` and the arm label `LPE5 control`. The
rendered page is [docs/scorecard.md](../scorecard.md). The experiment used the
Satyrn Evals branch `experiment/lpe3-developer-frame` at `be95770`. Raw
evidence stays outside Git under the roots that this record names.
