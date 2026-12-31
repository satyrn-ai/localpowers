# Overnight work results (2026-12-31 UTC)

- Window: started about 02:00 UTC under the owner's 8-hour GPU
  pre-authorization with a `$20` cap. Further GPU blocks stopped at about
  07:15 UTC after a recurring compaction binder fault; zero live pods remain.
- Purpose: complete M-04 MR-1 evidence, repair observed faults, and prepare
  MR-2 and M-05 without pushing or filing GitHub issues.
- Related records:
  [overnight work plan](2026-12-31-overnight-work-plan.md),
  [M-04 confirmation results](2026-12-31-m04-mr1-acceptance-confirmation-results.md),
  [MR-2 screen 4 results](2026-12-31-mr2-loop-detector-screen4-results.md), and
  [M-05 readiness notes](2026-12-31-m05-workflow-readiness.md).

## Blocks completed

| Block | Valid / slots | Fixed passes | All checks | Estimated cost | Outcome |
| --- | ---: | ---: | ---: | ---: | --- |
| M-04 rerun (ds4-py `bae2371`) | 1/2 | 0/2 | 6/36 | `$0.73` | C1 valid failed 6/18 false completion; G1 invalid retry-feedback binder fault |
| M-04 fixed screen (ds4-py `c22e0a4`) | 1/2 | 0/2 | 4/36 | `$0.73` | G1 valid failed 4/18 with one rejection; C1 invalid `ClearToolResults` note-count fault |
| M-04 cleared-note aborted block | 0 started | 0 | 0 | about `$0.05` | stopped at worker preflight; host lacked cgroup v2 |
| M-04 cleared-note screen 2 | 0/2 | 0/2 | 1/36 | `$0.85` | C1 invalid bound merged-request fault; G1 invalid project-Python and retry-budget faults |
| M-04 cleared-note screen 3 | 2/2 | 0/2 | 1/36 | `$0.69` | both valid failed; G1 ran a real acceptance check and rejected it |
| M-04 larger-n confirmation | 6/8 | 0/8 | 33/144 | `$3.10` | control 3/4 valid, 23/72 checks, 2 false completions; gate 3/4 valid, 10/72 checks, 0 false completions, 13 acceptance checks/5 rejections; C2 timeout and G3 verifier symlink fault invalid |
| MR-2 loop screen 3 | 1/2 | 0/2 | 4/36 | `$0.55` | T1 valid parser_error 2/18; C1 invalid compaction binder fault; no nudge observed |
| MR-2 loop screen 4 | 0/2 | 0/2 | 4/36 | `$0.60` | both slots invalid compaction binder faults (52 and 71 turns) |

The confirmation block remains the primary larger-n result. Its invalid slots
stay in the fixed eight-slot denominator. The M-04 gate recorded real public
acceptance executions and rejections but did not improve passes or checks in
the valid slots; no winner claim is made.

## Repairs landed

- ds4-py `c22e0a4`: ignore transient Pydantic `_FrameworkAdded` framing notes in
  compaction projection.
- ds4-py `a3bc941`: normalize cleared-tool-results note counts during unkeyed
  recovery.
- ds4-py `1d17b2b`: rejoin separate canonical requests to a bound merged request
  and keep cleared-note keys during normal request keying.
- Agent `25b9154`: run acceptance checks with the seeded project interpreter
  from `UV_PROJECT_ENVIRONMENT`, and match Goal exhaustion to the host output
  retry budget.
- ds4-py `e895aa9` and `2fcaff0`: enable the built-in `detect_loops` nudge in
  minimal Pax by default and add the `DS4_PAX_DETECT_LOOPS` control toggle.
- Evals `ed16726`: omit workspace symlinks from verifier snapshots without
  following them.
- ds4-py `f1e3bc9`: recover a stale-key opening request during bound-merge
  recovery.
- Localpowers: per-slot counted timeout and per-slot environment variables in
  `worker-batch.py`.

Final local test state: ds4-py 3,367 passed and 23 skipped; Satyrn Agent 915
passed and 35 skipped; Satyrn Evals 942 passed, 28 skipped, and 98 subtests;
Localpowers 73 passed. `prek` passed on each changed repository.

## Open blockers and findings

- **Compaction binder reliability:** Even after the requested repairs, longer
  runs still hit `compaction history does not cover the bound transcript` in
  the Pydantic compaction/Pax Coder path. MR-2 screen 4 failed on both arms at
  52 and 71 turns with one and two compactions. Stop paid long-run blocks until
  these binder cases are reproduced locally and repaired. The current failure
  occurs at `before_compact reason tool_result` after earlier compactions.
- **Verifier symlink handling in the confirmation archive:** G3 in the
  confirmation block was `grader_failed` because an agent-created workspace
  `venv` contained a symlink. Evals `ed16726` repairs future archives; G3 stays
  invalid in the original block. Its four public goal accepts and two
  rejections are recorded but do not count as hidden grading.
- **No MR-2 intervention evidence:** screens 3 and 4 yielded no valid treatment
  opportunity and no observed nudge. Do not claim a detector effect.
- **M-03a reference remains incomplete:** no compliant preregistered
  Superpowers reference trial exists. M-06 still depends on one.
- **M-05 planning:** required Add Complaint fixture, plugin packages, and local
  scripted proof remain to be built before paid M-05 slots.

## Cost and cleanup

Estimated block compute costs sum to about `$7.25` (excluding short-lived
preflight retries). The RunPod billing snapshot for 2026-12-31 UTC at about
07:12 UTC reports `$7.38` account total for the day, below the `$20` overnight
cap. All temporary and counted pods were terminated; `list_pods` returned no
live pods. The pre-existing EXITED pod `shltjc2qoriuhr` was not touched. No push
or GitHub issue was made.
