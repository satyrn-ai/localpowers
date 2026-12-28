# LPE1 project facts results

- Date: 2026-12-27
- Lesson: [LPE1 Project facts and test command](../lessons/easy/lpe1-project-facts.md)
- Preregistration:
  [LPE1 project facts preregistration](2026-12-27-lpe1-project-facts-preregistration.md)
- Status: exploratory screen completed. No winner declaration.
- Base case: `agentclinic-workshop-01-complaints-board`, hash
  `b3d9f11260efe1b354a1a327a6a46ba4d38b3eacc02b96e77bdb93c12cd76372`
- Control case: `agentclinic-workshop-01-complaints-board-lpe1-control`, hash
  `4222ca343641459b8ba58aeb482871d04d0f06e61481638f5d62f412998eef44`
- Facts case: `agentclinic-workshop-01-complaints-board-lpe1-facts`, hash
  `ab6664c04b3b13c65ddea62046ac5b3f476a1da992a559ab4f769e5c6a9a8713`
- Raw root: `localpowers-evidence/lpe1-project-facts-2026-12-27` from
  `~/projects/satyrn`
- Manifest:
  `localpowers-evidence/lpe1-project-facts-2026-12-27.manifest.jsonl`, SHA-256
  `be39cd1d2f65a63f7b753494b9eeeebf43822416be809ba0a506b6cbafb107a9`,
  17,982 files

## Configuration identities

Both arms used the Phase 2 A0 v2 agent policy. The command digest and input
digest match for both arms. The arm label changes the effective configuration
digest.

| Item | Value |
| --- | --- |
| Model | `satyrn-local/ternary-bonsai-2-9b` |
| Model profile SHA-256 | `dbd52e6e4bdad767caa4ed56f5ace629c3f12b6488c13b6ee352fc1ea93957c5` |
| Host profile SHA-256 | `656b661bdcc38ecd35f992c421f525441600128b733ea1da933ebca4bde0345a` |
| Satyrn Evals | `90e0a35f3e276bc0f1fc538c3f63ad8911d4a70b` |
| Satyrn Agent | `69678b81b5df7e915589fced9b09d8fe4f62ee26` |
| ds4-py | `45170e2523988d61b88c4677aa1aea5a7a21c702` |
| Command SHA-256 | `7b61b651efd7f1e6255429c731aa88c63f3cc89d8303c0a5589d7748b95d0c88` |
| Inputs SHA-256 | `a435333852720e1d3de3f2b07ac491fdf14e23b9c0e6fa0204e375a8723543dc` |
| Control effective SHA-256 | `20cc02aae5ecefdac7488fbff84115c505e9620d5bea7e784a140f501c2486fd` |
| Facts effective SHA-256 | `d69a5e5f9e3f03c9777cf4d80c9e6a9cba758c49611a3da07bbbd3786fd5707d` |

## Fixed sample

The six trials ran in the preregistered order. The invalid trial stayed in
the sample.

| Order | Arm | Run | Outcome | Mechanical | Checks | Turns | Tokens | Compactions | Wall | Tool errors |
| ---: | --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | LPE1 control | `pydantic-evals-20261227T224349Z-c588e7` | failed | valid | 9/13 | 38 | 14,028 | 0 | 95.9s | 2 |
| 2 | LPE1 facts | `pydantic-evals-20261227T224526Z-16c7cc` | failed | valid | 9/13 | 63 | 18,819 | 1 | 164.5s | 4 |
| 3 | LPE1 facts | `pydantic-evals-20261227T224812Z-5db9f7` | sandbox_failed | invalid | 6/13 | 66 | 22,666 | 1 | 202.4s | 5 |
| 4 | LPE1 control | `pydantic-evals-20261227T225136Z-ff8a62` | failed | valid | 9/13 | 38 | 14,221 | 0 | 101.3s | 1 |
| 5 | LPE1 facts | `pydantic-evals-20261227T225318Z-320509` | passed | valid | 13/13 | 65 | 24,690 | 1 | 194.0s | 3 |
| 6 | LPE1 control | `pydantic-evals-20261227T225634Z-e6fd2b` | failed | valid | 8/13 | 36 | 13,300 | 0 | 100.3s | 1 |

The invalid facts trial had status `sandbox_failed`, mechanical status
`invalid`, and agent exit code 125. The result block has no error record. The
sandbox cleanup reported complete. The trial stays in every all-trial count.

## Arm summary

| Arm | Trials | Valid | Invalid | Passed | Valid checks | All-trial checks | Turns median | Tokens median | Wall median | Tool errors | Compactions | Guard blocks | Guard replacements | Timeout replacements |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| LPE1 control | 3 | 3 | 0 | 0 | 26/39 (66.7%) | 26/39 (66.7%) | 38 | 14,028 | 100.3s | 4 | 0 | 0 | 0 | 0 |
| LPE1 facts | 3 | 2 | 1 | 1 | 22/26 (84.6%) | 28/39 (71.8%) | 65 | 22,666 | 194.0s | 12 | 3 | 0 | 0 | 0 |

Both arms recorded 11 capability registrations per trial. No guard block,
guard replacement, or timeout replacement fired. The arm delta is exploratory.
The facts arm has one pass in three trials and two valid trials. The control
arm has no pass in three valid trials. The facts arm used more turns, tokens,
compactions, tool errors, and wall time.

The failed control checks were the two card checks, the seeded-list count, and
the scope-creep seed in trials 1 and 4. Trial 6 also failed the positional
constructor check and the timezone-aware timestamp check. The failed valid
facts trial also failed the two card checks, the seeded-list count, and the
scope-creep seed. The invalid facts trial failed the board checks and the
seeded-list checks. The passing facts trial passed all 13 checks.

## Project facts measures

The measures come from the retained session snapshots. A wrong test command is
a test command that does not use `uv run --frozen`.

| Arm | Read `AGENTS.md` | Test commands | Wrong test commands | Install commands | Live-server starts |
| --- | ---: | ---: | ---: | ---: | ---: |
| LPE1 control | 2/3 | 18 | 0 | 0 | 1 |
| LPE1 facts | 3/3 | 14 | 1 | 0 | 2 |

The control arm used `uv run --frozen python -m pytest` in all 18 test
commands. One control trial started `uv run --frozen python -m http.server 8000`
in the background. The facts arm read `AGENTS.md` in all three trials. One
facts trial ran `python3 -m pytest tests/ -v` and did not use `uv run --frozen`.
Another facts trial started `uv run --frozen python app.py` twice and probed
localhost. That trial is the invalid trial.

## Limits

The sample is three trials per arm on one case and one model profile. The
result is an exploratory screen, not a rate estimate. Automatic context
discovery stays disabled for both arms, so the model reads `AGENTS.md` only
because the case instruction names the file. The facts arm read the file in
all three trials, but the control arm also read it in two trials. The facts arm
did not remove wrong test commands or live-server starts in this small sample.
The facts arm also cost more turns, tokens, and wall time. This screen does not
support a claim that LPE1 improves pass rate or budget. A repeated fixed sample
is necessary before any rate claim.

## Harness finding

The invalid facts trial `pydantic-evals-20261227T224812Z-5db9f7` ran the agent to
exit 0 and completed grading. The Nono runner then recorded a cleanup error
and returned exit 125. The attempt record dropped `CommandResult.cleanup_error`,
so `result.json` showed `sandbox_failed` with `error: null`. The trial remains
invalid in the fixed sample. Satyrn Evals `c6cd700` preserves the agent cleanup
error in the public record as a `cleanup` error block. A re-run is not
necessary: the conclusion and fixed-sample denominator do not change, and the
result record explains the limit.

## Scorecard and retained records

The six sanitized entries are in `scorecards/entries/` with the arm labels
`LPE1 control` and `LPE1 facts`. The rendered page is
[docs/scorecard.md](../scorecard.md). The running configuration used the
Satyrn Evals experiment branch `experiment/lpe1-project-facts` at `90e0a35`.
A later commit `575729d` on that branch moves the two variants to the `lpe1`
suite so the existing workshop suite order check stays valid. The case hashes
and trial records do not change. Raw evidence stays outside Git under the raw
root and manifest that this record names.
