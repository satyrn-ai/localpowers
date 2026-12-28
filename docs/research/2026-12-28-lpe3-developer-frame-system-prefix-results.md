# LPE3 developer frame system-prefix results

- Date: 2026-12-28
- Lesson: [LPE3 Developer frame](../lessons/easy/lpe3-developer-frame.md)
- Preregistration:
  [LPE3 developer frame system-prefix preregistration](2026-12-28-lpe3-developer-frame-system-prefix-preregistration.md)
- Status: exploratory screen completed. No winner declaration.
- Shared control case: `agentclinic-workshop-01-complaints-board`, hash
  `b3d9f11260efe1b354a1a327a6a46ba4d38b3eacc02b96e77bdb93c12cd76372`
- Developer frame case:
  `agentclinic-workshop-01-complaints-board-lpe3-developer-frame-system-prefix`,
  hash `d4395d836ac06384f347b441fb4b9f4c6019d0a8a60bc3a502ff6eb8d426209d`
- Fresh raw root:
  `localpowers-evidence/lpe3-developer-frame-system-prefix-n2-shared-control-2026-12-28`
  from `~/projects/satyrn`
- Manifest:
  `localpowers-evidence/lpe3-developer-frame-system-prefix-n2-shared-control-2026-12-28.manifest.jsonl`,
  SHA-256
  `3d8d0fbc2904c261ea98da94ebdb791002b054be36d7a7d9276d2da903aaa594`,
  6,473 files
- Shared baseline root:
  `localpowers-evidence/lpe5-quiet-pytest-n2-2026-12-27`
- Shared baseline manifest:
  `localpowers-evidence/lpe5-quiet-pytest-n2-2026-12-27.manifest.jsonl`,
  SHA-256
  `809e590ccd7103e9e282550807067cf7c63c3de208e067973edee9a7e3355f99`,
  12,405 files

The first LPE3 screen is superseded and invalid. Both treatment trials were
mechanically invalid because of harness problems: trial 1 hit the 1,200-second
timeout, and trial 2 hit the 200-request limit and had a cleanup monitor race.
The first screen had no valid treatment trials. Its records stay as historical
evidence:

- [First LPE3 preregistration](2026-12-28-lpe3-developer-frame-preregistration.md)
- [First LPE3 results](2026-12-28-lpe3-developer-frame-results.md)
- First raw root:
  `localpowers-evidence/lpe3-developer-frame-n2-shared-control-2026-12-28`

The first raw root and manifest stay in place. Do not delete them.

The counted corrected sample has two shared control records and two fresh
developer frame trials. The shared control records are the LPE5 control runs
`pydantic-evals-20261228T025503Z-7db85d` and
`pydantic-evals-20261228T030903Z-668080` from the retained LPE5 root. The
baseline is reused. No fresh control trials ran.

## Configuration identities

Both arms used the Phase 2 A0 v2 agent policy. The command digest and input
digest match across both shared control records. The two fresh treatment
records share one command digest and one input digest. The declared system
prefix changes the treatment command digest and input digest. The shared
control records use arm label `LPE5 control`. The fresh treatment records use
arm label `LPE3 developer frame`.

| Item | Value |
| --- | --- |
| Model | `satyrn-local/ternary-bonsai-2-9b` |
| Model profile SHA-256 | `dbd52e6e4bdad767caa4ed56f5ace629c3f12b6488c13b6ee352fc1ea93957c5` |
| Host profile SHA-256 | `656b661bdcc38ecd35f992c421f525441600128b733ea1da933ebca4bde0345a` |
| Satyrn Evals harness | `613c3ab93429ce1d846148851e2f9fc155328a93` |
| Satyrn Evals case branch | `597da395533ad89f6209d5350346cb0034960f75` |
| Satyrn Agent | `4abd1a7f058e493a0875b67d3f2650a3e788e425` |
| ds4-py | `45170e2523988d61b88c4677aa1aea5a7a21c702` |
| Shared control command SHA-256 | `7b61b651efd7f1e6255429c731aa88c63f3cc89d8303c0a5589d7748b95d0c88` |
| Shared control inputs SHA-256 | `a435333852720e1d3de3f2b07ac491fdf14e23b9c0e6fa0204e375a8723543dc` |
| Shared control effective SHA-256 | `59b4f1a0d00a7ba4003a0edf1e902b4e641276844734ca0cd98c1a413d2e1f4e` |
| Developer frame command SHA-256 | `a874fefef3a7b00730095a15e5d7d306081d204fe4c3125d740774c33ffbdbc5` |
| Developer frame inputs SHA-256 | `405b13b5c532c1f5bf3fd272a8304a8d35cf5225fa70b7185327a9d4a2bc534c` |
| Developer frame effective SHA-256 | `ace957d2d86b34b087faee02a3ff62f0f47d8a0174520b1588b6d81756dfeafa` |

The shared control records were produced with Satyrn Evals `c6cd700` and
Satyrn Agent `69678b8` before the harness fixes. The corrected run uses Satyrn
Evals `613c3ab` and Satyrn Agent `4abd1a7`. The fixes do not change the base
control command. The recorded configuration identity for a fresh control would
differ only by the arm label. The older revision of the shared control records
is a limit.

## System-prefix verification

Both treatment trials record the system-prefix digest
`2037ad8427b0fc6b763c85b147cc6ac42246be504b5915dc5ae53571754a1254` in
`agent-config.json`. That digest is the SHA-256 of the role sentence. The trial
`instruction.md` artifact starts with `# Mission` and contains no role sentence.
A model-free reconstruction of the loaded case and agent command adds
`--system-prefix` with the role sentence as its argument and produces the
recorded treatment command and input digests. The treatment changes the system
instructions only.

## Fixed sample

The two fresh developer frame trials ran in the preregistered order. Trial 1
was mechanically valid. Trial 2 was mechanically invalid because the agent
reached the 200-request limit and exited 1. Both trials had complete cleanup
with no error block. No guard block, guard replacement, or timeout replacement
fired. Both trials recorded 11 capability registrations.

| Order | Arm | Run | Outcome | Mechanical | Checks | Turns | Tool calls | Tool errors | Tokens in | Tokens out | Tokens | Compactions | Wall |
| ---: | --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Shared 1 | LPE5 control | `pydantic-evals-20261228T025503Z-7db85d` | failed | valid | 11/13 | 106 | 105 | 3 | 35,490 | 17,315 | 52,805 | 4 | 521.8s |
| Shared 2 | LPE5 control | `pydantic-evals-20261228T030903Z-668080` | failed | valid | 7/13 | 36 | 35 | 2 | 20,605 | 4,607 | 25,212 | 1 | 159.1s |
| Frame 1 | LPE3 developer frame | `pydantic-evals-20261228T091144Z-5686a8` | failed | valid | 7/13 | 64 | 63 | 1 | 13,128 | 12,277 | 25,405 | 1 | 224.5s |
| Frame 2 | LPE3 developer frame | `pydantic-evals-20261228T091530Z-71bdea` | agent_failed | invalid | 0/13 | 200 | 200 | 3 | 23,366 | 61,678 | 85,044 | 6 | 1,259.3s |

## Arm summary

| Arm | Trials | Valid | Invalid | Passed | Valid checks | All-trial checks | Out-of-layout files | Trials with out-of-layout | Turns median | Tool calls median | Tokens median | Output tokens median | Wall median | Tool errors | Compactions | Guard blocks | Guard replacements | Timeout replacements |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| LPE5 control | 2 | 2 | 0 | 0 | 18/26 (69.2%) | 18/26 (69.2%) | 2 | 1 | 71.0 | 70.0 | 39,008.5 | 10,961.0 | 340.5s | 5 | 5 | 0 | 0 | 0 |
| LPE3 developer frame | 2 | 1 | 1 | 0 | 7/13 (53.8%) | 7/26 (26.9%) | 1 | 1 | 132.0 | 131.5 | 55,224.5 | 36,977.5 | 741.9s | 4 | 7 | 0 | 0 | 0 |

Both arms passed 0 of 2 trials. The shared control arm passed 18 of 26 checks
in two valid trials. The developer frame arm passed 7 of 13 checks in its one
valid trial and 7 of 26 checks in the all-trial count. The medians include the
invalid trial and are descriptive only.

The failed shared control checks were the positional constructor and
timezone-aware timestamp checks in run `7db85d`. Run `668080` failed the two
card checks, the positional constructor, the timezone-aware timestamp, the
seeded-list count, and the scope-creep seed.

Developer frame trial 1 passed the 4 Phase 1 home checks, the complaints board
200 check, the heading check, and the shared-layout check. It failed the two
card checks, the positional constructor, the timezone-aware timestamp, the
seeded-list count, and the scope-creep seed. It created `__init__.py`,
`models.py`, and `templates/complaints.html`, and it modified `app.py`. The
file `__init__.py` is outside the approved layout.

Developer frame trial 2 reached the 200-request limit with exit code 1 and
status `agent_failed`. Its agent stderr records
`The next request would exceed the request_limit of 200`. The sandbox cleanup
block is complete with no error. The trial failed all 13 checks. It created
`models.py` and `templates/complaints.html`, and it modified `app.py`. It
produced no out-of-layout file.

The shared control arm produced 2 out-of-layout files in one trial
(`models/__init__.py` and `models/complaints.py` in run `668080`). The
developer frame arm produced 1 out-of-layout file in one trial (`__init__.py`
in run `5686a8`).

## Harness findings

The first screen's cleanup monitor race did not recur. Both corrected trials
completed cleanup with no error block. The empty-port `task_name_for_pid` fix
in Satyrn Evals `613c3ab` applies to this result.

Developer frame trial 2 is mechanically invalid because the 200-request limit
produces exit code 1 and status `agent_failed`. The harness reports no error
block and complete cleanup. This is an agent budget outcome, not a cleanup
fault. The invalid trial stays in the sample. No harness change is part of this
experiment.

The role sentence now reaches the system prompt prefix through the case
`inputs.system_prefix` input and Satyrn Agent `--system-prefix`. This replaces
the first screen's task-prompt workaround.

## Limits

The sample is two trials per arm on one case and one model profile. The result
is an exploratory screen, not a rate estimate. The baseline is reused from the
LPE5 fixed sample, and no fresh control trials ran. The shared control records
are from an earlier time window and from before the two harness fix commits.
The recorded configuration identity for a fresh control would differ only by
the arm label, but the reuse is a limit.

The developer frame arm has one invalid trial. The fixed sample keeps it. No
replacement trial ran, and no stopping rule changed the sample. The valid
check rate uses only trial 1. The experiment does not support a claim that the
developer frame improves or reduces pass rate, checks, turns, tokens, or wall
time. It does not declare a winner.

Both arms include the same base project notes and the same
`workspace/pyproject.toml`. The treatment adds only the hidden
`.lpe3/developer-frame.txt` input file and the `case.yaml` `system_prefix`
declaration. `instruction.md` is byte-identical to the base case. The
experiment does not stack LPE1, LPE2, LPE5, or any other lesson. No extension,
guard, acceptance gate, or workflow hook is loaded. Automatic context discovery
stays disabled for both arms.

The local host supplied the model, so the cloud cost is zero. The two fresh
developer frame trials took 1,483.8 seconds in total. The runner elapsed time
was about 1,486 seconds. The four counted records total 2,164.7 seconds of
trial duration.

## Scorecard and retained records

The two fresh entries are in `scorecards/entries/` with run ids
`pydantic-evals-20261228T091144Z-5686a8` and
`pydantic-evals-20261228T091530Z-71bdea` and the arm label
`LPE3 developer frame`. The two shared control entries are the retained LPE5
control entries with run ids
`pydantic-evals-20261228T025503Z-7db85d` and
`pydantic-evals-20261228T030903Z-668080` and the arm label `LPE5 control`. The
two first-screen entries stay in `scorecards/entries/` as superseded invalid
history with case hash `ae831f361d5b`. The rendered page is
[docs/scorecard.md](../scorecard.md). The experiment used the Satyrn Evals
branch `experiment/lpe3-developer-frame-system-prefix` at `597da39`. Raw
evidence stays outside Git under the roots that this record names.
