# LPE2 name layout results

- Date: 2026-12-28
- Lesson: [LPE2 Name the layout](../lessons/easy/lpe2-name-layout.md)
- Preregistration:
  [LPE2 name layout preregistration](2026-12-28-lpe2-name-layout-preregistration.md)
- Status: exploratory screen completed. No winner declaration.
- Shared control case: `agentclinic-workshop-01-complaints-board`, hash
  `b3d9f11260efe1b354a1a327a6a46ba4d38b3eacc02b96e77bdb93c12cd76372`
- Layout case: `agentclinic-workshop-01-complaints-board-lpe2-layout`, hash
  `c5fc15dc333a6bbbfffadaa088ab5813a8037269f87a22814cb1889c059b8860`
- Fresh raw root:
  `localpowers-evidence/lpe2-name-layout-n2-shared-control-2026-12-28` from
  `~/projects/satyrn`
- Manifest:
  `localpowers-evidence/lpe2-name-layout-n2-shared-control-2026-12-28.manifest.jsonl`,
  SHA-256
  `941107c3c93b4d07174e933fd0c891559e89580e64391020448bb5d508f0f46a`,
  6,269 files
- Shared baseline root:
  `localpowers-evidence/lpe5-quiet-pytest-n2-2026-12-27`
- Shared baseline manifest:
  `localpowers-evidence/lpe5-quiet-pytest-n2-2026-12-27.manifest.jsonl`,
  SHA-256
  `809e590ccd7103e9e282550807067cf7c63c3de208e067973edee9a7e3355f99`,
  12,405 files

The counted sample has two shared control records and two fresh layout
trials. The shared control records are the LPE5 control runs
`pydantic-evals-20261228T025503Z-7db85d` and
`pydantic-evals-20261228T030903Z-668080` from the retained LPE5 root. The
baseline is reused. No fresh control trials ran.

## Configuration identities

Both arms used the Phase 2 A0 v2 agent policy. The command digest and input
digest match across all four records. The shared control records use arm label
`LPE5 control`. The fresh layout records use arm label `LPE2 layout`. The
effective configuration hash input differs only in the arm label. A fresh LPE2
control would differ from the shared control only by the arm label in the
effective configuration hash. The case content differs by the added line and
is recorded in the case hash.

| Item | Value |
| --- | --- |
| Model | `satyrn-local/ternary-bonsai-2-9b` |
| Model profile SHA-256 | `dbd52e6e4bdad767caa4ed56f5ace629c3f12b6488c13b6ee352fc1ea93957c5` |
| Host profile SHA-256 | `656b661bdcc38ecd35f992c421f525441600128b733ea1da933ebca4bde0345a` |
| Satyrn Evals harness | `c6cd700a9ec84dbaa374af9ec44a3ba852e5a590` |
| Satyrn Evals case branch | `cfb1a003b8335342ba209f87c67107de2481b276` |
| Satyrn Agent | `69678b81b5df7e915589fced9b09d8fe4f62ee26` |
| ds4-py | `45170e2523988d61b88c4677aa1aea5a7a21c702` |
| Command SHA-256 | `7b61b651efd7f1e6255429c731aa88c63f3cc89d8303c0a5589d7748b95d0c88` |
| Inputs SHA-256 | `a435333852720e1d3de3f2b07ac491fdf14e23b9c0e6fa0204e375a8723543dc` |
| Shared control effective SHA-256 | `59b4f1a0d00a7ba4003a0edf1e902b4e641276844734ca0cd98c1a413d2e1f4e` |
| LPE2 layout effective SHA-256 | `cf63ce51c5b0cb2146a28b10f377a17da1440b7b06c5f4c873a076fbc6eededc` |

## Fixed sample

The two fresh layout trials ran in the preregistered order. All four records
were mechanically valid with complete cleanup. No record has an error block.
No guard block, guard replacement, or timeout replacement fired. Both arms
recorded 11 capability registrations per trial.

| Order | Arm | Run | Outcome | Mechanical | Checks | Turns | Tool calls | Tool errors | Tokens in | Tokens out | Tokens | Compactions | Wall |
| --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Shared 1 | LPE5 control | `pydantic-evals-20261228T025503Z-7db85d` | failed | valid | 11/13 | 106 | 105 | 3 | 35,490 | 17,315 | 52,805 | 4 | 521.8s |
| Shared 2 | LPE5 control | `pydantic-evals-20261228T030903Z-668080` | failed | valid | 7/13 | 36 | 35 | 2 | 20,605 | 4,607 | 25,212 | 1 | 159.1s |
| Layout 1 | LPE2 layout | `pydantic-evals-20261228T081419Z-821f22` | failed | valid | 12/13 | 46 | 45 | 2 | 12,546 | 5,604 | 18,150 | 1 | 373.0s |
| Layout 2 | LPE2 layout | `pydantic-evals-20261228T082034Z-3cbf2e` | failed | valid | 9/13 | 81 | 80 | 6 | 20,410 | 10,820 | 31,230 | 2 | 516.4s |

## Arm summary

| Arm | Trials | Valid | Invalid | Passed | Valid checks | All-trial checks | Out-of-layout files | Trials with out-of-layout | Turns median | Tool calls median | Tokens median | Wall median | Tool errors | Compactions | Guard blocks | Guard replacements | Timeout replacements |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| LPE5 control | 2 | 2 | 0 | 0 | 18/26 (69.2%) | 18/26 (69.2%) | 2 | 1 | 71.0 | 70.0 | 39,008.5 | 340.5s | 5 | 5 | 0 | 0 | 0 |
| LPE2 layout | 2 | 2 | 0 | 0 | 21/26 (80.8%) | 21/26 (80.8%) | 0 | 0 | 63.5 | 62.5 | 24,690.0 | 444.7s | 8 | 3 | 0 | 0 | 0 |

Both arms passed 0 of 2 trials. The layout arm passed 3 more checks in the
aggregate. The layout arm produced no out-of-layout files. The shared control
arm produced two out-of-layout files in one trial. The layout arm used fewer
turns, tool calls, tokens, and compactions in the medians. The layout arm had
more tool errors and a higher median wall time.

The failed shared control checks were the positional constructor and
timezone-aware timestamp checks in run `7db85d`. Run `668080` failed the two
card checks, the positional constructor, the timezone-aware timestamp, the
seeded-list count, and the scope-creep seed. Layout run `821f22` failed only the
timezone-aware timestamp check. Layout run `3cbf2e` failed the two card checks,
the seeded-list count, and the scope-creep seed.

## Layout measures

The public record stores `out_of_layout` from the grader layout comparison.
`out_of_layout_model` excludes `.pydantic-ai-harness/` paths. The two values
match in all four records. Run `668080` created `models/__init__.py` and
`models/complaints.py` outside the approved layout. Both layout trials and run
`7db85d` created files only inside the approved layout. The layout trials
created `models.py` and `templates/complaints.html`, and modified `app.py`.

## Limits

The sample is two trials per arm on one case and one model profile. The result
is an exploratory screen, not a rate estimate. The baseline is reused from the
LPE5 fixed sample, and no fresh control trials ran. The shared control records
are from an earlier time window than the fresh layout trials. A fresh control
would differ from the shared control only by the arm label in the effective
configuration hash, but the reuse is a limit.

Both arms include the same base project notes. The agent-visible difference is
only the appended line in `instruction.md`. The experiment does not stack
LPE1, LPE5, or any other lesson. No extension, guard, acceptance gate, or
workflow hook is loaded. Automatic context discovery stays disabled for both
arms.

The sample does not support a claim that the layout line improves pass rate.
Both arms passed 0 of 2 trials. It does not declare a winner. A repeated fixed
sample is necessary before a rate claim.

No harness problem occurred in the counted trials. Two partial LPE2 attempts
stopped before the public trial record existed. The partial runs
`pydantic-evals-20261228T081056Z-8d4aa5` and
`pydantic-evals-20261228T081203Z-449ab5` have no `runs/<run>/result.json` file.
The partial attempts and their roots
`localpowers-evidence/lpe2-name-layout-n4-2026-12-28` and
`localpowers-evidence/lpe2-name-layout-n2-2026-12-28` are discarded. They do
not count in the sample or the denominator.

The local host supplied the model, so the cloud cost is zero. The two fresh
layout trials took 889.4 seconds in total. The four counted records total
1,570.4 seconds of trial duration.

## Scorecard and retained records

The two fresh layout entries are in `scorecards/entries/` with run ids
`pydantic-evals-20261228T081419Z-821f22` and
`pydantic-evals-20261228T082034Z-3cbf2e` and the arm label `LPE2 layout`. The
two shared control entries are the retained LPE5 control entries with run ids
`pydantic-evals-20261228T025503Z-7db85d` and
`pydantic-evals-20261228T030903Z-668080` and the arm label `LPE5 control`. The
rendered page is [docs/scorecard.md](../scorecard.md). The experiment used the
Satyrn Evals branch `experiment/lpe2-name-layout` at `cfb1a003`. Raw evidence
stays outside Git under the roots that this record names.
