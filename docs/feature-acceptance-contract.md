# Feature acceptance contract

> Implemented M-04 design. Do not use these options on a paid trial until the
> M-04 preregistration is frozen and approved.

The Feature acceptance contract is a proposed extension of
[acceptance verification](acceptance-verification.md) for ordered prompt
sequences. Each prompt has its own public acceptance check. The completion gate
uses only the check for the active feature.

## Why this exists

Medium trials show a persistent false-completion problem. The agent can finish
with exit code 0 while the hidden grader finds failed checks. The frozen Easy
bundle reduces cost but does not remove this failure.

LP.5c proved a public acceptance gate on an Easy Phase 2 case. It used one
public check for one prompt. A Medium Feature edition has four prompts, so it
needs four public contracts and a gate at each prompt boundary.

## Proposed case declaration

A case with `inputs.prompts` can declare `inputs.acceptance_steps`:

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

Each file checks the public contract for the feature with the same index. The
loader checks the file paths, commands, and prompt count. The case hash and
input digest include the files and the declaration. Existing single-check
`inputs.acceptance` cases keep their behavior.

## Completion behavior

The gate arm turns on the public acceptance policy with the declared contract.
At the end of a prompt:

- The verifier starts only that prompt's acceptance command.
- The verifier checks the approved file digest before and after the command.
- A passing command accepts the output; a failure, timeout, or digest mismatch
  rejects it with a short public gap.
- The agent gets a bounded retry count. If retries run out, the run records a
  Goal exhaustion.
- The next prompt does not reuse the earlier prompt's check result.

The hidden grader stays outside the agent sandbox. A gate acceptance does not
make a trial pass; the hidden grader still decides the trial result.

## Trust boundary and limits

Public acceptance files are visible and editable by the agent. The approved
digest comes from the case and fails the gate if the file changes. Hidden
grader files stay hidden.

The proposed gate is for Satyrn Agent through Satyrn Evals. Pi is not included.
The frozen Easy bundle, prompts, grader, and baselines are not changed. The
proposal does not add a loop guard, model profile, thinking setting, or
compaction policy.

## Status and records

- [Design spec](specs/2026-12-30-m04-per-feature-acceptance-contract-design.md)
- [Plan](plans/2026-12-30-m04-per-feature-acceptance-contract.md)
- [Medium remedy register](research/2026-12-30-medium-remedy-register.md)

Before any paid run, the compaction history bind fault from M-03 must be
repaired and a fresh qualified M-03 control must exist on the changed stack. A
separate preregistration must fix the sample, cap, and decision rule.
