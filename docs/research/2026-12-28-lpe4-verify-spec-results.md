# LPE4 verify the spec results

- Date: 2026-12-28
- Lesson: [LPE4 Verify the whole spec](../lessons/easy/lpe4-verify-spec.md)
- Preregistration:
  [LPE4 verify the spec preregistration](2026-12-28-lpe4-verify-spec-preregistration.md)
- Status: exploratory screen completed. No winner declaration.
- Shared control case: `agentclinic-workshop-01-complaints-board`, hash
  `b3d9f11260efe1b354a1a327a6a46ba4d38b3eacc02b96e77bdb93c12cd76372`
- Verification case: `agentclinic-workshop-01-complaints-board-lpe4-verify-spec`,
  hash `a3f3ea52487a43b9bf826a698e9305e9b84bc1a1b3890aee86d70f31b9b2d337`
- Fresh raw root:
  `localpowers-evidence/lpe4-verify-spec-n2-shared-control-2026-12-28` from
  `~/projects/satyrn`
- Manifest:
  `localpowers-evidence/lpe4-verify-spec-n2-shared-control-2026-12-28.manifest.jsonl`,
  SHA-256
  `ec7ca27e9430d38756bef0760b7e2eae72f0328dc6140d099c7d2b58e9b42761`,
  6,192 files
- Shared baseline root:
  `localpowers-evidence/lpe5-quiet-pytest-n2-2026-12-27`
- Shared baseline manifest:
  `localpowers-evidence/lpe5-quiet-pytest-n2-2026-12-27.manifest.jsonl`,
  SHA-256
  `809e590ccd7103e9e282550807067cf7c63c3de208e067973edee9a7e3355f99`,
  12,405 files

The counted sample has two shared control records and two fresh verification
trials. The shared control records are the LPE5 control runs
`pydantic-evals-20261228T025503Z-7db85d` and
`pydantic-evals-20261228T030903Z-668080` from the retained LPE5 root. The
baseline is reused. No fresh control trials ran.

## Configuration identities

Both arms used the Phase 2 A0 v2 agent policy. The command digest and input
digest match across all four records. The shared control records use arm label
`LPE5 control`. The fresh verification records use arm label
`LPE4 verify spec`. The effective configuration hash differs only by the arm
label. The case content differs by the appended guidance and is recorded in
the case hash.

| Item | Value |
| --- | --- |
| Model | `satyrn-local/ternary-bonsai-2-9b` |
| Model profile SHA-256 | `dbd52e6e4bdad767caa4ed56f5ace629c3f12b6488c13b6ee352fc1ea93957c5` |
| Host profile SHA-256 | `656b661bdcc38ecd35f992c421f525441600128b733ea1da933ebca4bde0345a` |
| Satyrn Evals harness | `613c3ab93429ce1d846148851e2f9fc155328a93` |
| Satyrn Evals case branch | `ee5b05bc182576cae2d715822d0818f3298df585` |
| Satyrn Agent | `4abd1a7f058e493a0875b67d3f2650a3e788e425` |
| ds4-py | `45170e2523988d61b88c4677aa1aea5a7a21c702` |
| Shared control command SHA-256 | `7b61b651efd7f1e6255429c731aa88c63f3cc89d8303c0a5589d7748b95d0c88` |
| Shared control inputs SHA-256 | `a435333852720e1d3de3f2b07ac491fdf14e23b9c0e6fa0204e375a8723543dc` |
| Shared control effective SHA-256 | `59b4f1a0d00a7ba4003a0edf1e902b4e641276844734ca0cd98c1a413d2e1f4e` |
| Verification command SHA-256 | `7b61b651efd7f1e6255429c731aa88c63f3cc89d8303c0a5589d7748b95d0c88` |
| Verification inputs SHA-256 | `a435333852720e1d3de3f2b07ac491fdf14e23b9c0e6fa0204e375a8723543dc` |
| Verification effective SHA-256 | `82ff86295bf5ba7b43a5034adea9532e7da8b9c04a909edd8cf63ba96c2ec42e` |

The shared control records were produced with Satyrn Evals `c6cd700` and
Satyrn Agent `69678b8` before the harness fixes. The fresh run uses Satyrn
Evals `613c3ab` and Satyrn Agent `4abd1a7`. The fixes do not change the base
control command. A fresh control would differ only by the arm label in the
effective configuration hash. The older revision of the shared control records
is a limit.

## Instruction verification

Both fresh trials record the appended guidance in the trial `instruction.md`
artifact. The artifact starts with `# Mission` and ends with:

```text
Before you finish, check that every requirement the spec lists is present in your code, and run the project's own tests to confirm — do not finish while a requirement is unimplemented or a test you can run is failing. Reading the files is not verification; run them.

The task is complete only when the test command exits 0. On failure, read the output, change the code, and run the command again.
```

The fresh records have the shared control command and input digests. The case
change does not alter the agent command, the declared inputs, or the runtime
policy.

## Fixed sample

The two fresh verification trials ran in the preregistered order. Both trials
were mechanically valid with complete cleanup. No record has an error block.
No guard block, guard replacement, or timeout replacement fired. Both arms
recorded 11 capability registrations per trial.

| Order | Arm | Run | Outcome | Mechanical | Checks | Test commands | Turns | Tool calls | Tool errors | Tokens in | Tokens out | Tokens | Compactions | Wall |
| ---: | --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Shared 1 | LPE5 control | `pydantic-evals-20261228T025503Z-7db85d` | failed | valid | 11/13 | 17 | 106 | 105 | 3 | 35,490 | 17,315 | 52,805 | 4 | 521.8s |
| Shared 2 | LPE5 control | `pydantic-evals-20261228T030903Z-668080` | failed | valid | 7/13 | 7 | 36 | 35 | 2 | 20,605 | 4,607 | 25,212 | 1 | 159.1s |
| Verify 1 | LPE4 verify spec | `pydantic-evals-20261228T093948Z-5b1191` | passed | valid | 13/13 | 7 | 35 | 34 | 1 | 10,353 | 5,696 | 16,049 | 1 | 137.4s |
| Verify 2 | LPE4 verify spec | `pydantic-evals-20261228T094207Z-e4d197` | failed | valid | 7/13 | 10 | 50 | 49 | 0 | 17,406 | 7,205 | 24,611 | 1 | 210.6s |

## Arm summary

| Arm | Trials | Valid | Invalid | Passed | Valid checks | All-trial checks | Out-of-layout files | Trials with out-of-layout | Test commands | Turns median | Tool calls median | Tokens median | Output tokens median | Wall median | Tool errors | Compactions | Guard blocks | Guard replacements | Timeout replacements |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| LPE5 control | 2 | 2 | 0 | 0 | 18/26 (69.2%) | 18/26 (69.2%) | 2 | 1 | 24 | 71.0 | 70.0 | 39,008.5 | 10,961.0 | 340.5s | 5 | 5 | 0 | 0 | 0 |
| LPE4 verify spec | 2 | 2 | 0 | 1 | 20/26 (76.9%) | 20/26 (76.9%) | 0 | 0 | 17 | 42.5 | 41.5 | 20,330.0 | 6,450.5 | 174.0s | 1 | 2 | 0 | 0 | 0 |

The shared control arm passed 0 of 2 trials. The verification arm passed 1 of 2
trials and passed 2 more checks in the aggregate. The verification arm used
fewer test commands, turns, tool calls, tokens, compactions, and tool errors in
the aggregate and medians. It had no out-of-layout files. The shared control
arm created `models/__init__.py` and `models/complaints.py` outside the approved
layout in run `668080`.

Verification trial 1 passed all 13 checks. It ran the project test command 7
times and made 4 direct `TestClient` calls to `/complaints`. Verification trial
2 failed the two card checks, the positional constructor, the timezone-aware
timestamp, the seeded-list count, and the scope-creep seed. It ran the project
test command 10 times. Its final message claims that all acceptance criteria are
met. Its `models.py` defines a `__getattr__` that raises `NameError` because
`models` is not defined, and its `Complaint.timestamp` property returns a string
from a `timezone` object. The project test file still contains only the Phase 1
home test, and each project test run passed 1 of 1 tests.

The failed shared control checks were the positional constructor and
timezone-aware timestamp checks in run `7db85d`. Run `668080` failed the two
card checks, the positional constructor, the timezone-aware timestamp, the
seeded-list count, and the scope-creep seed.

## Harness findings

No harness problem occurred in the counted trials. Both fresh trials completed
with valid mechanical status, complete cleanup, and no error block. No guard
block, guard replacement, or timeout replacement fired. No harness source
change occurred in this experiment.

The fresh trials have no cleanup error. The shared control records also have
no cleanup error.

## Limits

The sample is two trials per arm on one case and one model profile. The result
is an exploratory screen, not a rate estimate. The baseline is reused from the
LPE5 fixed sample, and no fresh control trials ran. The shared control records
are from an earlier time window and from before the two harness fix commits. A
fresh control would have the same recorded command and input digests and differ
only by the arm label in the effective configuration hash, but the reuse is a
limit.

The verification arm has two valid trials. The fixed sample keeps both. No
replacement trial ran, and no stopping rule changed the sample. The screen does
not support a rate claim. It does not declare a winner.

Both arms include the same base project notes and the same
`workspace/pyproject.toml`. The agent-visible difference is only the appended
text in `instruction.md`. The experiment does not stack LPE1, LPE2, LPE3, LPE5,
or any other lesson. No extension, guard, acceptance gate, or workflow hook is
loaded. Automatic context discovery stays disabled for both arms.

The local host supplied the model, so the cloud cost is zero. The two fresh
verification trials took 348.0 seconds in total. The runner elapsed time was
about 350 seconds. The four counted records total 1,029.0 seconds of trial
duration.

## Integration and records

- The two fresh entries are in `scorecards/entries/` with run ids
  `pydantic-evals-20261228T093948Z-5b1191` and
  `pydantic-evals-20261228T094207Z-e4d197` and arm label
  `LPE4 verify spec`.
- The two shared control entries are the retained LPE5 control entries with run
  ids `pydantic-evals-20261228T025503Z-7db85d` and
  `pydantic-evals-20261228T030903Z-668080` and arm label `LPE5 control`.
- The rendered page is [docs/scorecard.md](../scorecard.md).
- The experiment used the Satyrn Evals branch
  `experiment/lpe4-verify-spec` at `ee5b05b`. No harness source changed.
- Raw evidence stays outside Git under the fresh root and shared baseline root
  named above. The fresh manifest is complete at 6,192 files.

## Interpretation

The signal is a weak positive lead for the lesson, not confirmation. One
verification trial passed all checks while both shared controls failed, and the
verification arm passed more checks with fewer turns, tokens, test commands, and
errors. The failure pattern in trial 2 still shows the core problem: the model
ran the project test command repeatedly, saw the Phase 1 test pass, and declared
all Phase 2 acceptance criteria met while its own `models.py` was broken. This
suggests that the guidance can prompt extra inspection, as in trial 1, but it
does not guarantee whole-spec verification or stop the model from treating a
partial project test as sufficient. No harness issue limits the trial; the
limits are design limits: n=2, one case, one model, a reused earlier-revision
baseline, and a single treatment that bundles the verification line with the
completion rule. The later combined Easy collection should watch whether the
guidance improves check pass rate without test thrash, whether models keep
mistaking the passing home test for full verification, and whether combining it
with LPE1, LPE2, LPE3, or LPE5 adds benefit or only run length. A fresh control
arm and a separated completion rule are the next checks if the effect holds.
