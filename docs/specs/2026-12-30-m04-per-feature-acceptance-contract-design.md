# M-04 Per-feature acceptance contract design

- Status: implemented and qualified on Evals `6c5ef59`, Agent `63c4078`,
  and ds4-py `45e4cc2`. No paid M-04 trial is authorized until the
  preregistration is frozen.
- Date: 2026-12-30
- Cycle: proposed M-04 Address one observed failure
- Related records: [Medium remedy register](../research/2026-12-30-medium-remedy-register.md),
  [Feature acceptance contract user documentation](../feature-acceptance-contract.md),
  [M-04 plan](../plans/2026-12-30-m04-per-feature-acceptance-contract.md),
  [LP.5c acceptance verification design](2026-12-28-lp5c-acceptance-verification-design.md),
  [LP.5c results](../research/2026-12-28-lp5c-acceptance-verification-results.md),
  [Easy-to-Medium transfer results](../research/2026-12-30-easy-to-medium-transfer-results.md),
  [M-03 results](../research/2026-12-30-m03-feature-edition-results.md), and
  `ROADMAP.md`.

## Purpose and evidence

The reuse target is the persistent false-completion failure in Medium. The
agent exits with code 0 while the hidden grader finds failed checks. M-02
observed 7/8 false completions; the Easy-to-Medium transfer observed 6/8
(false completions 2/4 control and 4/4 treatment); M-03 observed a false
completion in its one valid ordinary completion (F1). The frozen Easy bundle
reduces resource use but does not remove this failure.

LP.5c already proved one public acceptance check with Harness
`RequireVerification` and `Goal` on an Easy Phase 2 case. That gate raised
fixed-sample valid passes from 2/8 to 5/8 against its matched acceptance
control, reduced false completions from 3 to 1, and exposed one gate false
accept. One limit remains for Medium: the current schema declares only one
acceptance check, while the Medium task has four ordered prompts and needs an
acceptance contract at each feature boundary.

## Scope

In scope for the future implementation:

- Case-owned public acceptance contracts ordered by prompt index for ordered
  prompt-sequence cases.
- Loader validation and case hashing for those contracts.
- Satyrn Evals passing the ordered contracts to Satyrn Agent and recording
  per-step gate evidence in public records and reports.
- Satyrn Agent applying the declared completion gate at each prompt boundary
  and clearing stale evidence between prompts.
- A Feature-edition public acceptance case variant on the frozen Easy base,
  with matched control and gate arms.
- Draft user documentation and a preregistration outline.

Out of scope:

- Exposing hidden grader files or checks to the agent sandbox.
- Changing the frozen Easy bundle `agentclinic-medium-r2-easy`, the existing
  Feature edition case `agentclinic-medium-r2-feature-easy`, its prompts,
  grader, baselines, or case hashes.
- Loop detection, tool budgets, compaction policy, model profiles, thinking
  settings, new inference engines, or Pi support.
- Repairing the M-03 compaction history bind fault. That is a prerequisite
  repair outside this design.
- A paid trial before the prerequisite repair and a fresh qualified control
  exist.

## Design

### Case declaration

Keep the existing single-check `inputs.acceptance` declaration and its
behavior for existing cases. Add an optional ordered declaration for
prompt-sequence cases:

```yaml
inputs:
  prompts: prompts
  workspace: workspace
  acceptance_steps:
    - file: acceptance/feature1_acceptance.py
      command: ["{python}", "-m", "pytest", "-q", "acceptance/feature1_acceptance.py"]
    - file: acceptance/feature2_acceptance.py
      command: ["{python}", "-m", "pytest", "-q", "acceptance/feature2_acceptance.py"]
    - file: acceptance/feature3_acceptance.py
      command: ["{python}", "-m", "pytest", "-q", "acceptance/feature3_acceptance.py"]
    - file: acceptance/feature4_acceptance.py
      command: ["{python}", "-m", "pytest", "-q", "acceptance/feature4_acceptance.py"]
```

The loader behavior is:

- Refuse both `acceptance` and `acceptance_steps` in one case.
- Require one step per prompt in sorted prompt order; refuse a count mismatch.
- Require each file below the case workspace, non-empty commands, and the
  `{python}` placeholder.
- Hash every acceptance file and the ordered declaration in `content_hash`.
- Include the acceptance files and declaration in input digests.
- Keep existing cases without acceptance declarations unchanged.

Each acceptance file checks only its feature's public contract. It must not
inspect hidden grader files. The hidden grader stays outside the agent
sandbox and remains the final oracle.

### Evals-to-Agent contract

Satyrn Evals writes one ordered acceptance manifest for a prompt-sequence run.
The manifest names, for each prompt index, the workspace-relative file path,
the approved file SHA-256, and the command token list. It passes the manifest
to Satyrn Agent with a new option and the approved manifest digest. Existing
single-acceptance flags remain unchanged.

Satyrn Agent behavior is:

1. Start the prompt sequence in the existing single sandboxed process and one
   saved conversation.
2. For prompt index `i`, select only acceptance step `i` when the gate flags
   are on.
3. Apply the `Goal` verifier at that prompt's completion boundary. Recompute
   the step file digest before the command and before acceptance. Use the
   existing 60-second check limit, two output retries, and bounded gap text.
4. On acceptance, clear the step's verification evidence before the next
   prompt. On rejection, return a concise gap that names only public check
   failure, timeout, or digest status. Stop at the first non-zero prompt as
   today.
5. Do not run later-step acceptance commands before their prompt starts, and
   do not reuse an earlier step's acceptance result for a later prompt.
6. Keep `RequireVerification` behavior compatible with LP.5c. For M-04 the
   recommended gate arm is `RequireVerification` plus `Goal`; a `Goal`-only arm
   is an open decision.

The manifest is trusted metadata outside the agent workspace, like the hidden
grader. Acceptance files are public in the workspace by design. The expected
digest is approved by the case, and a changed acceptance file fails the gate.

### Evidence and outcomes

Public records record the ordered acceptance contract in configuration and
input digests. Each `acceptance_check`, `goal_rejected`, `goal_accepted`, and
`goal_exhausted` event includes the prompt index. Metrics keep the existing
aggregate counts and add per-feature counts for opportunities, checks,
rejections, accepts, and exhaustions. The existing no-credit rule applies: a
gate earns no credit when its event count is zero or its capability is not
registered.

Goal exhaustion stays a valid failed model outcome with a completion
rejection reason. Request limits, wall limits, compaction faults, cleanup
faults, parser faults, and grader faults keep their current classification.
The hidden grader still decides passes. Record gate false accepts separately.

## Proposed comparison structure

The M-03 control is inconclusive because two of its four slots failed
mechanically with the compaction history bind fault. Before a counted M-04
trial:

1. Repair MR-3 (compaction history bind fault) and prove a fresh qualified
   M-03 control on the changed stack.
2. Create the acceptance case variant with four feature contract files and
   the ordered declaration on the Feature edition and frozen Easy base.
3. Qualify both known-good and known-broken baselines and run model-free
   checks.

The future comparison holds one acceptance case variant, the frozen Easy
bundle, model, host policy, tool allowlist, and budgets fixed. Both arms use
the same acceptance case. The control arm runs plain Pax with the gate flags
off. The gate arm runs plain Pax with the declared gate flags. Compare fixed
and valid-only passes, false completions, gate false accepts, per-feature
gate events, resource use, and invalid causes. Keep M-03 as a separate
reference; do not treat it as the same-case control. Fix the sample and cap
in a preregistration before slot 1. No paid trial is authorized by this draft.

## Acceptance criteria for the future implementation

- Existing cases without acceptance declarations keep their hashes and
  behavior.
- New ordered cases validate and hash acceptance files and order.
- Public acceptance files and hidden graders stay separated; digest changes
  fail the gate.
- Scripted model tests prove each prompt uses only its feature contract,
  clears stale evidence, rejects gaps, accepts passing output, and records
  exhaustion as a valid failed outcome.
- Public records, reports, and docs show per-feature gate events and no
  credit without an action.
- The Feature acceptance case variant qualifies on known-good and known-broken
  baselines before any paid slot.

## Open decisions

1. Use a separate ordered manifest option versus extending the existing
   prompt-sequence file format.
2. Use the four-step declaration above versus one final all-feature check.
3. Use `RequireVerification` plus `Goal` as the gate arm or `Goal` alone.
4. Set the future sample size, cap, and cleanup for the M-04 comparison after
   the prerequisite repair and fresh M-03 control.
