# MR-2 loop detector model-free replay

- Date: 2026-12-31
- Status: model-free replay complete. No counted model run has started.
- Purpose: test the existing Harness `DetectLoops` capability on observed
  repeated Medium tool sequences and on legitimate test reruns after file
  changes before adding any new capability or configuration.
- Stack: Satyrn Agent `63c4078`, ds4-py `c22e0a4`, pydantic-ai-harness 1.1.0.

## Replay results

| Sequence | Calls | Detections | Pattern |
| --- | ---: | ---: | --- |
| Synthetic identical call and identical result | 8 | 2 | `repeated_result` at calls 3 and 6 |
| Synthetic identical call with changing results | 8 | 1 | `repeated_call` after 5 calls |
| Legitimate edit-then-test, four cycles | 8 | 0 | none |
| Observed F2 trace | 47 | 1 | `repeated_result` on `read_file` |
| Observed F3 trace | 209 | 23 | `repeated_call` on `shell` |
| Observed F4 trace | 292 | 1 | `repeated_call` on `shell` |

The nudge test added the loop nudge to request 4 after three identical calls
with identical results. The observed F3 sequence triggered `repeated_call`
every five calls from call 97 through the run. The other observed sequences
triggered at specific exact repeats. Legitimate edit-then-test reruns did not
trigger.

## Interpretation

The existing detector finds exact repeated calls and identical results and
nudges the model without a new capability. It is absent from the reviewed
minimal Pax launch because `--minimal` loads only the minimal plugin set and
`Coder` sets `detect_loops=False`. The smallest candidate remedy is to load the
built-in `detect_loops` plugin in the Pax launcher with its default call
thresholds and its existing thinking-only stream channel. This is a candidate
for a separate MR-2 preregistration and block; replay alone makes no graded
effect claim.

Raw evidence root: `mr2-loop-replay-2026-12-31`, manifest SHA-256
`28ae0875f696dd62d8f688888d8f15d16bca4ca34602694cb0a0ce00489fd528`.
