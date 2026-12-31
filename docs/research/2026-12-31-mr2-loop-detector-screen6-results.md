# MR-2 loop detector screen 6 results

- Date: 2026-12-31
- Status: complete. One valid control slot and one invalid treatment slot stay
  in the two-slot denominator. No detector effect claim is made.
- Purpose: rerun the matched control/treatment screen on ds4-py `9a85927` after
  the screen 5 post-compaction baseline/nudge binder repair.
- Related records:
  [screen 6 preregistration](2026-12-31-mr2-loop-detector-screen6-preregistration.md),
  [screen 5 results](2026-12-31-mr2-loop-detector-screen5-results.md),
  [screen 5 local reproduction and repair](2026-12-31-mr2-loop-detector-screen5-results.md#local-reproduction-and-repair),
  and [overnight work plan](2026-12-31-overnight-work-plan.md).

## Results

| Slot | Arm | Status | Mechanical | Exit | Outcome reason | Detections / nudges | Turns | Tool calls | Tokens | Compactions | Checks | Wall time |
| --- | --- | --- | --- | ---: | --- | --- | ---: | ---: | ---: | ---: | --- | ---: |
| C1 | Control (`DS4_PAX_DETECT_LOOPS=0`) | `failed` | valid | 0 | none (false completion) | 0 / 0 | 162 | 158 | 92,164 | 6 | 6/18 | 575.930 s |
| T1 | Treatment (default enabled) | `agent_failed` | invalid | 1 | none | 0 / 0 | 38 | 34 | 17,510 | 4 | 1/18 | 449.030 s |

The control ran to completion with exit 0 and no error, but it failed its
checks. It is a false completion. Its token split was 65,059 input and 27,105
output. The treatment token split was 10,831 input and 6,679 output.

The treatment failed with a context reserve error. This fault is not a binder
fault. The invalid slot stays in the fixed two-slot denominator, and there is
no replacement slot.

## Treatment fault

In T1, a reserve compaction left `old_tokens=20479` and `new_tokens=20479`
with 429 generated tokens. The next reserve request then reported
`context reserve reached with 1 token(s) needed and no room was made`. This is
a new reserve/compaction failure. It is not the repaired post-compaction
baseline/nudge binder fault from screen 5.

## Validation gate

Both workers passed setup, archive digest verification, the 1,848-entry tree
manifest check, both case qualifications, and the short validation smoke.
Both validation smokes were mechanically valid with CUDA full offload,
complete cleanup, and matching case, model, host profile, and model profile
identities. Both workers used archive SHA-256
`4e795353ab6bbe0381ddc083ef13708bd01e5f844652436f5bdbaf565bce194b`.

## Summary

Fixed-sample passes: `0/2`. Valid slots: `1/2`. All-record checks: `7/36`.
Valid-only checks: `6/18`. False completions: `1`.

The saved trace and session evidence has no detector or nudge events in either
slot. Observable detections are `0/0` and observable nudges are `0/0`. The
detector event observability gap remains. Do not infer detections from
behavior. This screen makes no detector effect claim.

## Cost and cleanup

The RunPod billing total for 2026-12-31 UTC was `$10.0831858741`, which
includes other day activity. The estimated screen 6 block compute cost was
about `$0.5563` for 0.625 pod-hours, below the `$4` cap.

W1 pod `f0gkp4vvermnb2` at host `81.27.69.177` port 25018 was created at
`2026-12-31T12:45:36.837Z` and deleted at `2026-12-31T13:04:57.352Z`. W2 pod
`dgzpm77893bskd` at host `81.27.69.177` port 23690 was created at
`2026-12-31T12:46:17.400Z` and deleted at `2026-12-31T13:04:27.029Z`. Both
pods were deleted. Zero live pods remain. The pre-existing exited pod
`shltjc2qoriuhr` was not touched and was absent on account reads.

Raw evidence root: `mr2-loop-detector-screen6-2026-12-31`, manifest SHA-256
`a91f6cd92b927644933e8e5fc3228e43c3a3674462ae4509da47e986d1200700`
(19 entries including `analysis.json`). Worker archives:
`worker-1/archive.tgz` (2,237,773 bytes, SHA-256
`52d106fd34bfb6f87552e91316bb6a284ac40ece6b146255d54572d5a7341ca8`) and
`worker-2/archive.tgz` (1,703,849 bytes, SHA-256
`894b1308f95dbda0cb3daedcc9dc89b30bafa649d61db34bd867717eb4e47b12`).

## Local repair

The T1 fault was reproduced locally with the regression test, with no GPU or
RunPod spend. A reserve compaction rendered an identical-length summary
replacement (`old_tokens == new_tokens == 20479`, 429 generated tokens) and
committed it. `LLMCompaction` did not treat a non-shrinking replacement as
noop. `ReserveSettlement` ignored `RoomResult.made_room == False` and accepted
an exact fit or resumed with zero slots. Stall detection compared only the
prior post-recovery state.

ds4-py `7412ddb` makes reserve and tool-result compaction treat a non-shrinking
replacement as noop. It does not commit or emit `compacted` for that
replacement. Reserve recovery requires `room.made_room` and detects zero
progress against both pre-recovery and prior post-recovery states. Existing
invariants and `ContextExhausted` remain.

Regression test
`tests/agent/test_compaction_stream.py::test_reserve_compaction_that_frees_nothing_does_not_commit_or_resume`
failed before the fix and passes after the fix. ds4-py suite: 3,370 passed,
23 skipped; `prek` passed. Evals `a2a5e2a` pins the new ds4-py commit in
`integration/agentclinic-bonsai9b.lock.json`.

Screen 6 T1 stays invalid and unchanged in the two-slot denominator. No GPU was
used for this repair. The next step is a fresh archive and a preregistered
screen after review.
