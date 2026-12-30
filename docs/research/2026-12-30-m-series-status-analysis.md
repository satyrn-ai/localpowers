# Medium series status report and analysis

- Date: 2026-12-30
- Status: current report after the M-03 post-fix Feature edition control.
- Purpose: report where the Medium series stands, how the controls are
  behaving, and which findings drive the next work.
- Sources: [M-02 plain Medium baseline results](2026-12-30-m02-plain-medium-baseline-results.md),
  [Easy-to-Medium transfer results](2026-12-30-easy-to-medium-transfer-results.md),
  [M-03 original results](2026-12-30-m03-feature-edition-results.md),
  [M-03 repaired results](2026-12-30-m03-repaired-control-results.md),
  [M-03 presence-repaired results](2026-12-30-m03-presence-repaired-control-results.md),
  [M-03 post-fix results](2026-12-30-m03-presence2-control-results.md),
  [compaction history fault](2026-12-30-m03-compaction-history-fault.md),
  [Bonsai presence-window repair](2026-12-30-bonsai-presence-window-repair.md),
  and [F4 compaction-vision fix](2026-12-30-f4-compaction-vision-fix.md).

## Current stack boundary

The current integration stack is Satyrn Evals `4b25636`, Satyrn Agent
`3a7a775`, and ds4-py `4f89b08`, with native `libds4.so` SHA-256
`6451555ddf64adf1aa9ba38ee310d4e6bb6026a929bc37e78484b192176c972d`
and ABI manifest SHA-256
`d9af52db69a15712231d1fce8fbb6c622196f5934718ecccbcf048d5f25b79ce`.
The deployment archive is `presence2-code-clean.tgz`, SHA-256
`919d48e29d3bb8502f4fcc0d692703f60501f6084a217dd9b7c007fe1c6815fa`.
RunPod has zero live pods.

Three separate M-03 control cohorts exist and must stay separate:

| Cohort | Stack | Valid / 4 | Passes | All checks | Valid checks | False completions | Cost |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Original M-03 | ds4-py `baed864`, native `6ea8af...` | 2 | 0/4 | 10/72 | 6/36 | 1 | `$1.91` |
| Repaired control | ds4-py `0f17468`, native `6ea8af...` | 3 | 0/4 | 19/72 | 18/54 | 2 | `$2.15` |
| Presence-repaired | ds4-py `0f17468`, native `645155...` | 2 | 0/4 | 13/72 | 5/36 | 1 | `$1.66` |
| Post-fix control | ds4-py `4f89b08`, native `645155...` | 3 | 0/4 | 6/72 | 4/54 | 1 | `$1.22` |

The original and presence-repaired blocks each had one infrastructure fault
slot. The original block had the compaction history bind fault in F2 and F3;
the presence-repaired block had the compaction-vision error in F4. Both are now
repaired. The post-fix block has 3 valid slots and 1 timeout; no compaction
fault appeared across its 26 compactions, including 15 in F4.

## Medium series position

| Item | Status | Evidence |
| --- | --- | --- |
| M-01 Qualify Medium | Complete | Qualification, validation, and fresh-worker four-prompt smoke passed; stock valid failed 0/18; Pax valid failed 1/18. |
| M-02 Plain Medium baseline | Exploratory iteration complete; final baseline separate and open | n=4 per frontend: 8/8 valid, 0/8 passes, 23/144 checks, 7/8 false completions; stock 7/72, Pax 16/72; cost `$4.65`. Feature 4 held 335,418 of 464,389 tokens and 26 of 31 compactions. |
| Easy-to-Medium transfer | Complete exploratory block; Easy bundle frozen as common base with mixed-evidence caveat | 8/8 valid, 0/8 passes; control 15/72 checks and treatment 18/72; false completions control 2/4 and treatment 4/4; treatment used about 44% fewer tokens and 45% less wall time; cost `$4.23`. |
| M-03 Feature edition | Established and controls complete on the post-fix stack | Case `agentclinic-medium-r2-feature-easy` (`d2db34d5...`). Post-fix control: 3 valid, 1 invalid timeout, 0/4 passes, 6/72 all-record checks, 4/54 valid-only, 1/4 false completions; cost `$1.22`. |
| M-03a Superpowers reference | Preparation thread launched in parallel; no paid run yet | Pinned skills, activation evidence, reference protocol, and a small first-sample design are being prepared. |
| M-04 MR-1 per-feature acceptance | Implementation thread launched in parallel; no paid run | Draft spec, docs, and plan; ordered case, loader/hash, Evals-to-Agent manifest, per-prompt gate, and per-feature evidence are being implemented. |
| M-04 MR-2 loop follow-up | Separate candidate; replay existing Harness repetition detector | Repeated successful calls observed in transfer and M-03 traces; current post-fix block again hit request or wall limits in F1, F3, and F4. |
| M-05 Localpowers workflow | Candidate after measured standalone remedies | No plugin implementation or paid run yet. |
| M-06 Localpowers vs Superpowers | Planned after M-05 and M-03a | No comparison yet. |
| H-01 Hard transfer | Planned after M-06 | No Hard control yet. |

Current estimated M-03-related spend is about `$7.0` including the local build,
below the `$8` combined M-03 cap. The Runpod daily snapshot for 2026-12-30 UTC
is `$11.997` and includes broader work. The M-02 and M-04 work needs its own
spend and sample approval.

## Findings

1. **False completion is persistent and not removed by Easy or Feature wording.**
   Post-fix F2 was a valid failed completion with 1/18 checks. Earlier Medium
   blocks found 7/8, 6/8, 2/4, and 1/4 false-completion rates in different
   cohorts. The problem remains the main quality target for MR-1.

2. **Feature 4 repeatedly holds the greatest cost and lowest correctness.**
   In the post-fix control, Feature 4 held 236,037 of 374,032 tokens, 393 of
   758 turns, and 19 of 26 compactions, and passed 0/20 checks. M-02 and the
   transfer block showed the same concentration. F2 finished quickly, but F3
   timed out and F4 hit `request_limit` during Feature 4.

3. **Loop and budget failures are now the dominant failure mode in the latest
   control.** F1 hit `request_limit` during Feature 1 after 200 turns; F3 timed
   out during Feature 4 after 180 turns; F4 hit `request_limit` during Feature
   4 after 200 turns. Previous traces showed 52 to 176 identical successful
   tool calls. This supports the separate MR-2 replay of the existing Harness
   repetition detector, not a combined acceptance/loop remedy.

4. **Easy bundle effect is mixed.** The transfer block reduced tokens, turns,
   tool calls, compactions, and wall time, but raised false completions in its
   small sample and did not improve passes. The frozen Easy bundle remains the
   common base without a quality claim.

5. **The native and compaction repairs are verified on the live stack.**
   The presence-window repair prevented the first-token bias loss and duplicate
   token; the compaction history bind fix held across the repaired controls;
   the compaction-vision fix held in post-fix F4 with 15 compactions. The F4
   record from the earlier presence-repaired control remains invalid and is not
   rewritten.

6. **Check-level outcomes are sparse.** The post-fix control passed 6/72
   checks; its main successes were one tagline check, one model-contract check,
   one seed-list check, one count check, one redirect check, and one posted-
   complaint check. Feature 4 passed 0/20. Small n and low scores limit any
   causal claim.

7. **Experimental cost is low when pods are short-lived, but capacity is the
   bottleneck.** The post-fix block cost about `$1.22`. Pod allocation often
   needed retries for capacity or cgroup v2. Running control and gate pods in
   parallel saves wall time without increasing pod-minutes for the same slots.

## Plan and open decisions

- For fast Medium iteration, use **n=1 per arm** for screens and follow with an
  overnight block at a larger preregistered n. Do not change the fixed sample
  of a block already in progress.
- Run **M-04 MR-1 implementation** and **M-03a reference preparation** in
  parallel T3 threads. No paid M-04 or M-03a slots run before their
  preregistrations and qualification are complete.
- After MR-1 qualifies, launch the M-04 control and gate arms as **two pods in
  parallel** at n=1, then scale the overnight block after the first results.
- Keep the M-02 final baseline separate; do not reuse exploratory M-02 records
  as a new baseline.
- Keep pre-fix, presence-repaired, and post-fix M-03 cohorts separate. Do not
  pool or silently overwrite their native or installed-source identities.
- Remaining technical follow-ups: diagnose the pre-existing Agent model-free
  coverage gap (97.59% gate) and macOS shell-suite `git`/`xcrun` recursion;
  decide later whether to port ds4-py `4f89b08` upstream to shrink the fork.
