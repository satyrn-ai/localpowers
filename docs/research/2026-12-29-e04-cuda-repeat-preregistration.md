# E-04 CUDA repeat n=16 preregistration

- Date: 2026-12-29
- Status: active. Design frozen before slot 1. Fill the worker identity,
  smoke, plan, and evidence fields below before the first counted slot.
- Related records: [E-04 CUDA controls results](2026-12-29-e04-cuda-controls-results.md),
  [E-04 CUDA controls preregistration](2026-12-28-e04-cuda-controls-preregistration.md),
  and [E-04 CUDA proc verification](2026-12-29-e04-cuda-proc-verification.md).

This is a fresh, descriptive E-04 repeat on the current local integration
stack. It is separate from the historical E-04 sample and regrade. Do not pool
it with the historical E-04 results. No upstream sync or fork cleanup merge is
part of this block.

## Question

Does the current local integration stack show the E-04 descriptive pattern at
16 fixed slots: stock and Pax frontends on the plain workshop case and the
exact Easy collection?

## Design

Four cells use one pinned CUDA stack:

| Frontend | Plain workshop | Exact Easy collection |
| --- | --- | --- |
| Stock Satyrn Agent | 4 slots (A) | 4 slots (B) |
| Satyrn Agent through Pax | 4 slots (C) | 4 slots (D) |

Use 16 fixed slots in this worker schedule. Each string is one round. Its four
positions are workers 1, 2, 3, and 4. A is stock plain, B is stock collection,
C is Pax plain, and D is Pax collection. Each worker sees each cell once.

```text
ABCD
BCDA
CDAB
DABC
```

The counted slot order is the four rounds in that order. The runner keeps
this order and records every started slot. A started slot is never rerun. Keep
an invalid, missing, or stopped slot in the fixed sample. The owner cut the
sample from 32 to 16 slots on 2026-12-29 before slot 1.

## Inputs and configuration

- Plain case: `agentclinic-workshop-01-complaints-board`, current hash
  `53802b56d877ab9556cba9165625df37ff06b156a1a517546c631b9616370bfc` at
  Satyrn Evals `7e90951`.
- Collection case: `agentclinic-workshop-01-complaints-board-lpe-collection`,
  current hash
  `2004b1433558ed4022a3f52961e214184e8cbf8f2f01c9b0bb102b66f9916e9b`.
- Keep the five Easy collection file differences and all 13 checks.
- Keep automatic context discovery and skill discovery off in both arms. Do
  not inject `AGENTS.md` to force a read.
- Do not load a Localpowers plugin, extension, acceptance gate, loop recovery,
  completion follow-up, or remediation in either arm.
- Stock arm: `--agent satyrn-agent --tool-allowlist
  read_file,write_file,edit_file,run_command`.
- Pax arm: `--agent satyrn-agent-pax --tool-allowlist
  read_file,write_file,edit_file,shell`.
- Do not pass `--apply-model-profile`. Record the actual sampling values and
  seed policy that the runtime reports. Keep missing values as missing.
- Model: `Ternary-Bonsai-2-9B-PTQ1_0.gguf` from
  `prism-ml/Ternary-Bonsai-2-9B-gguf` at
  `82265ccc78ddaac4700286a35e9badcc32376dd9`, 1,997,486,976 bytes, SHA-256
  `3561df7ac7d26a71ffa991ac2db740b10841c3a350aa2676ccd3ff5d428b4e8b`.
  Use context window 20,480.
- GPU memory floor: at least 24 GB. Use one GPU type, region, driver image,
  and host profile for every slot. The RTX 4000 Ada 20 GB card is not
  eligible.
- Current local integration stack, frozen before slot 1:
  - Satyrn Evals `7e90951e910723f720c3bf85eead24d7ebd4a460`
  - Satyrn Agent `be15c7bde9e483e5e1f26686a4f150dcc55b542f`
  - ds4-py `caa0efadcae7ed36245c22a8a615010fff633dce`
  - ds4-py overlay source and native library identity are recorded in worker
    metadata. The Agent `pyproject.toml` and `uv.lock` still name `fb813a8`;
    every worker uses the same `caa0efa` overlay. Do not mix lock-installed
    `fb813a8` and overlaid `caa0efa` workers.
  - Localpowers runner for this block is the frozen legacy runner from
    Localpowers `c7febf6`; the current `main` runner requires extended
    preflight identity fields not emitted by Evals `7e90951`.
- The Satyrn Evals integration branch remains at `7e90951`. No upstream
  `origin/main` merge is part of this run.

## Qualification and smoke before slot 1

Run model-free qualification and a non-counted smoke on the target SKU,
driver image, case snapshot, and ds4-py overlay. Do not count smoke trials.

- Run `satyrn-evals qualify` for the plain and collection cases on each
  worker.
- Run one stock and one Pax smoke on the target stack outside the counted
  run root. Confirm CUDA initialization, Nono sandbox checks, clean teardown
  without cgroup errors, and one consistent worker source and native-library
  digest.
- Inspect one smoke trace per arm for unexpected `mktemp` or outside-workspace
  tool errors.
- Record the smoke evidence root and results below.

## Harness limitation and sensitivity

- `nono/process.py` can return exit code 125 instead of 124 when cleanup
  records an error. Evals records `agent_cleanup_error` and an error stage of
  `cleanup`. Localpowers public-record status mapping gives `sandbox_failed`
  for cleanup stage and `stopped` for exit 124; both are mechanically invalid.
  Keep raw `agent_exit_code` and `error_stage` in the batch metadata. Report
  any cleanup exit in sensitivity separately; do not change the fixed-sample
  validity label after the fact.
- Known `satyrn-agent#118` shell/TMPDIR behavior remains open. Record observed
  `mktemp` or outside-workspace tool errors in smoke and in per-arm analysis.
  Do not silently remove affected trials.

## Approval, cost, and stop rules

- Owner approval: four Secure RTX 4090 24 GB workers in EUR-IS-2, three-hour
  stop per worker, `$12` maximum spend cap, agent as shutdown owner, approved
  on 2026-12-29 UTC after reducing the sample to 16 slots.
- Rate: `$0.89/hr` per worker. The hard 3-hour stop caps four-worker compute
  near `$10.68`, within the cap.
- Keep one counted slot in the fixed sample when it is invalid, missing, or
  stopped. Do not replace it. Record the cause and keep it in the denominator.
- Stop the block on a configuration mismatch, a host or evidence identity
  mismatch, or when the approved spend cap would be exceeded. Report a
  partial block as incomplete; never count an unstarted slot as a run.
- Continue past a mechanical invalid if the result record exists and the
  configuration identity matches, unless the preregistered halt condition
  applies.
- Store raw evidence outside Git with a manifest SHA-256 and file count. Keep
  local paths, GPU UUIDs, and host details out of public metrics.

## Measures and reporting

Report every slot and each cell separately:

- Fixed-sample passes per 4 scheduled slots and valid-only passes per valid
  slots.
- Pass and check fractions using all records and valid records.
- False completions, check failures, invalid causes, missing records, and
  cleanup-exit sensitivity.
- Tokens, wall time, tool calls, failed tool calls, compactions, and cost.
- Whether the conversation reached completion and whether tools or workspace
  boundaries produced retries.
- Runtime sampling values, host identity, image and source digests, and
  evidence manifest.

Compare the collection with the plain case inside each frontend row and
compare the two frontends inside each case column. Publish the observed
direction and limitations even when a cell has no passes. Do not pool with the
historical E-04 CUDA results or Mac Metal results. Report actual elapsed time
and cost; report a null or incomplete result when the sample cannot support a
comparison.

## Status fields filled before slot 1

- Runner block ID: `e04-cuda-repeat-20261229`
- Worker count and schedule: four workers, each runs four slots in its fixed
  order.
- Host profile digest, model profile digest, native library digest, and
  installed source digests: to fill from worker setup.
- Smoke and qualification results: to fill before slot 1.
- Raw evidence root and manifest digest: `localpowers-evidence/e04-cuda-repeat-20261229`
  to fill after retrieval.
