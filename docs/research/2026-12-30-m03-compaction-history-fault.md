# M-03 compaction history bind fault

- Date: 2026-12-30
- Status: open infrastructure fault; recorded from M-03 F2 and F3.
- Evidence: `localpowers-evidence/m03-feature-edition-2026-12-30`, worker-2
  and worker-3 archives; manifest SHA-256
  `1bc57b1f7d5da7d88a3a08eebb60550b4231c2d0808bee7a0f6315ea4dbed71a`.
- Related: [M-03 results](2026-12-30-m03-feature-edition-results.md) and
  [Medium remedy register](2026-12-30-medium-remedy-register.md) MR-3.

## Observation

M-03 F2 and F3 ended mechanically invalid with `status: agent_failed`, agent
exit code 1, no `outcome_reason`, and no `error` field in the public result.
Both runs had completed several prompts and several compactions.

The agent stderr in both archives records:

```text
compaction history does not cover the bound transcript: missing
['ec4969bdc574402f81cc033e87b8e461'] from [...]   # F2
['c03bb9ca72ec411599d19b252e895983'] from [...]   # F3
```

F2 failed during Feature 4 after entering it; F3 failed during Feature 3.
F2 worker metadata shows `slots_rc` F2=1. F3 worker metadata shows F3=1. Both
public records still hold observed checks (2/18 each), but both are invalid and
leave the valid denominator. F1 was valid with a false completion; F4 was
mechanically valid with `request_limit`; the sample was not replaced.

## Localization

The error string is at
`ds4-py/.worktrees/integration-agentclinic/src/ds4py/capabilities/compaction_tail.py`
in `plan_tail`. The check compares keys in `binder.records()` with message keys
in the adopted harness history snapshot. In F2 the failure occurred immediately
after a tool result and a threshold `before_compact` event; the compaction
finished with `outcome: failed` and the run ended with the bind error.

Relevant stack: Satyrn Evals `3f62485` (code `f7124bd`), Satyrn Agent
`caaaadd`, ds4-py `baed864`, model `ternary-bonsai-2-9b`, context 20,480.
The same stack passed qualification, validation, and the model-free four-prompt
Pax check on every M-03 worker. F1 and F4 did not hit this fault.

## Next diagnostic steps

1. Reproduce with a scripted long-running Agent/Pax session that crosses a
   compaction threshold after multiple prompts and tool results.
2. Inspect the bound record key and the harness message list at the failed
   `plan_tail` call to identify which message was dropped or unkeyed: a
   processed request, a retry or operator part, a compacted summary, or a
   prior prompt boundary.
3. Add a regression test in the ds4-py compaction suite and either recover the
   missing bound record or fail closed with a defined mechanical outcome.
4. Requalify the stack and run a fresh M-03 Feature-edition control before any
   counted M-04 or later Medium trial. Do not reuse or replace the invalid M-03
   slots.

No runtime fix is included here. Do not claim the Feature-edition control supports a wording comparison until
this fault is repaired and a fresh control is run on the changed stack.
