# LPE5 quiet pytest results

- Date: 2026-12-27
- Lesson: [LPE5 Quiet pytest output](../lessons/easy/lpe5-quiet-pytest.md)
- Preregistration:
  [LPE5 quiet pytest preregistration](2026-12-27-lpe5-quiet-pytest-preregistration.md)
- Status: exploratory screen completed. No winner declaration.
- Control case: `agentclinic-workshop-01-complaints-board`, hash
  `b3d9f11260efe1b354a1a327a6a46ba4d38b3eacc02b96e77bdb93c12cd76372`
- Quiet case: `agentclinic-workshop-01-complaints-board-lpe5-quiet`, hash
  `e8fcd1db48c9d120f7a2f4b52afa31073413a6feaf2fc00245fd3babea13aa09`
- Raw root: `localpowers-evidence/lpe5-quiet-pytest-n2-2026-12-27` from
  `~/projects/satyrn`
- Manifest:
  `localpowers-evidence/lpe5-quiet-pytest-n2-2026-12-27.manifest.jsonl`,
  SHA-256
  `809e590ccd7103e9e282550807067cf7c63c3de208e067973edee9a7e3355f99`,
  12,405 files

The first n=3 attempt stopped during trial 1 before the public trial record
existed. The partial run `pydantic-evals-20261228T024746Z-4686ec` has no
`runs/<run>/result.json` file. The partial attempt and the root
`localpowers-evidence/lpe5-quiet-pytest-2026-12-27` are discarded. They do not
count in the sample or the denominator.

## Configuration identities

Both arms used the Phase 2 A0 v2 agent policy. The command digest and input
digest match for both arms. The arm label changes the effective configuration
digest.

| Item | Value |
| --- | --- |
| Model | `satyrn-local/ternary-bonsai-2-9b` |
| Model profile SHA-256 | `dbd52e6e4bdad767caa4ed56f5ace629c3f12b6488c13b6ee352fc1ea93957c5` |
| Host profile SHA-256 | `656b661bdcc38ecd35f992c421f525441600128b733ea1da933ebca4bde0345a` |
| Satyrn Evals harness | `c6cd700a9ec84dbaa374af9ec44a3ba852e5a590` |
| Satyrn Evals case branch | `404b0bdde074337878b0f77ff10014a61623bc41` |
| Satyrn Agent | `69678b81b5df7e915589fced9b09d8fe4f62ee26` |
| ds4-py | `45170e2523988d61b88c4677aa1aea5a7a21c702` |
| Command SHA-256 | `7b61b651efd7f1e6255429c731aa88c63f3cc89d8303c0a5589d7748b95d0c88` |
| Inputs SHA-256 | `a435333852720e1d3de3f2b07ac491fdf14e23b9c0e6fa0204e375a8723543dc` |
| Control effective SHA-256 | `59b4f1a0d00a7ba4003a0edf1e902b4e641276844734ca0cd98c1a413d2e1f4e` |
| Quiet effective SHA-256 | `7413aa2b9c304de3ecd444cc5087b9f5ba9f4885c792ab5092097fc5dc3a243b` |

## Fixed sample

The four counted trials ran in the preregistered order. All four trials were
mechanically valid. No trial had a cleanup error.

| Order | Arm | Run | Outcome | Mechanical | Checks | Turns | Tokens in | Tokens out | Tokens | Compactions | Wall | Tool errors |
| ---: | --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | LPE5 control | `pydantic-evals-20261228T025503Z-7db85d` | failed | valid | 11/13 | 106 | 35,490 | 17,315 | 52,805 | 4 | 521.8s | 3 |
| 2 | LPE5 quiet | `pydantic-evals-20261228T030346Z-84f8a3` | failed | valid | 5/13 | 70 | 13,969 | 10,392 | 24,361 | 1 | 232.4s | 1 |
| 3 | LPE5 quiet | `pydantic-evals-20261228T030740Z-2dbecd` | failed | valid | 11/13 | 27 | 5,674 | 3,324 | 8,998 | 0 | 81.5s | 1 |
| 4 | LPE5 control | `pydantic-evals-20261228T030903Z-668080` | failed | valid | 7/13 | 36 | 20,605 | 4,607 | 25,212 | 1 | 159.1s | 2 |

## Arm summary

| Arm | Trials | Valid | Invalid | Passed | Valid checks | All-trial checks | Turns median | Tokens median | Wall median | Tool errors | Compactions | Guard blocks | Guard replacements | Timeout replacements |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| LPE5 control | 2 | 2 | 0 | 0 | 18/26 (69.2%) | 18/26 (69.2%) | 71.0 | 39,008.5 | 340.5s | 5 | 5 | 0 | 0 | 0 |
| LPE5 quiet | 2 | 2 | 0 | 0 | 16/26 (61.5%) | 16/26 (61.5%) | 48.5 | 16,679.5 | 156.9s | 2 | 1 | 0 | 0 | 0 |

Both arms recorded 11 capability registrations per trial. No guard block,
guard replacement, or timeout replacement fired. Both arms passed 0 of 2
trials. The quiet arm used fewer turns, tokens, compactions, tool errors, and
wall time. The quiet arm passed 2 fewer checks in the aggregate.

The failed control checks were the positional constructor and timezone-aware
timestamp checks in trial 1. Trial 4 failed the two card checks, the positional
constructor, the timezone-aware timestamp, the seeded-list count, and the
scope-creep seed. The failed quiet checks were four Phase 1 checks, two card
checks, the seeded-list count, and the scope-creep seed in trial 2. Trial 3
failed the two card checks.

## Quiet pytest measures

A test command is a shell command that invokes `pytest`. Test output bytes are
the UTF-8 bytes in the matching `tool-return` content. The count includes
commands that failed before tests ran and pipeline commands such as `2>&1 |
tail`.

The preregistration named the latest complete session snapshot. Both control
trials compacted, and the final snapshot no longer held older tool results.
The latest-snapshot measure captures only retained test output. A full-session
measure pairs each unique `tool_call_id` across all complete snapshots. The
full-session values are the better test output total. Both values are recorded.

| Order | Arm | Test commands | Test output bytes | Test commands (latest snapshot) | Test output bytes (latest snapshot) |
| ---: | --- | ---: | ---: | ---: | ---: |
| 1 | LPE5 control | 17 | 32,568 | 6 | 6,490 |
| 2 | LPE5 quiet | 6 | 6,615 | 1 | 616 |
| 3 | LPE5 quiet | 4 | 3,395 | 4 | 3,395 |
| 4 | LPE5 control | 7 | 43,168 | 4 | 29,031 |

| Arm | Test commands | Test output bytes | Test commands (latest snapshot) | Test output bytes (latest snapshot) |
| --- | ---: | ---: | ---: | ---: |
| LPE5 control | 24 | 75,736 | 10 | 35,521 |
| LPE5 quiet | 10 | 10,010 | 5 | 4,011 |

The quiet arm ran fewer test commands and produced fewer test output bytes.
The full-session measure reports 65,726 fewer test output bytes for the quiet
arm across the two trials.

## Limits

The sample is two trials per arm on one case and one model profile. The result
is an exploratory screen, not a rate estimate. Automatic context discovery
stayed disabled for both arms. Both arms include the same base project notes,
and the agent-visible difference is only the `[tool.pytest.ini_options]` block
in `workspace/pyproject.toml`. No extension, guard, acceptance gate, or
workflow hook is loaded.

The latest-snapshot test output measure in the preregistration undercounts
trials after compaction. The record reports both the preregistered measure and
the full-session measure. The sample does not support a claim that quiet
pytest improves pass rate. It does not declare a winner. A repeated fixed
sample is necessary before a rate claim.

All four trials completed with valid mechanical status, complete cleanup, and
no error block. No harness problem occurred in this screen. The local host
supplied the model, so the cloud cost is zero. The total elapsed time was 1,001
seconds.

## Scorecard and retained records

The four sanitized entries are in `scorecards/entries/` with the arm labels
`LPE5 control` and `LPE5 quiet`. The rendered page is
[docs/scorecard.md](../scorecard.md). The experiment used the Satyrn Evals
branch `experiment/lpe5-quiet-pytest` at `404b0bd`. Raw evidence stays outside
Git under the raw root and manifest that this record names.
