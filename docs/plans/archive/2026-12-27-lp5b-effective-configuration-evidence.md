# LP.5b Effective configuration and intervention evidence plan

**Goal:** Record explicit arm and effective configuration identity, effective
arguments and input hashes, capability registration, and guard and timeout
interventions in the trial record and scorecard.

**Design:** [LP.5b effective configuration evidence design](../../specs/2026-12-27-lp5b-effective-configuration-evidence-design.md)

- Status: closed
- Date: 2026-12-27
- Cycle: LP.5b Effective configuration and intervention evidence

## Tasks

- [x] Add Phase 2 grader regression fixtures in Satyrn Evals and record them
  in the consolidated review.
- [x] Write the Localpowers ADR, spec, user documentation draft, and plan.
- [x] Add the ds4-py `CapabilityAgentExtension` composition seam and tests.
- [x] Move Satyrn Agent input composition to the seam with a fallback for the
  pinned ds4-py. Emit configuration, capability, guard, and timeout events.
- [x] Add the Satyrn Evals `configuration` block, `--arm`, effective command
  and input digests, event mapping, metrics, report grouping, and tests.
- [x] Update the Satyrn Evals and Satyrn Agent user guides.
- [x] Update the Localpowers scorecard schema, exporter, renderer, and tests.
  Regenerate `docs/scorecard.md` from the retained entries without changing
  the arm labels.
- [x] Update the Localpowers learning center, glossary, roadmap, PATHS, and
  research record.
- [x] Run the ds4-py, Satyrn Agent, Satyrn Evals, and Localpowers quality
  gates, unit tests, and strict site build.
- [x] Merge the feature branches into the local integration worktrees and
  record the final commits. Do not push.

## Result

Satyrn Evals `3021b39`, Satyrn Agent `69678b8`, and ds4-py `45170e2` are
merged into their local integration worktrees. The public record and scorecard
record the arm, effective configuration, command and input digests, capability
registration, and intervention counts. The Phase 2 grader regression fixtures
are at Satyrn Evals `d92eb36`. The retained 16 entries were exported with
schema version 3 and keep their arm labels. No new trial ran and no
comparative claim is made. The Satyrn Agent ds4-py pin remains at `fb813a8`
until the ds4-py commit is published.
