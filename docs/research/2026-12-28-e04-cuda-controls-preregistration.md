# E-04 CUDA controls preregistration draft

- Status: completed. The 32-slot counted block ran on 2026-12-29 UTC and
  closed E-04. See [E-04 CUDA controls results](2026-12-29-e04-cuda-controls-results.md).
  The design fields did not change after slot 1. All pods were terminated.
- Cycle: E-04 Establish CUDA controls.
- Related records: `ROADMAP.md`,
  [roadmap revision research](2026-12-28-roadmap-easy-medium-hard-revision.md),
  [Easy collection n=8 results](2026-12-28-lpe-easy-collection-n8-results.md),
  [LP.5c acceptance verification results](2026-12-28-lp5c-acceptance-verification-results.md),
  [E-04 CUDA pilot results](2026-12-28-e04-cuda-pilot-results.md),
  [E-04 CUDA proc verification](2026-12-29-e04-cuda-proc-verification.md), and
  [E-04 CUDA controls results](2026-12-29-e04-cuda-controls-results.md).

This draft fixes the E-04 design before any counted slot. The owner must
approve the RunPod GPU, lease, and maximum spend after the separate
qualification and smoke trials. Fill the host profile digest, model profile
digest, cost cap, and date fields before slot 1. Do not edit the design after
slot 1 except for a dated erratum recorded before the next affected slot.

## Question

Does the combined Easy collection transfer from the Mac Metal stack to one
pinned CUDA stack, and does the Satyrn Agent frontend through Pax host the
same Easy task as stock Satyrn Agent?

E-04 is a descriptive transfer study. It does not claim statistical
significance and does not select a general Medium default.

## Design

Four cells use the same pinned CUDA stack:

| Frontend | Plain workshop | Exact Easy collection |
| --- | --- | --- |
| Stock Satyrn Agent | 8 slots | 8 slots |
| Satyrn Agent through Pax | 8 slots | 8 slots |

Use 32 fixed slots in this worker schedule. Each string is one round. Its four
positions are workers A, B, C, and D. A is stock plain, B is stock collection,
C is Pax plain, and D is Pax collection. Each worker sees each cell twice.

```text
ABCD
BCDA
CDAB
DABC
DCBA
ADCB
BADC
CBAD
```

The counted slot order is the eight rounds in that order. The runner keeps
this order and records every started slot. A started slot is never rerun.

## Inputs and configuration

- Plain case: `agentclinic-workshop-01-complaints-board`, approved hash
  `b3d9f11260efe1b354a1a327a6a46ba4d38b3eacc02b96e77bdb93c12cd76372`.
- Collection case: `agentclinic-workshop-01-complaints-board-lpe-collection`,
  approved hash
  `4ea3d37a724319a927794a8db995d89fd3293738f165a5e12c84ac3c44bd6595`.
- Keep the five Easy collection file differences and all 13 checks.
- Keep automatic context discovery and skill discovery off in both arms. Do
  not inject `AGENTS.md` to force a read.
- Do not load a Localpowers plugin, extension, acceptance gate, loop recovery,
  completion follow-up, or remediation in either arm.
- Stock arm: `--agent satyrn-agent --tool-allowlist
  read_file,write_file,edit_file,run_command`.
- Pax arm: `--agent satyrn-agent-pax --tool-allowlist
  read_file,write_file,edit_file,shell`. `shell` is the Pax coding profile
  name for the stock `run_command` shell tool.
- Do not pass `--apply-model-profile`. Record the actual sampling values and
  seed policy that the runtime reports. Compare them with the Mac defaults
  before slot 1.
- Model: `Ternary-Bonsai-2-9B-PTQ1_0.gguf` from
  `prism-ml/Ternary-Bonsai-2-9B-gguf` at
  `82265ccc78ddaac4700286a35e9badcc32376dd9`, 1,997,486,976 bytes, SHA-256
  `3561df7ac7d26a71ffa991ac2db740b10841c3a350aa2676ccd3ff5d428b4e8b`.
  Use context window 20,480. Keep the Metal `PQ2_0` profile with the Mac
  records.
- GPU memory floor: the host GPU must have at least 24 GB of VRAM. A 20 GB
  card, including NVIDIA RTX 4000 Ada Generation, does not meet this floor and
  is not eligible for E-04 or the pilot.
- CUDA profile fields to fill from the qualified RunPod smoke: host profile
  digest, model profile digest, image digest, driver version, GPU SKU and
  UUID, native `libds4.so` digest, and Satyrn Evals, Satyrn Agent, and ds4-py
  revision digests.
- Use the reviewed local integration pins: Satyrn Evals `e91d7e2`, Satyrn
  Agent `d307bf8`, and ds4-py `caa0efa`. Install local ds4-py with
  `scripts/install-local-ds4py.sh` inside `devenv shell` before the pilot.
- Preserve the two frontend profiles separately. Do not treat the stock
  `run_command` name and the Pax `shell` name as the same literal flag.

## GPU swap constraints

All 32 E-04 slots must use one pinned GPU SKU, driver image, CUDA stack, and
host profile. Do not substitute a different GPU type, image, driver, region,
or CUDA target during a block.

A GPU swap is a new qualification, not a silent replacement. A different GPU
type needs its own host profile digest, hardware identity, cache and build
proof, and pilot qualification. Do not pool a replacement GPU into the E-04
counts or compare it as if it were the same host. Swappable GPUs are a later
operational goal after per-SKU qualification.

The local llama.cpp build currently names CUDA targets 86 and 89. Targets 90
and newer are not configured or qualified. Add another target only after a
real device trial shows that the target works. The build cache and the native
Satyrn Agent CUDA library need separate proof for each target; a llama.cpp
cache hit does not prove a native library hit.

The RunPod RTX 4090 catalog entry currently lists only CUDA 13.2 capacity. The
pilot must prove the native CUDA build on that host before slot 1. If that
proof fails, halt and select a new approved GPU and host profile. Do not
substitute an unqualified GPU. The 20 GB RTX 4000 Ada fallback from the first
catalog quote is not eligible because it is below the 24 GB floor.

## Preflight and configuration checks

Generate each slot identity with:

```bash
uv run --frozen satyrn-evals preflight-identity \
  --case <case-id> --model-profile <model-profile.json> \
  --agent <frontend> --arm <arm-label> \
  --tool-allowlist <frontend-tool-list>
```

The runner compares each result record with its generated identity and
checks the case, case digest, agent metadata, model, arm, command digest,
input digest, and the `instruction.md` digest in the run directory. Any
mismatch halts the block and leaves the started slot recorded. A halted block
does not replace or rerun that slot.

Run the runner from Localpowers with:

```bash
uv run --frozen python -m localpowers.runner <plan.json> \
  --state-dir <local-state-directory>
```

The plan is stored outside Git with the raw evidence. It states a safe
`block_id`, the fixed working directory, and one preflight and run command
per slot. Keep the block ID in the scorecard grouping and evidence index.

## Approval, cost, and stop rules

- Run separate qualification and smoke trials first. Do not count them.
- Fill the maximum spend cap, GPU SKU, region, lease duration, and shutdown
  owner before slot 1. No slot runs without that approval.
- Use one GPU per worker and one trial per GPU. Pin the driver image and
  hardware identity. Do not substitute another GPU type silently.
- Keep one counted slot in the fixed sample when it is invalid, missing, or
  stopped. Do not replace it. Record the cause and keep it in the denominator.
- Stop the block on a configuration mismatch, a host or evidence identity
  mismatch, or when the approved spend cap would be exceeded. Report a
  partial block as incomplete; never count an unstarted slot as a run.
- Continue past a mechanical invalid if the result record exists and the
  configuration identity matches, unless the preregistered halt condition
  applies.
- Store raw evidence outside Git with a manifest SHA-256 and file count.
  Keep local paths, GPU UUIDs, and host details out of public metrics.

## Measures and reporting

Report every slot and each cell separately:

- Fixed-sample passes per 8 scheduled slots and valid-only passes per valid
  slots.
- Pass and check fractions using all records and valid records.
- False completions, check failures, invalid causes, and missing records.
- Tokens, wall time, tool calls, failed tool calls, compactions, and cost.
- Whether the conversation reached completion and whether tools or workspace
  boundaries produced retries.
- The runtime sampling values, host identity, image and source digests, and
  evidence manifest.

Compare the collection with the plain case inside each frontend row and
compare the two frontends inside each case column. Publish the observed
direction and limitations even when a cell has no passes. Do not pool Mac
Metal results with CUDA results. Report actual elapsed time and cost per
valid trial; report a null or incomplete result when the sample cannot
support a comparison.

## Status fields filled before slot 1

- Owner cost approval: counted 32-slot campaign approved on 2026-12-29 UTC for four Secure NVIDIA GeForce RTX 4090 24 GB workers in EUR-IS-2, with a three-hour stop per worker, $12 maximum spend cap, and the agent as shutdown owner. The earlier $10 pilot cap covered the pilot and proc verification.
- GPU SKU, region, and lease: four Secure NVIDIA GeForce RTX 4090, 24 GB, workers in EUR-IS-2 with a 06:10 UTC stop; all pods were terminated after retrieval. One provisional pod failed the cgroup v1 qualification before any counted slot and was replaced.
- GPU swap policy: one pinned SKU for all 32 slots; no substitution occurred.
- Host profile digest: `534bb23d6106c63cdfcedd66b0a043034615fd7bef4d771fadb55c00e1c7f567` on all four workers
- Model profile digest: `14889906891bb7b0d768a37d44dc4aa3dc2b084125648a92537f5b6ff16fb3f4`
- Native library digest: `bf8ad2853b8445e945ad43a91eed0348b40de9c733f55328961020c4168ce350`, built once from patch tree `b28aef393a2d` and copied to all four workers. The verification build digest was `4a8d626ac86f7df1e940dd4bd9ce9de2ef51c45b0e6ad74c615d7d3140944c12`.
- Satyrn Agent, Satyrn Evals, and ds4-py digests: `d307bf8`, `e91d7e2`, and `caa0efa`
- Runner block ID and local plan paths: `e04-cuda-20261229`; four worker plans are in the raw evidence archives under `plan.json` per worker.
- Raw evidence root and manifest digest: `localpowers-evidence/e04-cuda-counted-2026-12-29` with manifest SHA-256 `7b744266bf06de7a8685d9bc2ccd8cd53f1c7ea3fd5076336f884bc482a2ca46` and 9 files. Earlier pilot and verification roots remain listed above.

## Dated errata (2026-12-29)

- Sampling and seed evidence: This preregistration required actual sampling
  values and seed policy evidence. The public records lack these values. The
  model profile was not applied. The configuration identity gap remains. Keep
  the original design, sample, case IDs, hashes, and decisions unchanged.
- Approval timing: The counted block completed from 03:29:26Z to 04:12:08Z on
  2026-12-29. Commit `3b8e15c` (2026-12-29 03:07:28Z) added
  [E-04 CUDA proc verification](2026-12-29-e04-cuda-proc-verification.md) and
  still described the counted approval as pending. Commit `6eec360`
  (2026-12-29 04:19:59Z) recorded the completed fields with the
  [E-04 results](2026-12-29-e04-cuda-controls-results.md) after the block
  ended. No dated approval or frozen plan evidence appears in the tracked
  record before slot 1. The worker archives hold `plan.json` per worker. This
  erratum discloses the timing gap. Do not infer that the spending was
  unauthorized.
- Regrades and measures: Regrades stay separate from original scores. A
  regrade keeps original validity and costs. Mark unavailable measures as
  missing. The original preregistration fields, case IDs, hashes, and decisions
  stay unchanged.
