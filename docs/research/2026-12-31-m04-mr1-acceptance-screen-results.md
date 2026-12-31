# M-04 MR-1 per-feature acceptance screen results

- Date: 2026-12-31
- Status: n=1 per arm screen complete. Both slots are mechanically invalid and
  remain in the fixed two-slot denominator. No valid pass and no gate effect
  are claimed.
- Purpose: screen the MR-1 ordered public acceptance gate against a matched
  plain Pax control on the same acceptance case.
- Related records:
  [M-04 preregistration](2026-12-31-m04-mr1-acceptance-preregistration.md),
  [M-04 design](../specs/2026-12-30-m04-per-feature-acceptance-contract-design.md),
  [Feature acceptance contract](../feature-acceptance-contract.md),
  [M-04 plan](../plans/2026-12-30-m04-per-feature-acceptance-contract.md),
  [M-03 compaction fault](2026-12-30-m03-compaction-history-fault.md), and
  `PATHS.md`.

## Stack and evidence

| Item | Value |
| --- | --- |
| Satyrn Evals | `6c5ef59` |
| Satyrn Agent | `63c4078` |
| ds4-py | `45e4cc2` |
| Native library SHA-256 | `6451555ddf64adf1aa9ba38ee310d4e6bb6026a929bc37e78484b192176c972d` |
| ABI manifest SHA-256 | `d9af52db69a15712231d1fce8fbb6c622196f5934718ecccbcf048d5f25b79ce` |
| Archive SHA-256 | `2d57d09819a4ffc33b0845ef360143bd94dbaddab737609546690ce958744cd4` |
| Tree manifest SHA-256 | `096b04f50a617e86d1c2a2dbb4a8680e3896250330f6cbb3bf45e68aa766067b` |
| Case | `agentclinic-medium-r2-feature-easy-acceptance`, hash `b293b194...` |
| Validation smoke | `agentclinic-medium-r2-feature-easy`, one prompt, request limit 40, 300 s timeout; passed on both workers |
| Qualification | acceptance case and Feature edition passed on both workers |
| Cleanup | both pods deleted after evidence retrieval; no cleanup fault |
| Hardware | Secure RTX 4090 24 GB, EUR-IS-2, CUDA full offload on both workers |

Both workers passed setup, tree and digest verification, qualification, and the
short validation smoke before the counted slots.

## Slot results

| Slot | Arm | Status | Mechanical | Exit | Turns | Tool calls | Tokens | Compactions | Checks | Acceptance events |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- | --- |
| C1 | Plain Pax control | `stopped` / timeout | invalid | 124 | 286 | 282 | 185,704 | 14 | 3/18 | none |
| G1 | MR-1 gate | `agent_failed` | invalid | 1 | 48 | 47 | 25,166 | 1 | 4/18 | 1 check, 1 failure, 0 accepts, 1 rejection, 0 exhaustions |

C1 completed prompts 1 to 3 and timed out during prompt 4 after 1,200 seconds.
Its passed checks were `test_home_still_returns_200_and_tagline`,
`test_complaints_board_still_lists_seed_complaint`, and
`test_seed_complaint_count_is_preserved`.

G1 ran a failed public acceptance check, emitted one `goal_rejected` event,
and then hit the compaction history bind fault on its first compaction:
`compaction history does not cover the bound transcript: missing
['67a44aecdf8f445cbc1bb933f7a01e55']`. It passed the four Phase 1 home checks.
The gate accepted no completion and produced no false accept. The fault
happened before later Features and before a gate decision could be observed.

Fixed-sample passes: `0/2`. Valid slots: `0/2`. False completions: `0`.
Gate false accepts: `0`. All-record checks: `7/36`. Valid-only checks:
undefined with zero valid slots. Keep both invalid records and the fault in the
sample; do not add or replace slots.

## Cost and termination

Estimated pod compute cost is about `$0.98` for the two parallel pods, below
the `$4` cap. RunPod daily billing for 2026-12-31 is not yet closed; estimate
from pod lifetimes is about 33 minutes per pod at `$0.89/hr`.

Pods `dcwvbpn55gg6vf` (C1) and `jejh3miun8kn37` (G1) were deleted after
evidence retrieval. Pre-existing EXITED pod `shltjc2qoriuhr` was not touched.
Zero live pods remain.

Raw evidence root: `m04-mr1-acceptance-screen-2026-12-31`, `manifest.jsonl`
SHA-256
`b38acd0ca555fc4ac51b422e486e7a67a6da9770b1207188fd74c7d17bb19e7c`.
`analysis.json` records the slot details; `termination.json` records cleanup.

## Findings and next step

1. The screen did not measure the MR-1 gate effect. Both arms are invalid:
   C1 timed out in prompt 4, and G1 hit a compaction history bind fault after
   one failed acceptance check and one goal rejection.
2. The compaction bind fault is a new version of the M-03 history fault. It is
   a machine/toolchain fault, not a model quality result. Reproduce it locally
   with the ordered acceptance manifest and gate capabilities, repair it, add a
   regression test, and rerun qualification before any new paid M-04 slot.
3. Keep C1 and G1 in the fixed sample. Do not claim a pass rate, a gate effect,
   or a winner. Any retry must use a new preregistration and spend approval.
