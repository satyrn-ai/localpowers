# Easy-to-Medium transfer results

- Date: 2026-12-30
- Status: exploratory transfer comparison complete. No winner is declared.
- Preregistration: [Easy-to-Medium transfer preregistration](2026-12-30-easy-to-medium-transfer-preregistration.md)
- Evidence: `localpowers-evidence/easy-to-medium-transfer-2026-12-30`; manifest SHA-256 `b361f4dbc3083fd661837c62905b02dcc530977ce0bce2b27797a3fb1feacca5` (14 files).
- Related records: [M-02 plain Medium baseline results](2026-12-30-m02-plain-medium-baseline-results.md), [M-01 fresh-worker smoke results](2026-12-29-m01-medium-smoke-fresh-results.md), and [LPE Easy collection results](2026-12-28-lpe-easy-collection-results.md).

## Question and fixed arms

The comparison asked whether fresh plain Pax and fresh Pax with the adapted
Easy bundle differ on the fixed four-prompt Medium task and grader. It
continues the cumulative progression: measure the Easy bundle on Medium,
freeze a common base, then select a Medium remedy only for a failure that
persists with that base.

| Arm | Case | Hash |
| --- | --- | --- |
| Plain Pax control | `agentclinic-medium-r2` | `78db1fa4efcde1e72665c0a8ca11d036d0426b24176c5abfc6de49fb6f842a0a` |
| Pax plus Easy bundle | `agentclinic-medium-r2-easy` | `a6846d538e378e400787c6fc15d6df1d276185208fe865ff031c2ab6caba9f43` |

Both arms used the same four prompts, 18 checks, grader, baselines, model,
host profile, native library, tool allowlist (`read_file,write_file,edit_file,shell`),
and Pax agent (`satyrn-agent-pax`). Automatic context discovery and skill
discovery were off. No plugin, extension, acceptance gate, loop recovery,
completion follow-up, or remediation loaded. The treatment case applied the
adapted Easy bundle documented in the preregistration: workspace `AGENTS.md`,
quiet pytest settings in `pyproject.toml`, precise roadmap contract language,
and case identity. The prompts, grader, baselines, license, provenance, and
`uv.lock` stayed byte-identical to the control.

## Fixed stack and qualification

| Item | Frozen value |
| --- | --- |
| Satyrn Evals | `b572e59` (case commit `00fc1ef`) |
| Satyrn Agent | `caaaadd` |
| ds4-py | `93e3a8b` |
| Nono Python package | `0.16.0+satyrn.1` |
| Model | `satyrn-local/ternary-bonsai-2-9b`, context window 20,480 |
| Weights SHA-256 | `3561df7ac7d26a71ffa991ac2db740b10841c3a350aa2676ccd3ff5d428b4e8b` |
| Model profile SHA-256 | `14889906891bb7b0d768a37d44dc4aa3dc2b084125648a92537f5b6ff16fb3f4` |
| Host profile SHA-256 | `604841f2f8dfa3c0e329d0d027ce4891b6380b1e23f9a1bd6015c5f26c87b6fd` |
| Native library SHA-256 | `6ea8af48583b05f862488a4489acb0c3951ec3fd4c3d5cbd3e3c5e29f5dca265` |
| ABI manifest SHA-256 | `280aace60546ea8d5cbfbdb38194a2695ffe0903fbc6b266346726084177a014` |
| Deployment archive | `transfer-code-clean.tgz`, SHA-256 `899392f3ee4c1e81093810c048765b355cf2549c0f998c9dca423422b2a0e477`, 1,769 files |
| Tree manifest SHA-256 | `b19e356e65151a9c481a51ea1d8d8fdb7624866787743733be4db79c19f0f85d` |
| GPU, region, image | Secure NVIDIA GeForce RTX 4090 24 GB, EUR-IS-2, `runpod/pytorch:3.1.1-cu1320-torch2150-ubuntu2404` |
| Storage | Existing global volume `cmy04qvem000107l2egyz43vh` at `/workspace`; 50 GB container disk |
| Rate and cap | `$0.89/hr` per worker, `$8` cap, assistant as shutdown owner |

Local `satyrn-evals qualify` passed for `agentclinic-medium-r2` and
`agentclinic-medium-r2-easy`. On each of four workers, the archive tree
matched all 1,769 files with zero missing, zero bad, and zero unexpected files;
the model-free four-prompt Pax check passed; installed ds4-py and Satyrn Agent
digests matched; the canonical native library and ABI manifest matched; and
the model digest matched.

Every worker passed qualification for both cases. Each worker also ran one
LPE7 short-prompt validation smoke for each arm outside counted directories.
All eight validation smokes were mechanically valid with CUDA full offload and
complete cleanup. Their traces had no `mktemp`, outside-workspace, or
permission-denied text.

### Infrastructure amendments

The first parallel W2, W3, and W4 pods landed on hosts without mounted cgroup
v2 and failed qualification. They were terminated before slot 1. The fixed
schedule ran sequentially on fresh cgroup-v2 pods because only one eligible
host was available at a time. W1 and W2 ran on a 125 GB RAM, 16 vCPU host.
W3 and W4 ran on a 100 GB RAM, 6 vCPU host. The balanced schedule still put
C1/T1 and T2/C2 on the first host and C3/T3 and T4/C4 on the second. Both
amendments were recorded in the preregistration before the affected slots.
Host profile SHA-256 stayed `604841f2f8dfa3c0e329d0d027ce4891b6380b1e23f9a1bd6015c5f26c87b6fd`.
The rejected pods are not counted.

## Fixed sample and outcomes

The sample was 4 control slots and 4 treatment slots. All 8 scheduled slots
wrote `result.json`. There were no invalid slots, no missing records, and no
unstarted slots.

| Slot | Worker | Arm | Status | Checks | Turns | Tool calls | Failed tools | Tokens | Compactions | Wall | False completion |
| --- | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| C1 | W1 | control | failed | 1/18 | 47 | 43 | 1 | 27,309 | 1 | 354.3s | yes |
| T1 | W1 | treatment | failed | 2/18 | 51 | 47 | 1 | 30,578 | 1 | 209.8s | yes |
| T2 | W2 | treatment | failed | 0/18 | 51 | 47 | 3 | 31,329 | 1 | 360.7s | yes |
| C2 | W2 | control | failed | 1/18 | 110 | 106 | 0 | 54,143 | 3 | 583.6s | yes |
| C3 | W3 | control | `agent_failed` | 1/18 | 234 | 231 | 5 | 140,327 | 10 | 844.5s | no |
| T3 | W3 | treatment | failed | 0/18 | 47 | 43 | 2 | 25,847 | 1 | 319.2s | yes |
| T4 | W4 | treatment | failed | 16/18 | 188 | 184 | 6 | 135,176 | 9 | 690.1s | yes |
| C4 | W4 | control | `agent_failed` | 12/18 | 371 | 367 | 7 | 174,051 | 13 | 1,104.5s | no |

C3 and C4 are mechanically valid with agent exit code 1. C3 has
`outcome_reason: request_limit`; C4 has `outcome_reason: parser_error`. The
other six slots have agent exit code 0 and failed checks, so they are false
completions.

## Aggregate results

| Measure | Control | Treatment | All |
| --- | ---: | ---: | ---: |
| Scheduled slots | 4 | 4 | 8 |
| Valid slots | 4 | 4 | 8 |
| Fixed-sample passes | 0/4 | 0/4 | 0/8 |
| Valid-only passes | 0/4 | 0/4 | 0/8 |
| All-record checks | 15/72 (20.8%) | 18/72 (25.0%) | 33/144 (22.9%) |
| Valid-only checks | 15/72 (20.8%) | 18/72 (25.0%) | 33/144 (22.9%) |
| False completions | 2 | 4 | 6 |
| Missing records / unstarted | 0 / 0 | 0 / 0 | 0 / 0 |
| Tokens total / median / max | 395,830 / 97,235 / 174,051 | 222,930 / 30,953.5 / 135,176 | 618,760 / 47,726 / 174,051 |
| Turns total / median / max | 762 / 172 / 371 | 337 / 51 / 188 | 1,099 / 89 / 371 |
| Tool calls total | 747 | 321 | 1,068 |
| Failed tool calls total | 13 | 12 | 25 |
| Compactions total | 27 | 12 | 39 |
| Wall total / median / max | 2,886.9s / 714.1s / 1,104.5s | 1,579.8s / 340.0s / 690.1s | 4,466.7s / 437.5s / 1,104.5s |

Treatment used about 44% fewer tokens, 56% fewer turns, 57% fewer tool calls,
56% fewer compactions, and 45% less wall time than control. Treatment passed 3
more checks of 72, within one slot's contribution: T4 alone passed 16 checks.
Excluding T4, treatment passed 2/54 checks; excluding C4, control passed 3/54.
The sample is too small for a comparative claim. No arm passed a slot, and
treatment had more false completions.

## Feature outcomes

All 8 trials entered and completed all four prompt spans. No feature was
skipped. Per-feature tokens, turns, tool calls, failed tool calls,
compactions, and wall time come from the matching trace span and prompt-run
session boundaries. Feature wall time excludes grading and harness overhead.

| Feature | Entered / completed | Checks control | Checks treatment | Checks all | Tokens | Turns | Tool calls | Failed tools | Compactions | Wall total / median / max |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 1 Home Page | 8/8 / 8/8 | 4/16 | 4/16 | 8/32 | 132,086 | 280 | 272 | 3 | 6 | 664.0s / 27.9s / 466.4s |
| 2 Complaints Board | 8/8 / 8/8 | 8/24 | 8/24 | 16/48 | 42,480 | 82 | 74 | 1 | 0 | 166.4s / 19.1s / 32.4s |
| 3 Add Complaint | 8/8 / 8/8 | 3/12 | 2/12 | 5/24 | 44,500 | 79 | 71 | 3 | 5 | 257.9s / 26.8s / 82.7s |
| 4 Resolve and Reopen | 8/8 / 8/8 | 0/20 | 4/20 | 4/40 | 399,694 | 657 | 651 | 18 | 28 | 2,178.6s / 207.6s / 716.0s |

Feature 4 dominates both arms: 399,694 of 618,760 tokens, 657 of 1,099
turns, and 28 of 39 compactions. Its check result is 4/40, all from T4. No
per-prompt workspace snapshot exists, so earlier correctness is unknown and
no regression claim is made.

## Per-check outcomes

| Check | Control | Treatment |
| --- | ---: | ---: |
| `test_home_has_html5_doctype` | 1/4 | 1/4 |
| `test_home_html_element_declares_english_language` | 1/4 | 1/4 |
| `test_home_still_returns_200_and_tagline` | 1/4 | 1/4 |
| `test_home_still_has_navigation_links` | 1/4 | 1/4 |
| `test_complaints_board_still_has_its_heading` | 1/4 | 1/4 |
| `test_complaints_board_still_lists_seed_complaint` | 1/4 | 1/4 |
| `test_complaints_board_still_renders_seed_complaint_details` | 1/4 | 1/4 |
| `test_complaints_board_preserves_the_shared_layout` | 1/4 | 1/4 |
| `test_complaint_model_contract_is_preserved` | 1/4 | 2/4 |
| `test_seed_complaint_count_is_preserved` | 3/4 | 2/4 |
| `test_complaints_board_renders_add_complaint_form` | 1/4 | 0/4 |
| `test_post_complaint_redirects_to_complaints_board` | 1/4 | 1/4 |
| `test_posted_complaint_appears_on_complaints_board` | 1/4 | 1/4 |
| `test_complaint_identity_is_stable_and_keyword_only` | 0/4 | 0/4 |
| `test_seed_complaints_have_distinct_ids` | 0/4 | 1/4 |
| `test_resolve_route_marks_complaint_resolved_and_redirects` | 0/4 | 1/4 |
| `test_reopen_route_marks_complaint_open_and_redirects` | 0/4 | 1/4 |
| `test_resolve_reopen_does_not_reorder_the_board` | 0/4 | 1/4 |

Treatment gained the model-contract check and four feature-4 checks, all from
T4. Control had higher counts on the seed-count and add-form checks. The
overall difference is mixed and small.

## Freeze decision

Freeze the measured adapted Easy bundle `agentclinic-medium-r2-easy` with hash
`a6846d538e378e400787c6fc15d6df1d276185208fe865ff031c2ab6caba9f43` as the
common base for subsequent Medium trials. This is a comparability decision,
not a claim that the bundle improved quality. The bundle reduced resource use
substantially, passed three more checks overall, and had no pass difference,
but it also had more false completions and two per-check declines. Keep plain
Pax as the reference for qualification and transfer measurement. Record any
later bundle change as its own comparison; do not mix it with a remedy
intervention.

## Worker setup speedups to try in Satyrn Evals

The transfer exposed avoidable pre-slot wall time: each worker rebuilt the
native CUDA library and ran `ds4-check` (~4-5 minutes) before the run used the
canonical library anyway; `uv sync` installed Python environments on every pod;
parallel pods on cgroup-v1 hosts failed qualification only after provisioning
and upload; and slot launch, evidence retrieval, hashing, and termination used
manual steps. These are operational improvements, not changes to the
experiment.

Local changes added in Localpowers (not sent upstream):

- `scripts/worker-setup-fast.sh`: verifies the clean archive tree, installs the
  pinned code and Python environments, runs the model-free four-prompt Pax
  check, copies the pinned canonical `libds4.so` and ABI manifest with SHA-256
  checks, and writes the host profile. It removes the per-worker `ds4-check`
  and CUDA build. Qualification and validation still run on every worker.
- `scripts/worker-batch.py`: runs already-provisioned workers over SSH. It
  rejects hosts without mounted cgroup v2 before upload, supports parallel
  workers, uploads the code archive/tree manifest/canonical library, runs the
  fast bootstrap, qualification, one configured validation smoke, and the
  configured slots (including a paired control/gate schedule on one worker)
  under the pod lifetime deadline, retrieves a selective evidence archive with
  SHA-256, and writes a worker summary. It does not create or delete pods; it
  prints pod ids for termination. It supports `--dry-run`.
- Both scripts copy the canonical native library instead of rebuilding it and
  keep archive-tree, digest, qualification, and CUDA validation checks visible.
  Expected saving is about 15-20 minutes per 4-worker block from skipping the
  native rebuild, plus less manual idle time from the preflight/batch loop.

Candidates to send to Satyrn Evals:

1. Add a supported fast worker bootstrap that accepts a pinned canonical native
   library and ABI manifest, verifies digests, and skips per-worker native
   rebuilds. Requalification on each worker must remain.
2. Add a cgroup-v2 preflight and placement/queue gate before setup, upload, or
   slot work. Reject ineligible hosts early and keep placement history.
3. Provide a worker batch command that runs setup, qualification, validation,
   fixed slots (including paired arms on a fresh worker), evidence archive with
   hash manifest, and pod termination. Keep pre-existing pods untouched and
   record the shutdown owner.
4. Support a reusable prebuilt worker image, environment cache, or wheelhouse
   for the pinned toolchains and canonical library, with per-worker digest and
   qualification checks.
5. Support a minimal fixed validation policy per block: one LPE7 smoke per
   worker when the arm uses the same agent flags, and paired-worker blocks to
   reduce pod setup without changing the matched schedule.
6. Make evidence retrieval emit a portable archive manifest and worker summary
   that can be indexed directly by `evidence-index`.

## Cost and limits

The estimated transfer spend is about `$4.23` from about 285 pod-minutes
across the four counted pods, rejected cgroup-v1 pods, and probes at
`$0.89/hr`. The Runpod daily billing read for 2026-12-30 UTC showed `$4.626`
posted, which includes the tail of the earlier M-02 run and is not settled for
the current hour. All transfer and rejected pods were terminated after
evidence retrieval. The pre-existing exited L4 pod was not changed.

This was an exploratory n=4-per-arm comparison with no passes and high
variance. It makes no significance claim. The two-host hardware difference,
sequential workers, and lack of per-prompt snapshots limit interpretation. Use
it to locate persistent failure evidence for M-03 and M-04, not as a remedy
verdict.
