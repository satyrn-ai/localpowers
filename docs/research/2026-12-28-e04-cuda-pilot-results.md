# E-04 CUDA pilot results

- Status: pilot ran on 2026-12-29 UTC under the approved $10 maximum spend cap. No counted E-04 slot ran. The proc blocker was fixed and verified in [E-04 CUDA proc verification](2026-12-29-e04-cuda-proc-verification.md).
- Evidence root: `localpowers-evidence/e04-pilot-runpod-2026-12-28`.
- Raw evidence archive: `archive.tgz` (two smoke run roots and setup logs), `pod-profile.patch`, and `qualify.log`.

## What the pilot proved

- A Secure RTX 4090 24 GB pod in EUR-IS-2 runs the nono sandbox with cgroup v2 delegation.
- The local Satyrn Agent build initializes the CUDA backend with the 9B PTQ1_0 weights and reports full offload to the GPU.
- A stock Satyrn Agent smoke trial on the LPE7 short-prompt case passed 13 of 13 checks. The run was valid, had 17 turns, 16 tool calls, 0 failed tool calls, 7072 total tokens, and lasted 126.2 s.
- A Pax Satyrn Agent smoke trial on the same case was mechanically valid but failed 9 of 13 checks. It had 18 turns, 23 tool calls, 1 failed tool call, 9389 total tokens, and lasted 149.3 s. This is a task result, not a harness failure.
- The qualification and smoke evidence records hardware as `cuda; NVIDIA GeForce RTX 4090; offload full; model Ternary-Bonsai-2-9B-PTQ1_0.gguf`.

## Host and build identity

- GPU: Secure NVIDIA GeForce RTX 4090, 24 GB VRAM, driver 595.112.13, device `/dev/nvidia1`.
- Host: EUR-IS-2, image `runpod/pytorch:3.1.1-cu1320-torch2150-ubuntu2404`, cgroup v2.
- Source pins: Satyrn Evals `8887488`, Satyrn Agent `63427f7`, ds4-py `caa0efa`.
- Native library: built for `sm_89` with CUDA 13.2 from the Satyrn Agent patch tree `b28aef393a2d`. The `libds4.so` digest is `0c0d7965971556d2adacd07522332be012aa8fecc6d93084cc63f38d788ff58f`.
- Model: `Ternary-Bonsai-2-9B-PTQ1_0.gguf`, SHA-256 `3561df7ac7d26a71ffa991ac2db740b10841c3a350aa2676ccd3ff5d428b4e8b`.
- Pilot host profile digest: `5bdee68afb89084278c19ff8d7f87da81427a63eb544b28ec4593cd651741154`.
- Pilot model profile digest: `14889906891bb7b0d768a37d44dc4aa3dc2b084125648a92537f5b6ff16fb3f4`.

## Open blockers and limits

- The first pod in US-IL-1 used cgroup v1. The nono preflight rejected it because safe command cleanup needs the cgroup v2 delegation directory. The pod was terminated before a trial ran. Select a cgroup v2 host, such as EUR-IS-2.
- The committed Linux GPU sandbox profile does not start CUDA inside nono. `cuInit` fails with `failed to set Linux cuda backend oom_score_adj=1000: Permission denied` and then `cuda backend unavailable; aborting startup`.
- The cause is the child process view of `/proc`. The current profile grants `/proc/self` and a few `/proc` files in the parent, but the sandboxed child needs its own `/proc/self/maps`, `/proc/self/status`, `/proc/self/task/<tid>/comm`, `/proc/devices`, and `/proc/sys/vm/mmap_min_addr`.
- The pilot used a pod-only workaround in `src/satyrn_evals/nono/profile.py` that adds `/proc` with `read_write` after the `/dev/nvidia-caps` grant. The patch is not committed. It widens `/proc` access and is not permitted for counted slots.
- Replace the workaround with a child-scoped `/proc` rule before the counted campaign. Then rerun the host qualification and both smoke trials on a cgroup v2 host. This was completed in the follow-up verification record.
- `satyrn-evals qualify` did not finish within a 60 s timeout on the pilot pod after the workaround. The follow-up verification completed qualification in 42.3 s.
- `ds4py check` reports valid layouts and required bindings for the built library. It also reports an unknown `ds4.h` header digest for the reconstructed patch tree.
- One exploratory stock trial on the plain workshop case was stopped after about 4.5 min of repeated tool calls. It was not a pilot smoke result and had no counted status.

## Spend and cleanup

- Two pods were used. The first ran for about 13 min before the cgroup v1 failure. The second ran for about 47 min.
- Estimated GPU spend from uptime at $0.89 per hour is about $0.90. The final billing record was not available from the billing read at the end of the pilot.
- Both pods were terminated. No pod, network volume, or template remained from the pilot.
- The pilot is below the $10 cap. The counted 32-slot campaign still needs a new cost approval, a qualified host profile digest, and the sandbox fix.
