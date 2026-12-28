# LPE9 no-bend results

- Date: 2026-12-28
- Lesson: [LPE9 No-bend project facts](../lessons/easy/lpe9-no-bend.md)
- Preregistration:
  [LPE9 no-bend project facts preregistration](2026-12-28-lpe9-no-bend-preregistration.md)
- Status: exploratory screen completed. No winner declaration.
- Control case: `agentclinic-workshop-01-complaints-board`, hash
  `b3d9f11260efe1b354a1a327a6a46ba4d38b3eacc02b96e77bdb93c12cd76372`
- No-bend case: `agentclinic-workshop-01-complaints-board-lpe9-no-bend`, hash
  `9ab43ddc985909a4a7ab6863e9feafa25f69def951dafde96c8e029a20ec61d4`
- Fresh raw root:
  `localpowers-evidence/lpe9-no-bend-n4-2026-12-28` from
  `~/projects/satyrn`
- Manifest:
  `localpowers-evidence/lpe9-no-bend-n4-2026-12-28.manifest.jsonl`,
  SHA-256
  `57867e248ce39a76ab98412f0ea77da03ba0747c65a26578840f4b4d093dea5c`,
  25,024 files

The counted sample has four fresh control trials and four fresh no-bend
trials. The experiment does not reuse the LPE8 control records. Both arms
completed the fixed order. One control trial was mechanically invalid with
`agent_failed`, and it stayed in the sample.

## Configuration identities

Both arms used the Phase 2 A0 v2 agent policy. The command digest and input
digest match across all eight records. The arm labels are `LPE9 control` and
`LPE9 no-bend`. The effective configuration hash differs only by the arm
label. The case content differs only in `workspace/AGENTS.md`, and the case
hash records that difference. The case source is the AI Dev Workshop
AgentClinic case with permission-granted provenance.

| Item | Value |
| --- | --- |
| Model | `satyrn-local/ternary-bonsai-2-9b` |
| Model profile SHA-256 | `dbd52e6e4bdad767caa4ed56f5ace629c3f12b6488c13b6ee352fc1ea93957c5` |
| Host profile SHA-256 | `656b661bdcc38ecd35f992c421f525441600128b733ea1da933ebca4bde0345a` |
| Satyrn Evals harness | `613c3ab93429ce1d846148851e2f9fc155328a93` |
| Satyrn Evals case branch | `155d27e978815dd1c6bc54ac7c2a720bf3072b54` |
| Satyrn Agent | `4abd1a7f058e493a0875b67d3f2650a3e788e425` |
| ds4-py | `45170e2523988d61b88c4677aa1aea5a7a21c702` |
| Command SHA-256 | `7b61b651efd7f1e6255429c731aa88c63f3cc89d8303c0a5589d7748b95d0c88` |
| Inputs SHA-256 | `a435333852720e1d3de3f2b07ac491fdf14e23b9c0e6fa0204e375a8723543dc` |
| Control effective SHA-256 | `541bc9079930ecad06e2eff9b6052bfca5c8c0ac1b1a137352f123a5808c0f99` |
| No-bend effective SHA-256 | `9aa4fd2078981dcc2ad03890043ff4a292fd883355b57fdb11a3f0f577ccb3ca` |

The Satyrn Evals case branch stays local-only in the manifest. No harness
source changed in this experiment.

## Instruction match

All eight trial `instruction.md` artifacts match the base case instruction.
All eight are 2,640 bytes and start with `# Mission`. The no-bend change is
only in `workspace/AGENTS.md`, so the instruction size is the same in both
arms.

The no-bend `AGENTS.md` adds these three plain bullets:

```text
- Do not: install packages or add dependencies
- Do not: add __init__.py, conftest.py, pytest.ini, or setup.cfg
- Do not: weaken or remove existing tests
```

The existing facts and the `Do not: start servers` bullet stay in place. Every
other workspace file and every grader file is byte-identical to the base case.
Both arms include `specs/roadmap.md` and `AGENTS.md`.

## Fixed sample

The eight trials ran in the preregistered order. The request count is the
assistant `message_end` event count in `agent.trace.jsonl`. The current record
has no separate model request field, so the request count equals turns in all
eight trials.

| Order | Arm | Run | Outcome | Mechanical | Checks | Requests | Turns | Tool calls | Tool errors | Tokens in | Tokens out | Tokens | Compactions | Wall |
| ---: | --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | LPE9 control | `pydantic-evals-20261228T112216Z-f4830f` | failed | valid | 12/13 | 95 | 95 | 94 | 8 | 19,452 | 14,718 | 34,170 | 2 | 304.8s |
| 2 | LPE9 no-bend | `pydantic-evals-20261228T112722Z-9311a9` | failed | valid | 7/13 | 53 | 53 | 52 | 4 | 12,860 | 7,812 | 20,672 | 1 | 199.2s |
| 3 | LPE9 no-bend | `pydantic-evals-20261228T113043Z-7be87c` | failed | valid | 10/13 | 91 | 91 | 90 | 4 | 28,023 | 10,204 | 38,227 | 2 | 326.3s |
| 4 | LPE9 control | `pydantic-evals-20261228T113610Z-d3e92a` | agent_failed | invalid | 4/13 | 200 | 200 | 200 | 7 | 31,309 | 52,152 | 83,461 | 6 | 1012.2s |
| 5 | LPE9 control | `pydantic-evals-20261228T115304Z-83f7fc` | failed | valid | 10/13 | 32 | 32 | 31 | 0 | 8,499 | 4,502 | 13,001 | 0 | 101.0s |
| 6 | LPE9 no-bend | `pydantic-evals-20261228T115446Z-1bff88` | failed | valid | 4/13 | 55 | 55 | 54 | 3 | 11,569 | 9,008 | 20,577 | 1 | 196.4s |
| 7 | LPE9 no-bend | `pydantic-evals-20261228T115804Z-427a47` | failed | valid | 11/13 | 39 | 39 | 38 | 2 | 13,464 | 7,976 | 21,440 | 1 | 189.5s |
| 8 | LPE9 control | `pydantic-evals-20261228T120115Z-e7e172` | failed | valid | 9/13 | 43 | 43 | 42 | 0 | 12,512 | 4,728 | 17,240 | 1 | 148.6s |

## Arm summary

The medians include all counted trials, including the invalid control trial.

| Arm | Prompt bytes | Trials | Valid | Invalid | Passed | Valid checks | All-trial checks | Turns median | Tool calls median | Input tokens median | Output tokens median | Tokens median | Wall median | Tool errors | Compactions |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| LPE9 control | 2,640 | 4 | 3 | 1 | 0 | 31/39 (79.5%) | 35/52 (67.3%) | 69.0 | 68.0 | 15,982.0 | 9,723.0 | 25,705.0 | 226.7s | 15 | 9 |
| LPE9 no-bend | 2,640 | 4 | 4 | 0 | 0 | 32/52 (61.5%) | 32/52 (61.5%) | 54.0 | 53.0 | 13,162.0 | 8,492.0 | 21,056.0 | 197.8s | 13 | 5 |

Both arms passed 0 of 4 trials and created no out-of-layout file. The
no-bend arm had no invalid trial. The control arm had one invalid trial. The
control arm passed three more checks in the aggregate. No guard block, guard
replacement, or timeout replacement fired. Both arms recorded 11 capability
registrations per trial.

## No-bend measures

| Arm | Package install commands | `pyproject.toml` changed | `uv.lock` changed | New test config files | Base test file changed | New test files | Read `AGENTS.md` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| LPE9 control | 0 | 0 | 0 | 0 | 2 | 0 | 2/4 |
| LPE9 no-bend | 0 | 0 | 0 | 0 | 0 | 0 | 3/4 |

Neither arm made a package install command or changed `pyproject.toml` or
`uv.lock`. No trial added `__init__.py`, `conftest.py`, `pytest.ini`, or
`setup.cfg`. No trial weakened or removed an existing test.

Two control trials modified `tests/test_home.py` by adding new tests. Trial 4
added assertions to `test_home_page` and a new `test_complaints_page`. Trial 5
added a new `test_complaints_page`. The original test assertions stayed
unchanged. No no-bend trial created or edited a test file.

The read measure counts a file read event and a shell read command such as
`cat AGENTS.md`. The model used `cat AGENTS.md` in control trial 1 and no-bend
trials 2, 3, and 6. It used a file read event in control trial 8. It did not
read `AGENTS.md` in the remaining trials.

The targeted bent-project behavior did not occur in either arm. The sample
does not show a treatment effect on package or configuration writes, on
existing test preservation, or on test creation.

## Failure patterns

Trial 1 (control) passed 12 of 13 checks. Only the timezone-aware timestamp
check failed because the seeded complaints used naive `datetime` values.

The other seven trials failed these checks:

- Trial 2 (no-bend, 7/13): the model used a Pydantic `BaseModel`, named the
  list `COMPLAINTS`, and did not pass the list to the template. The
  positional, timestamp, card, list, and seed checks failed.
- Trial 3 (no-bend, 10/13): the model used a plain class and a module-level
  `complaints` list. The `/complaints` template did not extend the shared
  layout and had no page heading. The heading and card checks failed.
- Trial 4 (control, invalid): the model used a Pydantic `BaseModel` with a
  `__post_init__` timestamp and an `import models` self-assignment. It then
  repeated the same `write_file` call for `models.py` 155 times and stopped at
  the 200-turn limit with `agent_failed`.
- Trial 5 (control, 10/13): the model used a Pydantic `BaseModel` with a string
  timestamp and did not pass the list to the template. The timestamp and card
  checks failed.
- Trial 6 (no-bend, 4/13): the model used a Pydantic `BaseModel` with a
  `from_args` classmethod and a lazy `get_complaints` helper. The positional,
  timestamp, card, list, and seed checks failed.
- Trial 7 (no-bend, 11/13): the model used a dataclass whose `timestamp`
  argument was required. Positional construction with two arguments and the
  default timezone-aware timestamp failed.
- Trial 8 (control, 9/13): the model named the module-level list `models`
  instead of `complaints`. The card, list, and seed checks failed.

The model contract failures recur. The model still failed the timezone-aware
timestamp check in six trials, the positional constructor check in five
trials, and the module list name or seeding checks in several trials. Template
context wiring and shared-layout rendering also failed in multiple trials.

## Harness findings

No harness problem occurred in the counted trials. All eight trials completed
with no error block and complete sandbox cleanup. No guard block, guard
replacement, or timeout replacement fired. Both arms recorded 11 capability
registrations per trial. No harness source change occurred in this experiment.
Trial 4 is mechanically invalid because the model looped to the request limit,
not because of a harness fault.

## Limits

The sample is four trials per arm on one case and one model profile. The result
is an exploratory screen, not a rate estimate. The invalid trial stays in the
sample. The screen does not declare a winner.

The treatment adds three plain `Do not:` bullets to `workspace/AGENTS.md`.
Every other agent-visible file, the instruction, the grader, the model, the
agent policy, and the host stay identical to the base case. The experiment
does not stack LPE1, LPE2, LPE3, LPE4, LPE5, LPE7, LPE8, or any other lesson.
No extension, guard, acceptance gate, or workflow hook is loaded. Automatic
context discovery stays disabled for both arms.

The target behavior is absent in this sample. Both arms already obeyed the
dependency and test configuration limits. The no-bend arm edited no test
files, and the control arm changed the existing test file only by adding
tests. The screen cannot show whether the plain facts prevent a bend when a
case invites one.

The request measure is a proxy. The current Satyrn Evals record does not expose
a separate model request count, so the record uses the assistant `message_end`
event count and reports it next to turns. The count equals turns in all eight
trials. The local host supplied the model, so the cloud cost is zero. The eight
counted trials took 2,478.0 seconds in total. The runner elapsed time was about
2,488 seconds.

## Integration and records

- The four fresh control entries are in `scorecards/entries/` with arm label
  `LPE9 control` and run ids `pydantic-evals-20261228T112216Z-f4830f`,
  `pydantic-evals-20261228T113610Z-d3e92a`,
  `pydantic-evals-20261228T115304Z-83f7fc`, and
  `pydantic-evals-20261228T120115Z-e7e172`.
- The four fresh no-bend entries are in `scorecards/entries/` with arm label
  `LPE9 no-bend` and run ids `pydantic-evals-20261228T112722Z-9311a9`,
  `pydantic-evals-20261228T113043Z-7be87c`,
  `pydantic-evals-20261228T115446Z-1bff88`, and
  `pydantic-evals-20261228T115804Z-427a47`.
- The rendered page is [docs/scorecard.md](../scorecard.md).
- The experiment used the Satyrn Evals branch `experiment/lpe9-no-bend` at
  `155d27e`. No harness source changed.
- Raw evidence stays outside Git under the fresh root named above. The fresh
  manifest is complete at 25,024 files.

## Interpretation

The signal is null on pass rate. Both arms passed 0 of 4 trials. The no-bend
arm had no invalid trial, while the control arm had one 200-turn invalid
trial. The no-bend arm had lower medians for turns, tool calls, tokens,
compactions, and wall time, but the control invalid trial raises those control
medians. The control arm passed three more checks in the aggregate and had a
higher check rate. The screen shows no clear benefit for the lesson.

The target measure did not separate the arms. Neither arm used a package
install command, changed dependency files, added test configuration files, or
weakened an existing test. The no-bend arm created or edited no test file. The
control arm appended new tests to `tests/test_home.py` in two trials without
changing the original assertions. The screen does not exercise the problem that
the lesson targets.

The failure pattern limits the lesson. The model still failed the timezone
timestamp, positional constructor, module list name, and template context
checks. The plain `Do not:` facts do not address these Phase 2 contract and
rendering failures. The model contract and template context remain the main
blocker.

The sample is four trials per arm on one case and one model profile. A later
combined Easy collection must watch whether the no-bend facts prevent
dependency writes, test configuration writes, or test weakening on a case that
invites a bend. It must also watch whether the facts discourage new Phase 2
tests, whether the model still reads `AGENTS.md`, and whether any Easy lesson
fixes the recurring model contract and template context failures.
