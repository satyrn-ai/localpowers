# M-03 Feature edition control preregistration

- Date: 2026-12-30
- Status: approved and frozen before slot 1 under the owner's seven-hour
  overnight window and `$8` new compute cap.
- Purpose: establish a fresh plain Pax control on the Feature edition with the
  frozen Easy bundle. This is the M-03 baseline for later M-03a and M-04 work.
- Related records:
  [Easy-to-Medium transfer results](2026-12-30-easy-to-medium-transfer-results.md),
  [Easy-to-Medium transfer preregistration](2026-12-30-easy-to-medium-transfer-preregistration.md),
  and [M-02 plain Medium baseline results](2026-12-30-m02-plain-medium-baseline-results.md).

## Question and edition change

The transfer comparison froze the adapted Easy bundle as the common base for
Medium trials. Its evidence is mixed: treatment reduced tokens, turns, tool
calls, compactions, and wall time, slightly increased passed checks, and had
more false completions in an n=4 exploratory sample.

M-03 changes the task wording from Phase to Feature for the four prompts and
the visible workspace guidance while keeping the grader, baselines, 18 checks,
model, runtime, and Easy bundle fixed. A new case identity records this
wording change, so results are not combined with the transfer block.

The new case is `agentclinic-medium-r2-feature-easy` with SHA-256
`d2db34d56d090b404887876dc6182856ad356a2348c166333e66293146a6ddd8`. It copies
`agentclinic-medium-r2-easy` and changes only the visible Phase wording to
Feature in the four prompts, `AGENTS.md`, workspace roadmap, tech-stack, and
home smoke docstring. Grader files, baselines, expected checks, provenance,
license, and `uv.lock` stay byte-identical. Local
`satyrn-evals qualify --case agentclinic-medium-r2-feature-easy` passed before
slot 1.

## Fixed arm and stack

| Item | Frozen value |
| --- | --- |
| Arm | Fresh plain Pax with frozen Easy bundle |
| Case | `agentclinic-medium-r2-feature-easy`, hash `d2db34d56d090b404887876dc6182856ad356a2348c166333e66293146a6ddd8` |
| Agent | `satyrn-agent-pax`, tool allowlist `read_file,write_file,edit_file,shell` |
| Satyrn Evals | `3f62485` (code `f7124bd`) |
| Satyrn Agent | `caaaadd` |
| ds4-py | `baed864` |
| Nono Python package | `0.16.0+satyrn.1` |
| Model | `satyrn-local/ternary-bonsai-2-9b`, context window 20,480 |
| Weights SHA-256 | `3561df7ac7d26a71ffa991ac2db740b10841c3a350aa2676ccd3ff5d428b4e8b` |
| Model profile SHA-256 | `14889906891bb7b0d768a37d44dc4aa3dc2b084125648a92537f5b6ff16fb3f4` |
| Host profile SHA-256 | `604841f2f8dfa3c0e329d0d027ce4891b6380b1e23f9a1bd6015c5f26c87b6fd` |
| Native library SHA-256 | `6ea8af48583b05f862488a4489acb0c3951ec3fd4c3d5cbd3e3c5e29f5dca265` |
| ABI manifest SHA-256 | `280aace60546ea8d5cbfbdb38194a2695ffe0903fbc6b266346726084177a014` |
| Deployment archive | `m03-code-clean.tgz`, SHA-256 `e1aa2e390931d23873d3fc0cbb2c9012ce1ad942cb81847c38155622f0e37c75`, 1,804 files |
| Tree manifest SHA-256 | `6f9ec30bd3aa83f399183c01588d758d7cc594c013a9f132284193d8bcf7e114` |

Automatic context discovery and skill discovery are off. No plugin, extension,
acceptance gate, loop recovery, completion follow-up, or remediation loads.
Do not apply a model profile. Record runtime sampling values and seed policy.

## Fixed sample, schedule, and cost

The sample is 4 fresh plain Pax control slots. Each worker runs one slot in
fixed order: W1 F1, W2 F2, W3 F3, W4 F4. Use fresh Secure NVIDIA GeForce RTX
4090 24 GB workers in EUR-IS-2, image
`runpod/pytorch:3.1.1-cu1320-torch2150-ubuntu2404`, with the existing global
model volume `cmy04qvem000107l2egyz43vh` at `/workspace` and a 50 GB container
disk. The worker must have mounted cgroup v2. Terminate any pod on a host
without cgroup v2 before setup or qualification. Run workers sequentially when
only one cgroup-v2 host is available; record host hardware, RAM, and vCPU for
every worker.

Owner approval: `$8` new compute cap for this block, `$0.89/hr` per worker,
two-hour lifetime limit from pod creation, and the assistant as shutdown
owner. The expected spend is about `$1.50` to `$2.50`. No new network volume.

## Qualification and stop rules

On every worker, verify the archive tree and digests, run the model-free
four-prompt Pax check, run `satyrn-evals qualify --case
agentclinic-medium-r2-feature-easy`, and run one LPE7 short-prompt validation
smoke outside counted directories. Require mechanical validity, CUDA full
offload, complete cleanup, and no `mktemp`, outside-workspace, or
permission-denied trace text. Stop and record the infrastructure fault if a
worker fails qualification, validation, or cgroup-v2 eligibility. Do not
replace or add slots. Keep missing or unstarted records in the 4-slot
denominator.

## Measurements and reporting

For each slot report worker, status, mechanical status, check result, false
completion, outcome reason, cleanup state, tokens, turns, tool calls, failed
tool calls, compactions, wall time, and cost. Report valid passes per scheduled
and valid slot, all-record and valid-only check fractions, per-check outcomes,
and per-feature entered/completed counts and resource use. A false completion
is agent exit code 0 with at least one failed check. No significance claim or
winner is declared. Keep this block separate from the transfer block; do not
claim a wording effect without a comparison on the same edition.

## Evidence

Store raw evidence outside Git under
`localpowers-evidence/m03-feature-edition-2026-12-30`, with a manifest and
SHA-256 hash. Terminate all pods after evidence retrieval. Keep raw host paths
and GPU identifiers out of public metrics.
