# E-03 LP.5c corrections

- Date: 2026-12-29
- Status: complete. The five LP.5c review corrections are closed. The original
  samples, slot 1 erratum, original result files, decision rule, and positive
  verdict did not change.
- Related records: [LP.5c results](2026-12-28-lp5c-acceptance-verification-results.md),
  [LP.5c preregistration](2026-12-28-lp5c-acceptance-verification-preregistration.md),
  [LP.5c spec](../specs/2026-12-28-lp5c-acceptance-verification-design.md), and
  [acceptance verification guide](../acceptance-verification.md).
- Satyrn Evals revision: `400066d`
- Satyrn Agent revision: `30171e0`
- Fresh verification evidence root: `localpowers-evidence/e03-lp5c-corrections-2026-12-29`
- Evidence manifest: `localpowers-evidence/e03-lp5c-corrections-2026-12-29.manifest.jsonl`, SHA-256 `48eda420b67821d246641a58da5f2b3653ade69645aeeff98595bf264bfc03f7`

## 1. Goal exhaustion classification

The Satyrn Agent acceptance hooks now emit `goal_exhausted` only for an
`OutputRetriesExceeded` error with `last_cause == "model_retry"` and the fixed
Goal output retry budget. A parser fault, request-limit fault, wall-limit
fault, cleanup fault, grader fault, or unrelated model fault no longer becomes
a Goal exhaustion.

Tests cover genuine exhaustion, rejection followed by success, and rejection
followed by an unrelated `UnexpectedModelBehavior` fault. The unrelated fault
emits `goal_rejected` once and no `goal_exhausted` event, so Satyrn Evals keeps
the trial `agent_failed` and mechanically invalid. Existing Satyrn Evals tests
prove that wall-limit and cleanup faults keep their invalid classifications,
and that a valid `goal_exhausted` record is a valid failed completion.

Verification: `tests/e2e/model_free/test_acceptance.py` passed 16 tests.
Satyrn Evals `tests/test_acceptance_verification.py` and
`tests/test_attempt_status.py` passed.

## 2. Slot 18 narrative

The LP.5c results record now states the trace order. In slot 18, the first
public acceptance check passed and Goal accepted at event 305. The only
`verification_redirect` followed at event 306. A second acceptance check
passed and Goal accepted after the redirect. The redirect did not repair a
failed public check or a defect.

The original result numbers and the recorded verdict stay unchanged.

## 3. Digest separation and preflight identity

Each Satyrn Agent `acceptance_check` event now records three distinct digests:

- `approved_sha256`: the approved check digest from the launch declaration.
- `acceptance_sha256_before`: the actual check digest before that command.
- `acceptance_sha256_after`: the actual check digest after that command.

Satyrn Evals copies these fields into the public trace. Each new public record
also holds `workspace.launch_sha256` and `workspace.final_sha256`, the launch
and final workspace digests, and writes matching
`workspace-launch.sha256` and `workspace-final.sha256` artifacts. The record
schema gains the optional workspace digest block. Old records remain valid.

Satyrn Evals `preflight-identity` generates the launch identity from the
qualified manifest and loaded case data. The new test
`test_preflight_identity_matches_the_lp5c_acceptance_case` compares its output
with the manifest case hash, the instruction artifact hash, and the acceptance
input digest before a future slot starts. Localpowers runner uses the same
generated identity and compares every completed record with it. The slot 1
erratum and original result remain unchanged.

Verification: Evals full suite passed 805 tests and 34 subtests, 22 skipped.
The record schema test passed. A generated preflight identity for the r2 case
is saved in the fresh evidence root.

## 4. Public-check contract difference

A new case revision fixes the slot 5 contract difference:
`agentclinic-workshop-01-complaints-board-lp5c-acceptance-r2`, case hash
`d1e0491ca6712205d93b6bd7b700f8bce3212fcde767c8fb8b0d1c7c0a0bab55`.
The old case stays unchanged for historical comparison.

The r2 public acceptance check loads `models.py` by file path with an isolated
module name, the same file identity that the hidden grader uses. It does not
import a `models` package by module name. A regression fixture holds both
`models.py` and `models/__init__.py`. With the old public check, the shadow
package passed; with the r2 check, the public check fails that fixture. The
known-good baseline passes and the known-broken baseline fails. The hidden
grader stays independent.

The r2 acceptance check SHA-256 is
`5b0fdf72e1413512f1b2b81ee8d533150318e7c4e0f3e068ddd4dc92acfc4eb1`.
The r2 acceptance command SHA-256 is
`88736811bf2956858a5c0ef091c53d146165f5079573d39630d56fad1d6ca1d9`.
`satyrn-evals qualify --case agentclinic-workshop-01-complaints-board-lp5c-acceptance-r2`
passed.

## 5. Public account identifier and missing evidence

The owner account identifier was removed from the public LP.5c
preregistration. The approval evidence stays in the case manifest. The
original LP.5c review and build logs were not found in the raw root or the
preflight directory. They are recorded here as missing and are not
reconstructed. Fresh verification logs for this repair are kept in the
evidence root listed above.

## Verification summary

- Satyrn Evals tests: 805 passed, 22 skipped, 34 subtests passed.
- Satyrn Evals quality gate: passed.
- Satyrn Evals strict site build: no issues.
- Satyrn Agent acceptance tests: 16 passed.
- Satyrn Agent quality gate: passed.
- LP5c acceptance r2 qualify: passed.
- Public-check regression fixture: known-good passed, known-broken failed, and
  the `models.py` plus `models/` shadow fixture failed.
- Localpowers quality gate and strict site build: passed.

## Dated correction (2026-12-29)

This correction reopens only the Goal exhaustion classification part of E-03.
Items 2 through 5 stay closed. The original LP.5c sample, slot 1 erratum,
public records, validity, costs, decision rule, and positive verdict do not
change.

At Satyrn Agent `30171e0`,
`src/satyrn_agent/capabilities/acceptance.py:391-403` examines the shared
output limit, last cause, and prior rejection. Pydantic AI shares the limit
across output failures. A scripted review used the installed Agent
capabilities, a streaming Pydantic AI FunctionModel, a failing public command,
and two permitted output retries. No live model ran. The observed event counts
follow.

| Scripted responses | Goal rejections | Emitted `goal_exhausted` | Required disposition |
| --- | ---: | --- | --- |
| Three rejected answers | 3 | Yes | Genuine Goal exhaustion |
| Two empty responses, then one rejected answer | 1 | Yes | Mixed causes, invalid |
| Rejected answer, empty response, rejected answer | 2 | Yes | Mixed causes, invalid |
| Rejected answer, then two empty responses | 1 | No | Preserve the non-Goal failure |

The required fix attributes each consumed output retry and terminal refusal to
its source within the current run. Emit `goal_exhausted` only when Goal
accounts for the complete exhaustion. Preserve unknown and mixed causes as
agent failures. Test another output validator, rejection followed by success,
parser and request failures, and state reset between prompts. Assert the event
sequence, exit status, and resulting Satyrn Evals public record. Keep both
flags off by default. LP.5c had zero Goal rejections. This classifier defect
did not determine the historical verdict.

Implementation note: Satyrn Agent `be15c7b` and Satyrn Evals `06f38fd`
implement this classification repair in the local integration worktrees.
Formal review and upstream delivery remain open. The sample, public records,
validity, costs, decision rule, and positive verdict remain unchanged.

Regrades stay separate from original scores. A regrade keeps the original
public record, original validity, and original costs. Do not count a regrade
as a new trial. Report missing submissions explicitly.
