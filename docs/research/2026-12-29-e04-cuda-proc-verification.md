# E-04 CUDA proc verification

- Status: the Linux GPU sandbox fix is verified on a fresh cgroup v2 pod. No counted E-04 slot ran. The counted campaign still needs owner cost approval and a lease decision before slot 1.
- Evidence root: `localpowers-evidence/e04-proc-verify-2026-12-29`.
- Raw evidence archive SHA-256: `b16d8909a7eda78314c19fc5acc0031a5783bc6dca266f3e0c2b126939cba354`.
- Related records: [E-04 CUDA pilot results](2026-12-28-e04-cuda-pilot-results.md), [E-04 CUDA controls preregistration draft](2026-12-28-e04-cuda-controls-preregistration.md), and [LP.5c acceptance verification results](2026-12-28-lp5c-acceptance-verification-results.md).

## Fix

Satyrn Evals revision `e91d7e2` builds and applies the Nono declaration in the process that execs the command. This makes the `/proc/self` grant name the sandboxed command. The Linux hardware profile grants write access to `/proc/self` for the CUDA driver and read access to `/proc/devices` and `/proc/sys/vm/mmap_min_addr`. It does not grant the whole `/proc` directory.

The fix keeps `/proc/<pid>/environ` inaccessible. The real Linux Nono suite passed 16 tests with `SATYRN_REAL_NONO=1`, including the existing harness environment check and a new hardware profile check that reads the shared proc entries and writes `/proc/self/comm`.

Satyrn Agent revision `d307bf8` makes headless Pax exec its child entrypoint in place. In the first verification smoke, Pax failed because it started a child process that did not own the `/proc/self` grant. With the in-place exec, the Pax engine owns `/proc/self` and CUDA starts. The failed first Pax trial stays in the raw evidence. It is not a counted slot.

## Verification host and configuration

- GPU: Secure NVIDIA GeForce RTX 4090, 24 GB, driver 595.112.13, CUDA 13.2, EUR-IS-2, cgroup v2.
- Image: `runpod/pytorch:3.1.1-cu1320-torch2150-ubuntu2404`.
- Revisions: Satyrn Evals `e91d7e2`, Satyrn Agent `d307bf8`, ds4-py `caa0efa`, ds4 patch tree `b28aef393a2d`.
- Model: `Ternary-Bonsai-2-9B-PTQ1_0.gguf`, SHA-256 `3561df7ac7d26a71ffa991ac2db740b10841c3a350aa2676ccd3ff5d428b4e8b`.
- Verification host profile digest: `534bb23d6106c63cdfcedd66b0a043034615fd7bef4d771fadb55c00e1c7f567`.
- Model profile digest: `14889906891bb7b0d768a37d44dc4aa3dc2b084125648a92537f5b6ff16fb3f4`.
- Native library digest: `4a8d626ac86f7df1e940dd4bd9ce9de2ef51c45b0e6ad74c615d7d3140944c12`.

## Results

- `satyrn-evals qualify --case agentclinic-workshop-01-complaints-board` passed and printed `{"passed": true}` in 42.3 s.
- Stock LPE7 short-prompt smoke was mechanically valid with exit 0. CUDA initialized with full offload, grading and cleanup completed, and the model passed 8 of 13 checks. The checks are a task result, not a harness result.
- The first Pax LPE7 short-prompt smoke was invalid with exit 1. The engine child failed CUDA start before the in-place exec fix.
- The second Pax LPE7 short-prompt smoke was mechanically valid with exit 0. CUDA initialized with full offload, grading and cleanup completed, and the model passed 11 of 13 checks.
- Both smoke trials are separate from the counted sample.

## Spend and cleanup

- The verification pod ran for about 21 minutes. Estimated GPU spend at $0.89 per hour is about $0.31.
- The two pilot pods and the verification pod used about $1.20 in total estimated GPU spend. The pilot cap is $10. The final billing record was not available.
- The verification pod is terminated. No pod, network volume, or template remains from the check.

## Still open before the counted campaign

- Obtain owner approval for the maximum spend, lease duration, worker count, and shutdown owner of the 32-slot counted campaign.
- Generate the counted host profile on the counted host layout and confirm its digest before slot 1. Verify that the four worker pods use one pinned GPU SKU, image, driver policy, and native library digest.
- The non-blocking `ds4py check --live --model` restore check and the unknown `ds4.h` header warning remain open. Neither blocked the successful CUDA smoke trials.
