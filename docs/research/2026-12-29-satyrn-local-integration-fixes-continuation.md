# Satyrn local integration fixes continuation

- Date: 2026-12-29
- Continuation of [Satyrn local integration fixes](2026-12-26-satyrn-local-integration-fixes.md).
- Scope: upstream work index after E-05. This record keeps four states separate:
  proposed, implemented locally, integrated locally, and delivered upstream.
- Authority: this record gives no approval to spend, provision, upload, file
  issues, push, or merge.
- Role: official log of local integration fixes, findings, and upstream
  ticket candidates for Localpowers.
- Log rule: later dated sections supersede earlier status bullets in this
  file when they disagree.

## Local state

| Repository | Branch or worktree | Commit | State |
| --- | --- | --- | --- |
| Localpowers | `main` | `4b24f48` | Records the E-04 n=16 CUDA repeat and earlier corrected E-04/E-05 measures and scorecards. Local only. |
| Satyrn Evals integration | `integration-agentclinic` worktree | `1d495ad` (code merge `411220b`) | `origin/main` `d41d763` merged at `411220b`; local contract repairs, cases, and evidence CLI kept. Nono supervisor and `nono-py==0.16.0+satyrn.1` adopted. |
| Satyrn Evals Medium branch | local branch `feat/m01-medium-qualification` | `0edb9f0` | Historical local r2 revision (worktree removed). The corrected r2 case is integrated through `ba7e284`. Paid Medium grading still needs approval. |
| Satyrn Agent integration | `integration-agentclinic` worktree | `1972abc` | `origin/main` `526070f` merged at `040b65a`; #112 stock prompt sequence routing adopted, local Pax sequence support kept, duplicate patch `0122` removed. |
| ds4-py integration | `integration-agentclinic` worktree | `03849bb` | `origin/main` `8b382dc` merged at `05137c3`; upstream #94/#97 plus local capability composition and Pax sequence support. |
| Satyrn Agent lock | `satyrn-agent` integration worktree | `8b382dc` | Agent `pyproject.toml` and `uv.lock` pin public ds4-py `8b382dc`. Local runs overlay the reviewed worktree `03849bb` through `scripts/install-local-ds4py.sh`. |

The retrospective event-search branch is merged into Localpowers `main` at `1bec288`. Branch `feat/model-free-runtime-checks` at `782b8ab` adds the model-free runtime checks. It is implemented locally and not integrated. Satyrn Evals contract repairs `168c304` and `7e90951` are integrated, and the paired offline regrade is complete.

## Upstream delivery status (2026-12-29)

The upstream cleanup thread merged the Satyrn Evals submission set into
`satyrn-evals` `main` and deleted the local fix branches after ancestry checks.
Upstream merges include PR #88, PR #78, and the later batch #66, #67, #68, #80,
#81, #83, #85, #89, #90, #91, #92, #93, #94, and #79. PR #79 merged at
`d41d76354c80e55bae363d831ef3c93c15dbc300` and closed issue #64. PR #81 was
narrowed to a test-only row under `Refs #33`; issue #33 stays open. Other later
merge commits include #67 `60bf3121d70358900b48dfc862c605fcc2424514`, #89
`a3aaf7f59986cad694e2e3f8fb68fa1e5913c367`, #93
`b3d043e40780fc7f1b6ec795ab5a5aca3d389132`, #94
`f80fabaa851f1a5e0a078b3b2e33952ae0b3fdc7`, #66
`41d76631a45d66244ea42f10de19f4ee9a3a9d4e`, #83
`7c569a98d91491335604b643da21e6348b7a4da1`, #68
`66b5e6ee93b9f84a91a16a95e5e2742fdc35ae69`, #80
`d872c7fd28cd25f29ff170eebba4eb50b8f67da1`, and #85
`c8debfa2d22a7e4f94c153c1ab14e395505e6d13`. Earlier Dec 27 merges were #90
`f7f40d0`, #91 `0ba3714`, #92 `1491d9c`, and #81 `38cf228`.

### Newly merged upstream items (2026-12-29)

- `satyrn-agent#111` (test-only Pax terminal group-kill) merged upstream on
  2026-12-29 at 21:34:16Z as
  `4986c2afa96295070d0db1fa4460e965032bbce4` from approved head
  `c4457c8a39904533777a1dd3b13e20508d892a98`. It changes
  `tests/e2e/model_free/_pax_terminal.py` and `test_harness_pax.py`. The remote
  branch is deleted. Local integration merged it at `3350f15`.
- `satyrn-evals#112` (closes #101; timeout and cleanup diagnostics plus model
  outcome reasons) merged upstream as
  `4b4e9bd6006378df4655bb5998abb3112805d710` from head
  `4297b6bac588aeea943edd8c8db2d09088fb8d87`. All CI checks passed on the head.
  The remote branch is deleted. The change keeps exit 124 on timeout with
  `CommandResult.timed_out`. It writes `outcome_reason: timeout` and
  `error.stage: stopped` with combined timeout and cleanup diagnostics. It
  marks `parser_error` and `request_limit` as valid model outcomes with CLI
  exit code 0. It adds `fixed_sample_pass_rate` and `outcome_reasons` to arm
  reports. Case files, graders, and manifest hashes did not change. Issue #101
  closed and the `blocker` label was removed; issue #100 stays open with
  `blocker` and `localpowers`, assigned upstream to `rochecompaan`. Local
  integration merged it at `a760b0c` and reconciled the local cleanup mapping
  to the upstream timeout contract; docs fix `45b601b` aligned ADR links.
- Upstream coordination note for `satyrn-evals#100`: it is open and assigned to
  `rochecompaan`; no competing local PR is planned. Local `168c304` is an
  interim static-AST patch in 14 case dirs. Its manifest hashes differ from the
  original upstream hashes and from the future Roche revision. Keep
  `case_sha256` groups separate and requalify before runs after the new revision
  lands.
- `satyrn-agent#120` (closes #118; child-shell TMPDIR and leading-slash
  workspace paths) merged upstream as
  `300f7829189154b4d0f920485a7c8aa568571f9d` from head
  `9127853c6a57f313ee408f7a6a7bc3aa6c437173`. All 6 CI checks passed. The
  remote branch is deleted. It adds `SatyrnLocalWorkspace` with `TMPDIR` in
  `LocalWorkspaceBackend.env`, leading-slash path normalization in
  `SatyrnFileSystem` and `SatyrnPiProfile`, and spill-handle normalization in
  `SatyrnWorkspaceOverflowStore.read`. No native patches changed. Issue #118
  closed and the `blocker` label was removed; labels are `bug` and
  `localpowers`. Local integration merged it at `3350f15` and added the Darwin
  `mktemp` template in test code at `caaaadd`. The change does not touch the
  Pax four-prompt in-process sequence fix at `faf06ea` and `65584c7`.
- Label and close housekeeping from the same cleanup records that
  `rochecompaan/ds4-py#88` closed COMPLETED because merged #94 `59b2be9` fixed
  it, and `localpowers` was added to `satyrn-evals#29` (closed), `#33` (open),
  `#100` (open, keeps `blocker`), and `#101` (closed, keeps `localpowers`).

### Newly merged upstream items (2026-12-30)

- `ds4-py#98` (`fix/prompt-sequence-minors`, Refs #97) merged upstream as
  `b3a7dcca32410bb74e6cacb50d084450fd3cf250` from head
  `319b901cc644983473b285b9b0701ed6c3c62d7f`. All 6 CI checks passed before
  merge. The remote branch and local temporary worktree are deleted. The
  runtime change catches `RecursionError` in `_read_prompt_sequence` and raises
  `Ds4pyError` with the path and error message. It also fixes two docs lines.
  Valid sequences and valid runs are unchanged. Local integration merged it at
  `93e3a8b`; the installer pin is `93e3a8b`, and full tests passed 3,357 with
  23 skipped. Issue #96 stays closed.
- `satyrn-evals#113` (`test/timeout-outcome-minors`, Refs #112) merged upstream
  as `06d9e9255acf4a65be3a104a1d1b337a9c94451c` from head
  `3ca1d682e7cd8f71c09d0a41738c48010833d91e`. The merged file blobs match the
  reviewed head. All CI checks passed on the head after a macOS runner queue
  rerun. The remote branch and local temporary worktree are deleted. The change
  types `ArmSummary.outcome_reasons` with `OutcomeReason` keys, adds
  `outcome_reason` to one `docs/run-evals.md` field list, and adds three
  `timed_out` sequence merge tests. Trial behavior, report schema version,
  case files, and case hashes are unchanged. Local integration merged it at
  `c9ae111` and kept its configuration-block docs; full tests passed 903 with 28
  skipped and 98 subtests. No issue closed.
- `ds4-py#99` (`test/pty-interrupt-race`, test-only pty flake fix) merged
  upstream as `e5fa3f2b2230396cbdde0e8aa61922b8d958452c` from reviewed head
  `e2a2259ae93ede1c87fc277f40ae87c31c022018`. All 6 CI checks passed before
  merge. The diff changes `tests/bench/test_bakeoff_restore.py` only; no
  production code or valid-run behavior changed. The remote branch and local
  worktree are removed. Local integration merged it at `baed864`; full tests
  passed 3,357 with 23 skipped, and the installer overlay pin is `baed864`.
  No issue closed.
- `satyrn-evals#114` (upstreamed `evidence-index` command and spec/ADR,
  `Refs #73`) merged upstream as
  `4ce44742bc34b8f3e3480a0a86b302aca8d86b62` from reviewed head
  `d9cbb416176c3ef6a7ab7722234e4fbb44ec4f4a`. All CI checks passed; the
  merged file blobs match the reviewed head. The change adds the upstream
  hardened `evidence.py`, `test_evidence.py`, spec, ADR split, docs, and CLI
  command with no case hash changes. Local integration merged it at `ede74b9`
  and recorded the sync at `61e3986`. The upstream hardened evidence code and
  tests are kept; local ADR numbering is preserved with ADR 0017 for the
  upstream ADR 0006 retention policy and ADR 0008 for the index command.
  Local manifest fields and both Medium r2 case hashes are unchanged. See the
  Full suite: 908 passed, 28 skipped, 98 subtests; static gate and strict
  site build passed.
- `satyrn-evals#73` closed as `CLOSED` / `COMPLETED` after `#114` merged. Both
  Localpowers ADR 0003 links to the merged upstream ADR 0008 and raw evidence
  index design returned HTTP 200 after merge; all five acceptance criteria are
  met. Labels on the closed issue are `localpowers` only. The closing comment
  cites `4ce4474` and the verified links. Only `satyrn-evals#100` remains an
  open `blocker`-labeled issue.

Other upstream delivery facts:

- `satyrn-evals#108` (`feat(nono): use the Nono supervisor for macOS cleanup`,
  by `rochecompaan`) merged upstream on 2026-12-29 at 15:17:02Z as
  `bdade3067cf1b8b32f085c235a26193575172c40`. It closed `satyrn-evals` issue
  #54 and issue #96. Issue #54 is processed upstream through #108, not through
  a separate #96 pull request; satyrn-evals issue #96 also closed. Both issues
  are closed. The PR removed the custom macOS process tracker and delegates to
  the Nono supervisor. It pins `nono-py==0.16.0+satyrn.1`, a fork with a
  locked Rust build, replacing plain `0.16.0`. The next `satyrn-evals`
  `origin/main` merge includes #108, #79, #80, and #85 and can overlap local
  `nono/` code and `uv.lock`; reconcile those at the held integration sync.
- `ds4-py#94` (`fix/restore-repeated-message`) merged upstream on 2026-12-29 at
  `59b2be97e054365012d712515b0a0d0952e6210d`. It is not in the Agent lock
  pin `fb813a8`.
- `satyrn-agent#110` (`upstream/eval-metadata`) merged upstream as `1d0a0c6`.
- `ds4-py#97` (prompt-sequence CLI; closes issue #96, not PR #96) was
  squash-merged upstream on 2026-12-29 at 16:24:52Z as
  `8b382dc33370b1a0b582d4684527a50b3fd7ab19`. It adds
  `--prompt-sequence-file` to stock non-interactive `ds4py` CLI, with
  `--prefix-file` and `--trace` across the sequence. Issue #96 is closed and
  the remote `feat/prompt-sequences` branch is deleted.
- The local `caa0efa` ds4-py integration commit is the Pax per-prompt child
  sequence launcher resuming a session ID. It is not upstream `8b382dc`.
  Reconcile the local Pax sequence code and integration pin against upstream
  `8b382dc` at the next integration sync and update
  `integration/agentclinic-bonsai9b.lock.json`,
  `integration/agentclinic-bonsai9b.md`, and `PATHS.md`.
- `satyrn-agent#112` merged upstream on 2026-12-29 at 16:49:46Z as
  `ca943bb8cf28986fa4080a277233036e35dfe2d0`, after `rochecompaan` approved head
  `15dd41b6f9bf9af1060d8f10f8bc6969f6090cf7` with all 6 CI checks green. The
  merge tree hash matched the head tree hash. No issue auto-closed. The remote
  `upstream/prompt-sequences` branch and local branch and worktree were removed,
  and the `blocker` label was removed.
- Upstream Satyrn Agent `main` now pins ds4-py
  `8b382dc33370b1a0b582d4684527a50b3fd7ab19` in `pyproject.toml`, `uv.lock`,
  and the CI ds4-tools checkout ref, and routes prompt sequences through
  upstream `ds4py.agent_cli.command()`.
- Local integration branches still carry separate local sequence and Pax
  launcher commits (`ds4-py caa0efa`, `Agent cf16f29`) and an older Agent lock
  pin. Reconcile them on the next `integration/agentclinic-bonsai9b` sync with
  `origin/main` (`ca943bb`) and update lock JSON, markdown, and `PATHS.md`.
- `satyrn-agent#108` (`fix(ds4): stage session payloads under TMPDIR`) merged
  upstream on 2026-12-29 at 16:58:43Z as
  `526070fb4521c9f3caf7ca730db0d2741b66efc5`, from approved head
  `891818c5138d0e456190fec705ffbdaf131cf1d6`, with all 6 CI checks green. It
  added one native patch file,
  `patches/qwen35/0075-fix-ds4-stage-session-payloads-under-TMPDIR.patch`
  (+34 lines), so `ds4_session_stage_payload` uses `TMPDIR` with `/tmp`
  fallback. No issue auto-closed; `satyrn-agent#101` was already closed by
  merged PR #110. The remote branch, local branch
  `fix/ds4-configurable-session-temp`, and its worktree were removed.
- At the next `satyrn-agent` `origin/main` sync, compare upstream patch `0075`
  with the local integration's higher-numbered Bonsai patch range (`0113` to
  `0122`) and check whether the local branch also stages payloads or overlaps.
  Also reconcile the `#112` ds4-py pin and sequence routing changes.
- `satyrn-agent#111` merged upstream on 2026-12-29; see `Newly merged upstream items (2026-12-29)`.
- The Satyrn Evals integration branch has not yet merged the new `origin/main`
  tip. The next integration sync must also update its lock and markdown
  records.

The GitHub labels `localpowers` on `satyrn-evals`, `satyrn-agent`, and
`ds4-py` and `blocker` on the two `satyrn-ai` repositories now index the
Localpowers submissions and blocking items.

## Status terms

- Proposed: recorded in this index. No implementation exists. The owning
  project must approve the cycle.
- Implemented locally: code or documents exist on a local branch or worktree.
- Integrated locally: a reviewed change is on a local integration branch or
  Localpowers `main`.
- Delivered upstream: a change is on a public upstream branch or merged
  upstream.

None of the post-E-05 items in this record is delivered upstream.

| Work item | Proposed owner | Local implementation | Local integration | Upstream delivery |
| --- | --- | --- | --- | --- |
| Terms and reporting rules | Satyrn Evals | Localpowers glossary and SDD | Localpowers `main` at `a29582c` | None |
| Grader isolation and Medium contract | Satyrn Evals | `Satyrn Evals 7e90951` | Satyrn Evals integration worktree at `7e90951` | None |
| Easy static contract repair | Satyrn Evals | `Satyrn Evals 168c304 and 7e90951` | Satyrn Evals integration worktree at `7e90951` | None |
| E-04 and E-05 paired regrade | Localpowers and Satyrn Evals | `Localpowers f855434` corrected measures and 224 scorecards. `Satyrn Evals 7e90951` regraded 271 of 272 retained submissions. | Localpowers `main` at this record update | None |
| Goal exhaustion attribution | Satyrn Agent and Satyrn Evals | `Satyrn Agent be15c7b; Satyrn Evals 06f38fd` | Agent and Evals integration worktrees at `be15c7b` and `a515d85` | None |
| Public-record reporting CLI and runner identity | Satyrn Evals and Localpowers | `Localpowers 010ee59` | Localpowers `main` at `a29582c` (through `b59eee8`) | None |
| Permanent evaluation and budget-index rules | Satyrn Evals and Localpowers | Localpowers SDD, glossary, and public-record CLI support | Localpowers `main` at `a29582c` (through `b59eee8`) | None |
| Automated acceptance checks | Localpowers and Satyrn Evals | `Localpowers 010ee59` | Localpowers `main` at `a29582c` (through `b59eee8`) | None |
| Case composition study | Satyrn Evals | None | None | None |
| Pax sequence launcher and ds4-py pin | Satyrn Agent, ds4-py, and Satyrn Evals | Agent `cf16f29` and ds4-py `caa0efa` | Local integration worktrees | Stock `ds4py` prompt-sequence CLI merged upstream at `8b382dc` (PR #97, issue #96). `satyrn-agent#112` merged upstream at `ca943bb` with pin `8b382dc`. `satyrn-agent#108` merged upstream at `526070f` for patch `0075`. Local Pax sequence launcher `caa0efa` and `cf16f29` remain local. Agent #111 remains open. |

The upstream Satyrn Agent merge `ca943bb` is at
`ca943bb8cf28986fa4080a277233036e35dfe2d0`.
| CUDA worker variation and seed controls | Satyrn Evals, Satyrn Agent, and ds4-py | None | None | None |
| Retrospective Easy event search | Localpowers | Markdown record: [event search](2026-12-29-easy-pathology-event-search.md) | Localpowers `main` at `1bec288` | None |
| Evidence admission threshold | Localpowers and Satyrn Evals | Localpowers SDD, glossary, and roadmap | Localpowers `main` at `1bec288` | None |
| Configuration in Easy | Localpowers and Satyrn Evals | Localpowers glossary, roadmap, and this record | Localpowers `main` at `1bec288` | None |
| Model-free runtime checks | Localpowers | `Localpowers 782b8ab` on branch `feat/model-free-runtime-checks` | None | None |
| Shell presentation and command outcomes | Pydantic AI Harness, Pax, Satyrn Agent, Satyrn Evals, and Localpowers | Local probe evidence only. No production change. | None | None |
| Final-request and wrap-up investigation | Satyrn Agent, ds4-py, and Satyrn Evals | Local trace and probe evidence only. No production change. | None | None |
| Minimal-launch loop detector and tool availability | Pax, Satyrn Agent, ds4-py, and Satyrn Evals | Local probe evidence only. No production change. | None | None |
| Easy follow-up studies and LPE3 efficiency study | Localpowers and Satyrn Evals | Proposed. No local implementation. | None | None |
| CUDA pre-baseline qualification order | Satyrn Evals, Satyrn Agent, ds4-py, and Localpowers | Procedure in this index and roadmap. No run. | None | None |

## Terms proposal

Status: proposed for Satyrn Evals. Implemented locally and integrated locally
in Localpowers at `a29582c`. Delivered upstream: no. Localpowers adopted the
learner and operator terms in the [glossary](../glossary.md) and the evidence
rules in [SDD](../sdd.md).

The proposal defines these shared terms and fields:

| Term or field | Proposed Satyrn Evals meaning |
| --- | --- |
| Trial and repeat | A trial is one execution of one case with one configuration. A repeat is another planned execution under that configuration. A public record is the authoritative JSON result. |
| Planned trial | One entry in the schedule. Give it a stable ID before execution. Link the entry to the run ID when available. Distinguish unstarted, started without a record, and recorded. |
| Arm and CLI arm label | An arm is a configuration under comparison on the same case and grader. The `--arm` label is metadata. It cannot establish comparability. |
| Control and treatment | The control is the reference condition. The treatment is the change under study. A control can contain assistance. |
| Worker | The execution resource assigned to a planned trial. Keep the worker identifier separate from the physical device identity. |
| Experiment and comparison | Reuse the Pydantic term for a dataset evaluation. A comparison can link several evaluations through an explicit design. |
| Case manifest and evidence manifest | Reserve the case manifest for approved cases and hashes. An evidence manifest lists retained files, sizes, and hashes. |
| Fixture proof, host qualification, and smoke trial | Use `qualify` for the known-good and known-broken fixture proof. Test the host separately. A smoke trial exercises the live path outside the counted sample. |

Use `known-good baseline` and `known-broken baseline` for fixtures. Use
`no-help model baseline` for the Localpowers starting measurement. Call the
reference in E-05 the control. Replace `result record` and `trial record` with
`public record` when the text means `result.json`. Preserve `block_id` and
`slot` for runner compatibility.

Keep lesson, Feature, and Stage in Localpowers. Use Plain and Remedy for new
historical Easy displays. Keep `LPE Easy collection` as a searchable alias.
Satyrn Agent `--remediations minimum` selects a different deterministic policy.
Leave it off for Easy.

## Grader isolation and Medium contract fixes

Status: implemented locally and integrated locally in Satyrn Evals at
`7e90951`. Branch `fix/grader-isolation-contract` at `ba7e284` adds the
isolation and contract fixes at `a515d85`. Contract repairs `168c304` and
`7e90951` accept retained valid forms and fix the paired regrade findings.
Formal review and upstream delivery remain open. Read the
[regrade assessment](2026-12-29-e04-e05-regrade-assessment.md).

At Satyrn Evals `400066d`, the complaints-board `_contract.py` and its derived
cases imported `models.py` in trusted pytest. The Medium r2 contract also had
source-syntax checks that disagreed with the prompt contract. The fix changes
both areas:

- The affected graders no longer import `models.py`. They read workspace files
  with `ast` and `Path.read_text`, and use the HTTP interface for pages, forms,
  redirects, status changes, and IDs. No runtime probe path was added. Fixture
  proof and trials continue to use the shared application and verifier tree
  and request builders. Regressions prove that hostile workspace code cannot
  write a verifier marker or stop pytest with exit code 0, and that an early
  application exit fails HTTP checks instead of passing them.
- The Easy complaints-board contract follows its instruction: positional
  `Complaint(agent_name, text)` and a fresh timezone-aware timestamp. Dataclass
  and plain class forms are accepted when the structure supports both. Keyword
  and appended seeds are accepted.
- Medium r2 requires dataclass syntax: `@dataclass` or
  `@dataclasses.dataclass`, with `field` or `dataclasses.field`. Plain classes
  and keyword-only dataclass construction fail. It accepts `__post_init__`
  only when the timestamp field defaults to `None` and the method assigns a
  fresh UTC `datetime.now` value. Fixed values, naive calls, and non-UTC
  timezones fail.
- Medium r2 requires `id` after `agent_name`, `text`, and `timestamp`, with an
  automatic unique ID factory, not a value recomputed from list position.
  `status` defaults to `open`. Seed parsing accepts positional, keyword, and
  appended seeds.
- The ISO date matcher accepts a date with a time suffix and rejects wrong
  dates. Redirect following is disabled by default.
- The broader Medium r2 contract matrix stays separate from the known-good and
  known-broken fixture proof.

Case hashes:

- Base `agentclinic-workshop-01-complaints-board`: current manifest hash
  `53802b56d877ab9556cba9165625df37ff06b156a1a517546c631b9616370bfc` after
  the contract repair. The original hash was
  `fd87aff3efd15af714e324af44ba81f9c7c54eb333c5dc6a4b3ebca4f0d19faf`.
- Corrected `agentclinic-medium-r2`:
  `78db1fa4efcde1e72665c0a8ca11d036d0426b24176c5abfc6de49fb6f842a0a`.
  The old `0edb9f0` hash was
  `8613af08c40a267343eebd85bd40322131f4dcc337668c0b4b17550660deaa31`.
- All 14 derived complaints-board case hashes changed in `cases/manifest.json`.

Verification: `satyrn-evals qualify` passed for all 14 complaints-board cases
and Medium r2 before the contract repair, and for all 14 complaints-board cases
after the repair at `7e90951`. The full Satyrn Evals suite passed 865 tests
with 22 skipped and 34 subtests. Static gate and strict site build passed.
Open risks: the static contract remains conservative. A runtime import error
can pass a static check, and unusual dynamic expressions can still be rejected
or accepted incorrectly. The completed regrade records these limits.

Regrade inventory facts:

- E-04: 32 planned trials, 32 public records, 32 verifier workspaces, 0 launch
  digest files, 0 final digest files, and 32 of 32 run IDs match the worker
  summaries.
- E-05: 192 planned trials, 192 public records, and 192 verifier workspaces.
  191 final workspace digests match. Slot 111 has a partial verifier workspace,
  a digest mismatch, and no check observations. All 192 run IDs match the
  worker summaries.
- Mac `lpe-easy-collection-n4`: 8 public records and 8 workspaces, with no
  launch or final digest files.
- Mac `lpe-easy-collection-n8`: 16 public records and 16 workspaces, with no
  launch or final digest files.
- `lp5c-acceptance-n8`: 24 public records and 24 workspaces, with no launch or
  final digest files.
- Four exploratory roots have a run directory but no top-level `result.json`:
  `e04-pax-local-smoke-2026-12-28`, `lpe2-name-layout-n2-2026-12-28`,
  `lpe2-name-layout-n4-2026-12-28`, and `lpe5-quiet-pytest-2026-12-27`.
  `satyrn-agent-workshop-n6-2026-12-27` has 14 run directories and 13 top-level
  public records. Give these roots a separate disposition before a claim covers
  every historical submission.

Regrade isolated copies without inference. Keep the original public record,
original validity, and original costs. Write a linked, separate assessment with
the original run ID, workspace identity, revised case and grader hashes, and
each changed check. Do not count a regrade as a new trial. Report missing
submissions explicitly. Repeat inference only for affected claims that need
fresh evidence. A changed task input needs a fresh comparison.

## Goal exhaustion attribution

Status: implemented locally and integrated locally in the Satyrn Agent and
Satyrn Evals integration worktrees. Formal review and upstream delivery stay
open. Read the dated correction in
[E-03 LP5c corrections](2026-12-29-e03-lp5c-corrections.md#dated-correction-2026-12-29).

Satyrn Agent `be15c7b` attributes every consumed output retry and terminal
refusal to its source within the current run. A retry counts as `goal` only
when the Goal verifier rejected the immediately preceding output attempt.
`goal_exhausted` is emitted only for `OutputRetriesExceeded` with no output
tool, `last_cause == "model_retry"`, the fixed Goal retry budget, no prior
acceptance, and source history containing exactly `retries + 1` entries all
attributed to `goal`. The state resets between prompts and runs. Mixed causes,
other output validators, empty responses, parser failures, request limits, and
unknown or non-Goal causes remain agent failures with no `goal_exhausted`
event. Both flags remain off by default.

Satyrn Evals `06f38fd` adds public-record tests. Genuine Goal exhaustion records
`status: failed` and `mechanical_status: valid`. Mixed and non-Goal causes
record `status: agent_failed` and `mechanical_status: invalid`. No Satyrn Evals
production change was needed.

The observed cases follow.

| Scripted responses | Goal rejections | Emitted `goal_exhausted` | Disposition |
| --- | ---: | --- | --- |
| Three rejected answers | 3 | Yes | Genuine Goal exhaustion |
| Two empty responses, then one rejected answer | 1 | No | Mixed causes, invalid |
| Rejected answer, empty response, rejected answer | 2 | No | Mixed causes, invalid |
| Rejected answer, then two empty responses | 1 | No | Preserve the non-Goal failure |

Verification:

- Satyrn Agent focused acceptance tests: 27 passed.
- Satyrn Agent model-free tests: 779 passed.
- Satyrn Agent portable shell suite: 53 passed.
- Satyrn Agent abnormal tests: 33 passed.
- Satyrn Agent static gate: passed.
- Satyrn Agent coverage gate: tests passed, but the coverage gate remains open
  at 97.86% against the required 100%. The missing lines and branches are
  existing gaps outside this change.
- Satyrn Evals focused acceptance verification tests: 20 passed.
- Satyrn Evals full suite: 813 passed, 22 skipped, 34 subtests passed.
- Satyrn Evals static gate and strict site build: passed.

LP.5c had zero Goal rejections. This defect did not determine the historical
LP.5c verdict. The sample, records, validity, costs, decision rule, and positive
verdict remain unchanged.

## Public-record reporting CLI and runner identity checks

Status: implemented locally and integrated locally in Localpowers at `a29582c`
(through merge `b59eee8`). `73659f8` adds the summary-based audit and reporting
CLI. `010ee59` adds direct public-record reads, runner identity checks, design
freeze checks, and the 12 automated acceptance checks. The Satyrn Evals
reporting commands remain proposed. Satyrn Evals has the integrated grader
isolation and Medium contract change at `a515d85`. It has no reporting CLI
change. Keep the formal review open.

The local CLI is in `src/localpowers/audit.py` with the entry point
`python -m localpowers`. It also uses `public_record.py`, `identity.py`,
`runner.py`, and `scorecard.py`. The design is
[evaluation reporting CLI design](../specs/2026-12-29-reporting-cli-design.md),
the active public-record plan is
[reporting public records plan](../plans/2026-12-30-reporting-public-records.md),
and the user guide is [evaluation reporting CLI](../reporting-cli.md).

The public-record slice distinguishes `recorded`, `invalid`, `incomplete`,
`started_without_record`, and `unstarted` planned trials. Public record
validation is standard-library only and follows the Satyrn Evals v4 and v5
schema. The same validity, check, and measurement layer feeds the report and
scorecard. Identity matching covers case ID and hash, grading contract,
configuration, worker, seed, weights, host and model profiles, native library,
installed sources, instruction, inputs, effective tools, sampling, command, and
model or agent. Contradictions, duplicates, unexpected records, unapproved
cross-case comparisons, and grader changes fail the audit. The runner requires
preflight identity evidence, freezes the design digest before the first counted
trial, refuses a changed digest, and records a dated proof exception when proof
is absent. JSON schema version 2 is emitted first. The 71 local tests passed.
Static checks and the strict site build passed. The full CLI review did not
return a usable verdict within provider limits. Keep the formal review open.

Known limits:

- Native library and installed source observations use the local
  `identity-evidence.json` sidecar until Satyrn Evals records them.
- The current Satyrn Evals `preflight-identity` command does not supply the new
  required evidence fields. New counted runner slots fail preflight until
  Satyrn Evals adopts the extended contract. This is the intended safety
  failure.
- Historical E-04 and E-05 archives need extracted public records and artifacts
  for public-record mode. Otherwise they stay in legacy summary mode with the
  stated limitation.
- Historical plans that compare more than one case ID in one lesson need an
  approved comparison declaration with one qualified task and one grading
  contract.
- The CLI does not authenticate artifacts with a cryptographic signature. It
  gives no tail percentile, cross-block ranking, causal claim, or significance
  claim.

E-04 lacks the follow-up measure in all 32 summaries. E-05 includes a verifier
failure with no check observations. Preserve these gaps.

Satyrn Evals `runtime/report.py:104-149,181-222` discovers existing records,
uses valid-only rates, and ranks arms per case. Directory enumeration cannot
establish an absent scheduled trial. Preserve the existing command for
compatible consumers. Prototype these proposed commands:

```text
satyrn-evals compare --design DESIGN --run-root ROOT
satyrn-evals audit --design DESIGN --run-root ROOT
```

Support several worker roots and a read-only evidence index. Bind every
planned trial to its comparison, block, position, case ID and hash, grading
contract, configuration, worker, and seed. Match by stable IDs. Reject
duplicate or unexpected links. Keep absent, incomplete, and invalid states
distinct. Allow comparison across case IDs only through a declared comparison
with the same qualified task and grading contract. Preserve each case identity.
Never silently join blocks by arm label.

The Localpowers runner now checks the observed weights digest, host and model
profiles, native library, installed sources, case, instruction, inputs,
effective tools, sampling, and command against frozen expectations. The
Satyrn Evals side remains proposed. Extend `preflight-identity` with weights
digest, host profile, model profile, native library, installed sources,
effective tools, and sampling. Move the shared validity, arithmetic,
measurement, and status rules into one Satyrn Evals contract. Otherwise
Localpowers and Satyrn Evals will have two permanent implementations.

Propose the schedule freeze and dated exception contract as
`<state-dir>/<block_id>/design-freeze.json` with canonical `design_sha256`,
freeze time, and optional dated `proof_exception`. Add observed fields or
artifacts to Satyrn Evals public records for `native_library_sha256`,
`installed_sources_sha256`, `effective_tools`, and runtime sampling and seed.
Never publish host paths, GPU UUIDs, prompts, or raw logs.

## Permanent evaluation and budget-index rules

Status: implemented locally and integrated locally in the
[glossary](../glossary.md) and [SDD](../sdd.md). The Localpowers
public-record CLI implements these rules for its report and scorecard output.
Automation and enforcement in Satyrn Evals remain proposed. Delivered
upstream: no.

Always report typical behavior and expensive failures together. A table with
only medians is incomplete. A faster failed attempt cannot earn an efficiency
verdict.

- Quality includes valid passes per planned trial, valid passes per valid
  trial, fixed and valid check fractions, per-check outcomes, and earlier
  regressions. Show invalid counts by cause. Keep an unobserved check separate
  from a failed check. Show missing records and unstarted trials.
- For all recorded trials and valid trials separately, give median, total,
  maximum, and coverage for input, output, and total tokens, turns, requests,
  tool calls, errors, compactions, and elapsed seconds. Show the cost of invalid
  trials and the largest contributors. At eight trials, show ordered values or
  the range. Avoid precise tail percentile claims with a small sample.
- Include total resources across all attempts per valid pass. With zero passes,
  report this ratio as undefined. Report the actual total expenditure. Keep
  initialization, idle time, billing, and parallel campaign elapsed time
  separate from summed trial seconds.
- Measure peak context occupancy separately. Cumulative tokens do not measure
  peak occupancy. Keep truncation, overflow, timeouts, and context loss visible
  as reliability outcomes.
- Use total tokens and model turns as the primary resource measures for the
  same model and tokenizer. Define the turn counter for both frontends.
  Distinguish model turns, requests, and prompt boundaries. Report both values
  even when they correlate. Use elapsed time as a secondary measure across
  hosts. Treat an explicit latency goal, wall timeout, or dollar cap as binding.
- Keep a missing measurement separate from a measured zero. Omit or mark
  unavailable measures that the evidence cannot supply.

The optional budget index applies to a complete matched sample. Let T be total
tokens per planned trial and R be total model turns per planned trial. Use all
trials, including invalid trials. Require complete measurements and positive
control values.

```text
control = 100
treatment = 100 × (w × T_treatment / T_control + (1 − w) × R_treatment / R_control)
```

Lower values mean less resource use. Start with equal weights for exploration
only. Report the two components, their correlation, and sensitivity to weights
of 0.25, 0.50, and 0.75. If the conclusion changes, report a tradeoff. Suppress
the index for missing data, zero denominators, or incompatible metrics. Do not
reward missing work. Keep quality, invalid rate, context safety, and cost
limits outside the index. Preregister the weights, quality tolerance, minimum
resource benefit, and failure limits before a deciding comparison. Retain the
original E-05 decision rule.

The local report reproduced these exploratory equal-weight indices. Each lesson
has its own control at 100. These scores measure resource use only.

| Lesson | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Index | 97.1 | 112.1 | 62.3 | 70.8 | 125.9 | 83.5 | 51.5 | 154.5 | 124.0 | 117.0 | 65.9 | 75.0 |

LPE1 changes from 88.2 to 105.9 when token weight increases from 0.25 to 0.75.
Report the tradeoff. LPE7 has the lowest index and lost valid check quality.
LPE12 had no follow-up events. Neither result justifies automatic adoption.

Do not use optional stopping. Fix the sample size before the first counted
trial. Do not stop on an interim result, add slots, replace a slot, or change
the order. If a cost cap or host stop prevents remaining slots, report the
block as incomplete and keep the started records.

## E-04 and E-05 correction facts

E-04 scheduled 32 trials across four cells. The 32 public records show 30 valid
trials and 2 invalid trials. Both invalid trials stay in the fixed sample.
Stock plain had 20 failed tool calls. Pax plain had 17 failed tool calls. The
original E-04 interpretation reverses this comparison. The E-04
preregistration required actual sampling and seed evidence. The public records
lack these values. Commit `3b8e15c` still described the counted approval as
pending. Commit `6eec360` recorded the completed fields with the results after
the block ended. See the dated corrections in the
[E-04 results](2026-12-29-e04-cuda-controls-results.md) and
[E-04 preregistration](2026-12-28-e04-cuda-controls-preregistration.md).

E-05 scheduled 192 trials across 12 pairs. The 192 public records show 160
valid trials and 32 invalid trials. Include LPE3 among the eight comparisons
with equal fixed pass counts. Of the 32 invalid E-05 trials, 28 reached the
request limit. The remaining four need separate dispositions:

| Slot | Finding | Follow-up |
| --- | --- | --- |
| 111 | Verifier transfer refused a symbolic link under `.venv`. | Reproduce the transfer with a fixture. Preserve the link restriction and identify generated environment files separately. |
| 122 | LPE7 control ended with `parser_error`. | Preserve the terminal parser cause in the public record and add a scripted regression. |
| 132 | LPE9 treatment exhausted tool retries. | Distinguish refused, unknown, and failed tools. Preserve the actual retry cause. |
| 190 | LPE12 treatment attempted 20,482 tokens in a 20,480-token context after three compactions. | Measure final serialized request size and reserve before dispatch. Test the boundary and recovery. |

LPE9 treatment slot 179 accounts for 84 of 99 tool errors. Keep all 99 in the
primary analysis. The most expensive treatment failure by tokens was a
different trial, position 36 with 45,872 tokens. Trace both. A tool-error count
alone cannot identify the largest resource loss. Compare its trace with a
productive trial and the control. Group adjacent calls by tool, normalized
arguments, error type, and intervening workspace change. Identify the first
repeated error, the first useful recovery, and the cost after the last useful
change. A sensitivity view can show the other 15 errors. Never remove the trial
from the verdict. Review the test edits at slots 82 and 178 before interpreting
intent. A file change alone cannot prove test weakening.

Regrades stay separate from original scores. Keep original public records,
validity, and costs. Publish paired regrades, limits, corrected measures,
block-aware scorecards, and both reviews. Record evidence that cannot be
recovered. Formal PR review stays pending until a pull request exists. No Easy
result automatically enters M-02.

Regrade completion: commit `f855434` adds corrected E-04/E-05 measures and 224
sanitized scorecard entries. The completed regrade at Satyrn Evals `7e90951`
covers 271 of 272 retained submissions and 223 of 224 counted E-04/E-05
submissions. E-05 slot 111 stays missing. One valid original pass changes to
failed: `pydantic-evals-20261229T054519Z-f03679`, because it uses a fixed epoch
timestamp. The other valid original pass counts stay unchanged. Original
validity, costs, and denominators stay unchanged. Two invalid Mac n=8 trials
pass all 13 checks on regrade but earn no valid pass. Of 29 static flags, 25
resolve and four stay genuine failures. Block-aware scorecard grouping remains
open.

## Automated acceptance checks

Status: implemented locally and integrated locally in Localpowers at
`010ee59`, through merge `b59eee8` and `main` at `a29582c`. The checks use small public-record fixtures
and a real end-to-end CLI invocation in `tests/test_reporting_acceptance.py`.
The Satyrn Evals side remains proposed. The checks prove that these errors
cannot reach a published verdict:

1. More passed checks with a lower valid check rate. Use LPE7 as a regression.
2. Lower median resource use with higher total cost. Use LPE5.
3. An invalid trial passes all hidden checks. Keep its partial evidence without
   awarding a valid pass.
4. A request-limit exit has a partial grade. Keep its original validity and
   costs.
5. A planned trial is unstarted or lacks a public record. Distinguish the two
   states.
6. Two records claim the same scheduled position, or one run ID appears twice.
7. A configured mechanism never acts. Use LPE12. Flag missing telemetry
   separately from a measured zero.
8. A declared comparison uses two case IDs. Accept an approved common contract
   and reject an unexplained grader change.
9. One worker accounts for most failures. Show the worker breakdown and all
   observations.
10. Generated text reverses a direction or switches denominators. Use E-04
    failed tool calls.
11. The score has no usable denominator, loses a metric, or changes direction
    with the weights. Suppress or qualify it.
12. A seed, weight hash, or registered design differs, or two blocks share a
    label. Stop or separate as applicable.

## Case composition study

Status: proposed for Satyrn Evals. No local implementation exists.

E-05 used ten case IDs. LPE1 used two. LPE2, LPE3, LPE4, LPE5, LPE7, LPE8, and
LPE9 each added a case to the base. LPE6, LPE10, LPE11, and LPE12 changed
runtime configuration. Preserve every published case ID. A repeat needs no new
case.

Compare the current copied directories with a proposed Evals command that
resolves a pinned source case plus declared input and workspace changes. Keep
runtime flags and model profiles separate. Reproduce an existing LPE1 case and
the historical remedy byte for byte before adding new combinations. Record the
source digest, ordered changes, resulting files and hashes, license, and
provenance. Keep the resolved case immutable. Require the normal case manifest
approval and fixture proof. Reject changes outside approved paths, collisions,
undeclared grader edits, and missing inputs. Prove that two clean resolutions
produce the same case. Decide whether to retain complete directories or recipes
plus immutable resolved artifacts. Do not replace the registry silently.

## Pax sequence launcher and ds4-py pin requirement

Status: implemented locally and integrated locally in the working trees. The
Satyrn Agent integration contains the local sequence fix at `cf16f29` and the
Goal fix at `be15c7b`. The local Pax sequence implementation is at `caa0efa`.
The Satyrn Agent lock still names `fb813a8`. Upstream stock `ds4py`
prompt-sequence CLI merged at `8b382dc` (PR #97 closes issue #96), and
`satyrn-agent#112` merged upstream at `ca943bb` with the `8b382dc` pin and
stock sequence routing. Local Pax sequence launcher `caa0efa` and Agent
`cf16f29` are not upstream. Reconcile the local integration branches with
`origin/main` at `ca943bb` on the next sync.

Evals integration `a515d85` in `sandbox/agent.py:549-668,712-724` supports Pax with one
prompt or a sequence. Agent `30171e0` in `cli.py:440-443` dispatches Pax before
the stock sequence handler. In ds4-py `caa0efa`,
`src/ds4py/pax_launcher.py:230-267` starts a child for each prompt. The first
child creates a session. Later children resume its ID. A nonzero exit stops
the sequence. Session continuity does not establish process continuity.

The Agent wrapper at `src/satyrn_agent/pax_launcher.py` replaced the parent
process at prompt one. A four-prompt model-free reproduction reached `execvpe`
on the first prompt. The loop did not continue. The locked ds4-py `fb813a8`
also lacks the sequence implementation.

The Agent change at `cf16f29` kept the parent for sequences. It kept
single-prompt replacement and refused unsupported builds explicitly. With the
reviewed ds4-py source, four simulated child launches used the same session ID.
Two prompts had identical text. A separate run stopped after child two returned
5. These probes operated the real launcher with child creation replaced. They
do not prove live history retention or sandbox compatibility. Kimi K3.1
confirmed that the launcher change keeps the sequence parent alive.

Make sure that the installed ds4-py matches after dependency synchronization.
Replace the private helper check with a public feature declaration upstream when
available. Carry both the Agent fix and the ds4-py pin requirement into the
integration report. Examine these items:

- Do a scripted two-prompt run, duplicate prompt text, early failure, and a
  clean next trial. Trace history, capability state, approvals, workspace,
  child costs, and event order. Examine whether the 200-request limit resets.
  Prove the scope of the 1,200-second timeout. Set explicit sequence and prompt
  limits before comparison.
- Compare the stock `run_command` and Pax `shell` contracts. Examine working
  directory, output bounds, timeouts, and error behavior. Examine tool
  registration, duplicate providers, and profile isolation. Report tools
  offered, attempted, refused, and completed. Keep unsupported completion
  follow-ups disabled and explicit.
- Put corrections in the owning repository. Record a failing example, fix,
  regression, and installed integration result for each gap. Carry the
  proposal to the integration report. Do not treat every frontend difference as
  a defect.

The E-04 remedy gave stock 6/8 and Pax 7/8. Median trial seconds were 78.6 and
143.1. Summed trial seconds per valid pass were 178.5 and 157.3. Stock used
138,045 tokens and Pax used 143,854 tokens. Their largest failures used 56,521
and 23,029 tokens. One more pass changes the per-pass ratio substantially.
Examine suitability against quality, reliability, and resource limits agreed
before a trial. After regrading, propose one fresh descriptive comparison if
needed. Use eight trials per frontend and condition for Plain and Remedy, 32
total. Reuse the evidence for single-feature readiness. Avoid a second study
solely to rank frontends.

## CUDA worker variation and seed controls

Status: proposed investigation for Satyrn Evals, Satyrn Agent, and ds4-py. No
local implementation exists.

Each E-05 worker operated two trials of each of the 24 conditions. Each worker
operated 48 trials in total.

| Worker | Invalid by round | Invalid | Request limit | Valid passes | Sum of trial seconds, rounded |
| --- | --- | ---: | ---: | ---: | ---: |
| 1 | 0, 0, 0, 2 | 2 | 2 | 9 | 6,679 |
| 2 | 1, 1, 2, 2 | 6 | 4 | 11 | 7,564 |
| 3 | 3, 3, 1, 3 | 10 | 9 | 6 | 9,482 |
| 4 | 1, 3, 5, 5 | 14 | 13 | 7 | 9,631 |

The invalid count differs by 12 across workers. Within each condition, randomly
reassign its eight outcomes to four workers with two trials each. The
exploratory probabilities of a spread at least this large were about 0.85% for
invalids, 1.21% for request limits, and 59% for passes. This calculation
assumes exchangeable trials. Time order, repeated requests, and several
comparisons limit its interpretation. Use it to prioritize diagnosis. It cannot
identify a faulty GPU.

The ten common control conditions had 14 passes in 80 trials. Invalid counts by
worker were 2, 2, 3, and 5. Their recorded configuration hashes differ. Do not
pool them for lesson decisions. Worker 4 had higher median output tokens per
trial second than worker 1. That ratio includes tool time. Use a separate
inference benchmark before blaming throughput.

1. Reconstruct first divergence by worker and time. Compare request bodies,
   tool errors, repeated actions, workspace state, compaction, and the last
   productive step. Preserve every worker.
2. Freeze the image, GPU model and architecture, driver, native build, weight
   digest, software, tools, and input bytes. Keep device UUIDs private. Make
   sure that allocation matches at startup and after each restart. A matching
   GPU model does not establish physical identity.
3. Register a crossover study. Replay the same scripted inputs and seeds on
   every worker. Balance order and cold and warm starts. Repeat after
   independent allocation. Compare first differing request or token,
   request-limit exits, checks, and resource use. Separate inference-only
   replay from live tool use.
4. Require a documented explanation or a bound on remaining variation. Balance
   each comparison across workers and order. Report each worker and the result
   after omitting each worker in turn. Keep the full sample primary.

Seed and sampling controls:

An unspecified seed policy or missing effective settings is a reproducibility
defect. Use a single fixed seed for diagnostic replay. For estimates, freeze a
list of distinct seeds before execution. Pair each repeat across conditions and
rotate the order. Record the requested and effective settings for every trial
and resumed process. Include temperature, top p, top k, sampler, seed, prompt
digest, and runtime versions. Document ignored parameters for greedy decoding.
Stop the counted run if required evidence is missing or inconsistent.

LPE11 recorded seed 1 in the model profile. Greedy outcomes differed even on the
same worker. Fixed seeds alone cannot hold kernels, tool output, or evolving
context constant. Compare actual serialized input before attributing
differences to inference.

## Retrospective Easy event search

Status: implemented locally and integrated locally in Localpowers `main` at
`1bec288`. Delivered upstream: no. The sanitized
record is [Easy pathology retrospective event search](2026-12-29-easy-pathology-event-search.md).

The search covers all 192 E-05 stock trials on CUDA, all 32 E-04 trials on
CUDA, and all 16 Mac n=8 trials. It keeps hosts separate and preserves the
original validity labels and denominators. It uses raw archives, public
records, event traces, and worker summaries. Raw extracts and analysis scripts
stay outside Git.

Main findings:

- A run of at least five consecutive identical calls affects 25 of 192 E-05
  trials (all invalid request-limit trials), 4 of 32 E-04 trials (3 valid and
  1 invalid), and 3 of 16 Mac n=8 trials (all invalid). The threshold has zero
  false positives from legitimate polling or retries after edits. It misses
  three E-05 request-limit trials with alternating calls.
- Repeated same-path writes with the same content hash affect 78 of 192 E-05
  trials (61 valid and 17 invalid), 13 of 32 E-04 trials (12 valid and 1
  invalid), and 5 of 16 Mac n=8 trials (4 valid and 1 invalid). Separate
  redundant rewrites, restores after changes, legitimate retries after a
  non-success result, and content matched at different paths. The content-hash
  signal finds the three E-05 loops missed by the five-call threshold.
- Shell metadata targets a completed process in 3 of 16 E-04 Pax trials: slots
  7, 27, and 32, all in Pax collection. All three passed the original grader.
  The script has no PID metadata for E-04 stock, E-05 stock, or Mac n=8. These
  zero counts have no comparable opportunity.
- A provisional Python annotation with prose such as `timezone-aware datetime`
  appears in 16 E-05 trials. The matching `SyntaxError` appears in 14 of them.
  E-04 repeats the review counts: 1 of 8 stock plain, 3 of 8 stock collection,
  0 of 8 Pax plain, and 5 of 8 Pax collection. Mac n=8 has 0. Nonexistent time
  API failures and template errors stay separate.
- Bare inline `python -c` or `python3 -c` appears in 109 of 192 E-05 trials,
  17 of 32 E-04 trials, and 9 of 16 Mac n=8 trials. These are usage counts and
  observed error counts. The traces do not measure interpreter paths or package
  origins. A clean CUDA sandbox check must precede a new Easy baseline.
- Unavailable tool calls appear in 20 of 32 E-04 trials, 37 of 192 E-05 trials,
  and 3 of 16 Mac n=8 trials. Use these counts for the tool-availability work
  below.

The record also lists missing-opportunity limits and the opportunity count for
each signal. It changes no result file, scorecard, preregistration, or regrade
assessment.

## Evidence admission threshold

Status: implemented locally and integrated locally in Localpowers SDD,
glossary, and roadmap at `1bec288`. The Satyrn Evals proposal stays open.
Delivered upstream: no.

Before a retrospective signal justifies a general lesson or a new default, use
the [evidence admission threshold](../glossary.md#evidence-admission-threshold).
Record independent affected trials by worker and condition, opportunity counts,
false positives, and missing opportunities. Do not pool hosts. Count a trial
once for incidence when a call repeats inside that trial. Require two affected
trials on different seeds or workers, or a reproducible software mechanism plus
a fresh affected trial. This threshold sets priority only. A fresh comparison
must confirm a proposed default. If the control never shows the behavior,
report insufficient evidence. Keep original validity labels and denominators.

## Configuration in Easy

Status: Localpowers planning and glossary rule implemented locally and
integrated locally at `1bec288`. The Satyrn Evals proposal stays open. No Easy
trial or paid operation is authorized.

Easy includes a static selection of existing model, Pax, Agent, project, and
tool settings. A switch that starts a controller after a model action changes
the workflow. Keep that switch in Medium under the
difficulty rules in `ROADMAP.md`. A broken
environment or a misleading measurement belongs to the infrastructure owner.
One observed problem can lead to work in more than one category.

Use these candidate decisions:

| Candidate | Evidence | Smallest useful change | Decision |
| --- | --- | --- | --- |
| Tool discovery | E-04 stock requested an unavailable directory tool in 14 of 16 trials. E-04 Pax plain requested unavailable directory or search tools in 4 of 8 trials. | Add `list_files` and `grep` to the four allowed Pax tools. Keep instructions fixed. | New Easy configuration comparison. Extend LPE6. |
| Sampling | In E-05 LPE11, greedy had 3/8 passes against 0/8 for model-card control. Both arms had 2 invalid trials. Total tokens fell from 375,688 to 180,505. | Compare the two applied profiles on Pax with the same allowed tools. | High-priority Easy transfer. No Pax result yet. Use the planned E-06 comparison. |
| Process metadata | Three of eight E-04 Pax collection trials targeted process IDs from commands that completed with exit code 0. | Add one static explanation of shell results. Examine the separate Harness result presentation in Study B. | Easy instruction plus upstream investigation. |
| Repetition and identical writes | The E-04 examples include passing and failing trials. E-05 repeated writes appear in 61 valid and 17 invalid trials. | Give one rule for when to repeat an action. | One Easy lesson for commands and writes. |
| Requirements language | The provisional Python annotation appears in 16 E-05 trials, 9 E-04 trials, and 0 Mac n=8 trials. | Separate the type from its behavioral requirements after contract review. | Easy specification wording experiment after contract review. |
| Python environment | Bare inline Python is common on both hosts. The E-04 Pax plain trial at position 29 has the severe import loop. | Prove environment availability first. Examine one command convention separately. | CUDA readiness check plus conditional Easy experiment. |
| Verification fidelity | In E-04 Pax collection trial 22, positional construction failed three times. Keyword calls succeeded. The final answer claimed completion. | Require the original interface in the final check. | One incident. Extend LPE4 if it recurs. |
| Workspace paths | Two E-04 Pax plain trials produced seven file errors outside the project root. Six came from one trial. | Examine a relative-path example after examining file tool descriptions. | Low priority. Keep the project boundary. |
| Context retention | In E-05 LPE10, only 3 treatment and 3 control trials compacted. | Keep default compaction. Compare the recent-token setting under measured pressure. | Defer to Easy-All. |

Static Pax preferences use `CoderSettings.instructions`. The Evals command
builder has no general option for that preference. The reviewed ds4-py launcher
writes isolated Coder settings. Do not rely on a user's saved Pax preferences.
Use a versioned case instruction for the first comparison. A later Pax setting
needs an explicit configuration path, a hash, and proof of delivery. Do not
supply the same text twice.

## Shell presentation and command outcomes

Status: proposed for Pydantic AI Harness, Pax, Satyrn Agent, Satyrn Evals, and
Localpowers. The local probes give mechanism evidence only. No production
change exists. Local integration: none. Delivered upstream: no.

### Study A. Existing Easy instruction

Use the same one-feature Remedy case on Pax with and without this instruction
addition. Keep the tool policy and result format fixed.

> A foreground command with a final exit code has finished. Read the output and
> the exit code. Do not stop a completed process. A process ID alone does not
> mean that the command is still running.

Count trials that target a completed process, attempts to call an unavailable
tool, and broad cleanup attempts. Match each target to its preceding command
and final status. Separate genuine background work. Require correct handling of
failures and unchanged sandbox restrictions. Record when the control shows no
relevant behavior. The instruction is an experiment, not a permanent
workaround.

### Study B. Harness and Pax result presentation

Propose an opt-in compact result for completed foreground commands in Pydantic
AI Harness. Keep output, the authoritative exit status, and truncation notices.
Preserve full job metadata in the event record. Keep retrieval details when
output is incomplete. Preserve the existing handles and stop guidance for
running, detached, or unresolved jobs. If a command times out, determine
whether it still operates before the compact format applies.

Use model-free tests for success, nonzero exit, empty output, truncation,
background work, timeout, cancellation, and resumption. Make sure that event
data and display data agree. Measure characters and model-visible tokens. Pax
owns the preference if it exposes one. Satyrn Agent and ds4-py must select and
record it. Satyrn Evals must capture it. If the software change qualifies, compare
it with the unchanged output using identical instructions. Do not combine it
with Study A in the first comparison.

### Observed shell facts and command outcomes

All 551 Pax shell results in E-04 include supervisor details, output and status
paths, and an exit code. The suffix occupied about 220,000 of 670,000 characters
of shell results. This is a character count. Measure serialized model input
before estimating token savings.

| Pax condition | Shell calls | Nonzero command exits | Shell calls marked as tool errors |
| --- | ---: | ---: | ---: |
| Plain | 427 | 156 | 0 |
| Remedy | 124 | 40 | 0 |

A shell can return successfully after a program fails. A failing test can give
useful feedback. Count command exit codes and tool errors separately. Never
classify every nonzero exit as a pathology.

Keep the tool result status, program exit code, process state, and final model
response as separate observations. The ordinary public record cannot
reconstruct all of them. Add event-derived measures to the
[reporting CLI](../reporting-cli.md) only after an evidence contract exists. Save
identifiers and counts in the report. Keep prompts, command contents, process
IDs, and raw logs outside Git.

## Final-request and wrap-up investigation

Status: proposed for Satyrn Agent, ds4-py, and Satyrn Evals. Local trace and
probe evidence only. No production change exists. Local integration: none.
Delivered upstream: no.

Pax has a built-in `detect_loops` plugin. The ds4-py launch uses
`--minimal -x ds4`. The minimal set contains Coder, Ask User, and persistence.
Pax also constructs Coder with `detect_loops=False`. The reviewed launch does
not automatically enable that plugin. Test the existing nudge mechanism before
building a new controller. Under current rules a reactive nudge belongs in
M-04, even if a configuration switch enables it.

Coder separately enables `WrapUpAtLimits` by default. In a two-request scripted
probe, the last request received an additional instruction and
`tool_choice=none`. E-04 Pax trials 16 and 29 ended with 200 turns and 199 tool
calls. Both are valid failures. Stock trials 11 and 15 reached 200 turns and 200
calls and are invalid. E-05 has 28 request-limit invalid trials with 200 turns.
Twenty-seven have 200 tool calls and one has 203. The probe offers a possible
explanation. It does not prove the historical cause or show that ds4 honored
the setting.

Capture the last request, wrap-up event, completion reason, and actual tool
availability on both frontends. Keep the original validity labels. Do not infer
a wrap-up event from a turn count alone.

## Minimal-launch loop detector and tool availability

Status: proposed for Pax, Satyrn Agent, ds4-py, and Satyrn Evals. Local probe
and trace evidence only. No production change exists. Local integration: none.
Delivered upstream: no.

### Loop detector

Use the existing Pax `detect_loops` nudge and `WrapUpAtLimits` before a new
controller. The reviewed minimal launch does not enable `detect_loops`. Record
intervention count, later progress, and false interruptions. A reactive nudge
stays in M-04 even when a configuration switch enables it. The retrospective
search found 25 of 28 E-05 request-limit trials have a run of at least five
identical calls. Three have alternating calls. Do not classify every repeat as
wasteful.

### Tool availability

Compare the actual tool schemas and names on stock and Pax. The E-04 search
found 20 of 32 trials with an unavailable tool call: stock 14 of 16 requested a
directory tool, Pax plain 4 of 8 requested a directory or search tool, and Pax
collection 2 of 8 requested a termination tool. E-05 found 37 of 192 trials
with one unavailable call each: 26 `list_directory`, 6 `list_files`, 3
`create_file`, 1 `ls`, and 1 malformed tool name. Mac n=8 found 3 of 16 trials
with an unavailable `list_files` call.

A model-free probe used Harness Coder and the Satyrn Agent ToolAllowlist. It
exposed the four names `read_file`, `write_file`, `edit_file`, and `shell`,
then the same four plus `list_files` and `grep` when requested. Evals accepts a
comma-separated `--tool-allowlist`. Make sure that the model-visible names on
the installed Pax path match before a counted trial. An allowlist cannot create
aliases for `list_directory` or `search_files`.

For the new Easy tool-discovery comparison, add `list_files` and `grep` to the
four allowed Pax tools. Keep all instructions fixed. Measure unavailable calls
per trial, successful discovery, time and turns to the first useful edit, file
reads, shell discovery commands, and checks. Extra tools can increase prompt
cost. If discovery still fails, examine a short static tool guide in a separate
comparison with the same tool set.

## Easy follow-up studies and LPE3 efficiency study

Status: proposed. No new trial is authorized. No easy winner automatically
enters M-02. Leave LPE13 to LPE20 unassigned. Do not repeat all 12 lessons. Do
not add a Remedy to plain Easy. Preserve the original Easy results, case IDs,
validity labels, and denominators.

After the corrections and paired regrades, complete the CUDA pre-baseline
qualification order below. Then obtain separate cost approval for the fresh
no-help baseline on the qualified Pax stack. Use that measurement as Plain in
the planned single-feature confirmation. Do not buy a separate duplicate
baseline.

Schedule separate comparisons for these questions:

1. Repetition instruction. Compare this addition against the same project and
   prompt without it:

   > Before repeating a failed command, identify what changed. If nothing
   > changed, inspect the error and try a different approach. Do not write the
   > same file contents again. Repeat a check after a relevant edit.

   Record repeated tool arguments, identical file hashes, output changes, first
   useful recovery, resources after the last productive change, harmful early
   stops, and abandoned tests. A reduction in turns with less completed work
   fails the objective.

2. Requirements language and implementation syntax. First examine the product
   contract. If the requirement specifies a Python datetime value, examine this
   wording:

   > The timestamp is a Python `datetime` value. It must include time zone
   > information. Each new complaint gets its own timestamp by default.

   Keep the original freshness, timezone, and constructor requirements. Do not
   add a UTC constraint, a code solution, or a hidden grader hint. If the
   contract permits other representations, keep that flexibility. Repair real
   ambiguity for all conditions before the baseline. Otherwise treat clearer
   prose as a remedy with a new case identity. Compare the first attempted
   implementation, syntax errors, repair turns, final checks, and cost. Count
   recovered errors even in passing trials.

3. Verification fidelity. Retain the E-04 Pax collection trial 22 trace as a
   diagnostic example. Examine whether the tested interface changed after the
   failed call. A working keyword call cannot show that positional construction
   works. If the problem recurs, add this instruction to a matched LPE4
   comparison:

   > Verify the interface in the specification. If that call fails, correct
   > the implementation and run the same check again.

4. Tool discovery and conditional environment instruction. Use the rules in
   the configuration and tool-availability sections. Add the environment
   instruction only if the documented command works and the model still
   switches interpreters.

Preserve the LPE3 efficiency study. LPE3 treatment had more valid checks and
lower tokens and wall time with equal fixed passes. Keep this as a separate
efficiency question. Do not merge it with the repetition or specification
studies.

Preserve E-06 and E-07. E-06 uses the existing Plain and Remedy by sampling
comparison, targeted removals, and a fresh confirmation. E-07 carries the
selected recipe to Easy-All with one new three-prompt case. Keep M-01 and M-02
separate. No Easy result automatically enters M-02. Keep H-01 in the roadmap.

## CUDA pre-baseline qualification order

Status: proposed procedure. No qualification run or paid trial is authorized.
Use this order before a new Easy baseline.

1. Finish the existing evidence work. Review the integrated grader changes.
   Regrade the retained workspaces with the corrected contract. Preserve the
   original public record, validity, and costs. Do not count a regrade as a
   fresh trial.
2. Examine a clean CUDA sandbox on each worker. In the actual agent workspace,
   record the interpreter and package origins for the documented command, bare
   Python, and Python 3 when present. Make sure that the expected imports, the
   original home tests, and an in-process request work. Examine the working
   directory, offline cache, lockfile stability, generated files, cleanup, and
   verifier transfer. Keep raw paths private.
3. Decide what to repair. If the documented command fails on a pristine
   project, repair the environment before inference. If the project promises
   bare Python, satisfy that promise too. If bare Python is outside the
   contract, document the difference. Do not silently add aliases, change
   `PATH`, or give only one condition a prepared environment.
4. Record and examine the actual runtime. Record model and native digests, GPU architecture,
   driver, worker, effective tool schemas, shell behavior, sampling, seed, and
   request limits. Make sure that installed ds4-py source matches after
   dependency synchronization. Do an operation on one clean launch and one
   clean next trial per frontend. Keep smoke trials outside the counted sample.
5. Measure Plain again after approval. Use eight fresh Pax Plain and eight Pax
   Remedy trials as a descriptive confirmation. Balance order and paired seeds
   across workers. If the planned stock comparison still answers a specific
   question, include its two groups in the same design for 32 total trials. Do
   not count the same trials twice. Use fresh concurrent controls for later
   comparisons.
6. Examine an environment instruction only if needed. If the authorized command
   works and the model still switches interpreters, examine one explicit example
   for imports, tests, and application probes. Keep the underlying environment
   identical. Compare selection errors, package installation attempts,
   recovery, quality, and resource cost.

Suggested instruction for step 6:

> Run project Python commands with `uv run --frozen python`. Use the same
> command for inline checks and tests. If an import fails, check the interpreter
> before changing dependencies.

This is a new CUDA measurement on a changed stack. Preserve the old Mac and
CUDA baselines. A grader-only correction can use a paired regrade. A change to
the environment, task instructions, model-visible output, or sampling requires
new inference for claims about that change.

## Medium sequence state

M-01 preparation is in
[M-01 Medium qualification preparation](2026-12-29-m01-medium-qualification-prep.md).
The original four prompts start with Home. Hold the `agentclinic-medium-r2`
case at `a515d85` after the isolation and contract checks passed. M-01 proves the
live path on both frontends. The proposed two-worker $6 smoke still needs
spending approval. M-02 starts fresh with eight plain trials per frontend, 16
total, subject to separate approval. Keep smoke trials outside the sample. No
Easy result automatically enters M-02.

Preserve M-03 through M-06 and H-01 in `ROADMAP.md`. M-03
gives the Feature wording a new identity and a fresh plain Pax measurement.
M-03a operates actual pinned Superpowers skills. M-04 targets one recurring
failure. M-05 moves one workflow decision into the Pax plugin with independent
Harness tests and a two-way artifact handoff. M-06 compares the plugin and
Superpowers under the same Pax conditions.

## Current verification facts and open checks

Localpowers:

- `9b44a35` records the post-E-05 roadmap, glossary, evidence rules, dated
  corrections, and this continuation.
- `73659f8` adds the summary-based schedule audit and reporting CLI.
- `010ee59` adds public-record reconciliation, runner identity checks, design
  freeze checks, JSON schema version 2, and 12 automated acceptance checks.
  Merge `b59eee8` integrates it into `main`.
- `0a3520b` and `a29582c` record Goal, public-record reporting, grader
  isolation, and Medium contract integration.
- `f855434` records the regrade review, corrected E-04/E-05 measures, and 224
  sanitized scorecard entries.
- Merge `1bec288` integrates the retrospective event-search record, evidence
  admission threshold, configuration-in-Easy rule, and CUDA pre-baseline
  qualification order.
- Branch `feat/model-free-runtime-checks` at `782b8ab` prepares the model-free
  runtime checks. It is not integrated or run on CUDA.
- Current `main` is `1bec288` plus this documentation update.
- The merged CLI passed 71 tests, static checks, and the strict site build.
- Independent checks on the 224 E-04 and E-05 summaries matched all 28 groups
  and 12 budget indices.
- Kimi K3.1 confirmed that the launcher change keeps the sequence parent alive.
- The full CLI review did not return a usable verdict within provider limits.
  Keep the formal review open.
- No paid inference trial or regrade completed in this delivery.

Satyrn Evals:

- Integration is at `7e90951`.
- `06f38fd` adds Goal exhaustion public-record tests. It changes no production
  source.
- `ba7e284` and merge `a2bb345` add grader isolation and the corrected Medium
  r2 contract; `168c304` and `7e90951` repair the Easy static contract checks.
- The full suite passed 865 tests, 22 skipped, and 34 subtests. Static gate and
  strict site build passed.
- `satyrn-evals qualify` passed for all 14 affected complaints-board cases and
  the Medium r2 case before the contract repair. The 14 complaints-board cases
  passed qualification after the repair.
- The paired offline regrade completed at `7e90951`: 271 of 272 retained
  submissions and 223 of 224 counted E-04/E-05 submissions.
- The historical Medium branch `0edb9f0` is superseded by the integrated
  corrected r2 case. Paid Medium grading still needs approval.
- The review reconciled the outcomes, validity, check counts, and selected
  measurements in 224 archived public records with the worker summaries. The
  assigned order matched both designs. The listed files matched the three
  evidence manifests.
- The first regrade stopped before execution. The review found four isolated
  false negatives in the Easy static contract checks and flagged 29 retained
  submissions, including 22 counted E-04/E-05 submissions. The repairs at
  `168c304` and `7e90951` resolve 25 flags. Four flags stay genuine failures:
  `9842f0`, `f7b04c`, `b9efec`, and `f03679`.
- The review did not repeat inference, prove the final bills, or independently
  establish pod termination. The reported GPU costs of about $3.80 and $12 are
  estimates.

Satyrn Agent and ds4-py:

- Satyrn Agent integration is at `be15c7b`.
- `be15c7b` fixes Goal exhaustion attribution. `cf16f29` fixes the Pax sequence
  launcher.
- ds4-py integration is at `caa0efa`.
- The Satyrn Agent lock still names ds4-py `fb813a8`.
- The Agent Goal tests passed: 27 focused acceptance tests, 779 model-free
  tests, 53 portable shell tests, 33 abnormal tests, and the static gate.
- The full Agent coverage gate is at 97.86%. It does not meet the required
  100%. Gaps include code outside `pax_launcher` and the Goal change. Do not
  lower the threshold.
- Earlier parent runs timed out in the portable shell suite at
  `test_export_ref_update_interruption_rolls_back_ref_and_directory` after 34
  passes. The Goal repair thread ran all 53 portable shell tests with no
  timeout. Record both observations.

Evidence and regrade checks:

- E-04 has 32 public records and 32 verifier workspaces. All four worker
  archives hold workspaces for their 8 runs. E-04 has no launch or final digest
  files. Workspace identity relies on the archived run path and the public
  record link in the worker summary.
- E-05 has 192 public records and 192 verifier workspaces. 191 final workspace
  digests match. Slot 111 has a partial verifier workspace, a digest mismatch,
  and no check observations.
- The review extracted and hashed 272 retained submissions. E-04, Mac n=4, Mac
  n=8, and LP.5c have no launch or final digest files.
- Regrade completed for 223 of 224 counted E-04/E-05 submissions. E-05 slot
  111 is missing. One valid original pass changes to failed: `f03679`. Original
  validity, costs, and denominators stay unchanged. The paired assessment is
  [E-04 and E-05 paired regrade assessment](2026-12-29-e04-e05-regrade-assessment.md).
  Evidence manifest SHA-256 is `80ce265e...`, 15,053 files.

## What is still missing from this report

- Dated approval and frozen plan evidence for E-04 before slot 1. The tracked
  record has the timing gap between `3b8e15c` and `6eec360`. The worker archives
  hold `plan.json` per worker. The record does not prove the approval time.
- Actual sampling values and seed evidence in the E-04 public records. The model
  profile was not applied.
- Launch and final workspace digest files for E-04, Mac n=4, Mac n=8, and
  LP.5c.
- A separate disposition for four exploratory roots without a top-level
  `result.json` and for `satyrn-agent-workshop-n6-2026-12-27`.
- Full completion, retry, resource, and cost measures for E-04 and E-05. E-04
  has no follow-up measure in its summaries. E-05 slot 111 has no check
  observations.
- Keep the static contract limits visible: a runtime import error can pass a
  static check, and check-level regrades do not replace original validity.
- Integrate branch `feat/model-free-runtime-checks` at `782b8ab` and run its
  environment and runtime checks in a clean CUDA sandbox after spend approval.
- Satyrn Evals `compare` and `audit` commands and the shared validity and
  arithmetic contract. The Localpowers public-record CLI and its 12 acceptance
  checks are implemented locally and integrated locally.
- The extended Satyrn Evals `preflight-identity` evidence fields, public record
  observed fields, and design-freeze contract required by the Localpowers CLI.
- The case composition decision and command.
- The CUDA worker crossover, first-divergence analysis, and seed controls.
- Live proof of Pax sequence history retention, sandbox compatibility, request
  limit scope, timeout scope, and stock/Pax shell contract parity. The probes
  used the real launcher with child creation replaced.
- Final billing proof and independent pod termination proof. The GPU costs stay
  estimates.
- Formal PR review for the reporting CLI and the local integration changes.
  No pull request exists.
- Resolution of the Agent coverage gap at 97.86%. The portable shell suite
  passed in the Goal repair thread after earlier parent runs timed out.
- Live M-01 runtime and sequence continuity evidence, and spending approval
  for the Medium smoke and M-02.
- Retrospective event-search limits: no PID metadata for stock or Mac, three
  alternating E-05 request-limit loops missed by the five-call threshold, two
  annotation writes without an observed parse error, and no interpreter or
  package-origin measurement for bare Python.
- Study A and Study B shell work, command-outcome evidence contract, last-request
  and wrap-up capture, existing loop-detector and tool-availability
  qualification, Easy follow-up studies, LPE3 efficiency study, and CUDA
  pre-baseline qualification. No paid trial is authorized.

## Dated integration sync and fork cleanup (2026-12-29)

The fork sync and cleanup completed after the E-04 n=16 repeat. Local
integration worktrees were merged with upstream `origin/main`; the local main
checkouts were fast-forwarded; merged worktrees and branches were removed.

- Satyrn Evals: merged `origin/main` `d41d763` (PRs #66, #67, #68, #79, #80,
  #81, #83, #85, #89, #90, #91, #92, #93, #94, #95, #106, #108) at `411220b`,
  then recorded the sync at `1d495ad`. Adopted the Nono macOS supervisor and
  `nono-py==0.16.0+satyrn.1`, while keeping local Easy/Medium contracts,
  workshop/local cases, evidence-index/Pi-session commands, and the Linux
  `/proc`/launcher exec-in-place fix through the upstream worker/supervisor
  path. Full suite: 887 passed, 28 skipped, 95 subtests; `prek` and strict
  site build passed.
- Satyrn Agent: merged `origin/main` `526070f` at `040b65a`; #112 now routes
  stock prompt sequences through `ds4py.agent_cli`, and local Pax sequence
  support is kept in `pax_launcher.py`. Upstream patch `0075` superseded local
  duplicate `0122`, removed at `1972abc`. Model-free and abnormal suites: 813
  passed; `prek` passed. Agent lock pins public `8b382dc`; local overlay is
  `03849bb`.
- ds4-py: merged `origin/main` `8b382dc` at `05137c3`; local reconciliation
  keeps Pax prompt sequence support and reuses upstream sequence validation at
  `fda1c82` and `03849bb`. Full non-live suite: 3,353 passed, 4 skipped, 19
  deselected with a temporary HOME; `prek` passed.
- Worktree cleanup: removed merged and stale project worktrees; `satyrn-evals`
  main is `d41d763`, `satyrn-agent` main is `526070f`, and `ds4-py` main is
  `8b382dc`; `localpowers` keeps the helper directory
  `satyrn-evals/.worktrees/agentclinic-satyrn-agent-aux`. Local historical
  branches without merged ancestry remain as branch refs without worktrees.
- Remaining upstream item: `satyrn-agent#111` merged at `4986c2a` (superseded
  open status corrected here); local behavior is carried. Evals issue #33 stays open for its narrowed test-only row.
  No push or merge to a remote was performed.


Related records: [Satyrn local integration fixes](2026-12-26-satyrn-local-integration-fixes.md),
[Easy pathology retrospective event search](2026-12-29-easy-pathology-event-search.md),
[E-04 and E-05 paired regrade assessment](2026-12-29-e04-e05-regrade-assessment.md),
[E-03 LP5c corrections](2026-12-29-e03-lp5c-corrections.md),
[E-04 CUDA controls results](2026-12-29-e04-cuda-controls-results.md),
[E-05 Easy lesson repeats results](2026-12-29-e05-easy-lesson-repeats-results.md),
[reporting CLI](../reporting-cli.md), [glossary](../glossary.md),
[SDD](../sdd.md), and `PATHS.md`.

## Upstream delivery update (2026-12-30 to 2026-12-31)

The `satyrn-evals` `origin/main` tip moved from `4ce4474` to
`d9c95ea`. Two upstream pull requests by `rochecompaan` merged:

- `satyrn-evals#109` (`docs(adr): allow frontier-model consultation`) merged on
  2026-12-30 at 14:45:55Z as `4dacfd0`. It adds ADR 0009 on upstream `main` and
  updates upstream ADR 0001, `AGENTS.md`, and `CONTRIBUTING.md`. This is a model
  policy change on upstream `main`. Localpowers keeps its own open-weight model
  policy record and model rules until Localpowers decides on a separate change.
- `satyrn-evals#115` (`feat(vast-ai): automate eval VM lifecycle`) merged on
  2026-12-30 at 20:26:12Z as `d9c95ea`. It adds automated Vast.ai VM lifecycle
  support in `src/satyrn_evals/vast_ai.py`. Local integration has not merged it
  into the `integration/agentclinic-bonsai9b` branch in this record.

Other upstream `origin/main` tips at this update: `satyrn-agent` `300f782` and
`ds4-py` `e5fa3f2`. `satyrn-evals` has zero open pull requests at this check.
Local `integration/agentclinic-bonsai9b` branches do not contain upstream
`#109` or `#115` yet. For older status bullets above that conflict with this
table, this dated section and the 2026-12-31 integration snapshot below govern.

## Overnight findings and open blockers (2026-12-31)

Sources: [overnight work results](2026-12-31-overnight-results.md),
[screen 4 results](2026-12-31-mr2-loop-detector-screen4-results.md), and
[screen 5 preregistration](2026-12-31-mr2-loop-detector-screen5-preregistration.md).
The window ran from about 02:00 UTC to about 07:15 UTC on 2026-12-31 under the
owner's 8-hour GPU pre-authorization and `$20` cap. Paid blocks stopped at about
07:15 UTC after recurring compaction binder faults. Block estimates sum to
about `$7.25`. The RunPod daily snapshot at about 07:12 UTC reported `$7.38`
for the day, below the `$20` cap. All temporary and counted pods were deleted
at stop time. Later `mr2` work landed repairs through commit `0f00b11` and
froze screen 5 without starting a paid screen 5 slot at freeze time. The
`Localpowers` owner thread then started an active binder investigation and
repair turn at 11:03 UTC (`Let's address the binder bug`).

### Integration snapshot for overnight and screen 5 work

These branch tips were current when this section was added. Later commits in
the owner's binder repair turn supersede them.

| Repository | `integration/agentclinic-bonsai9b` tip | Upstream `origin/main` base |
| --- | --- | --- |
| Satyrn Evals | `5cf99aeb19e938dbe3a269eb721a5301bf0b988b` (forwards `DS4_PAX_DETECT_LOOPS`) | `d9c95ea` |
| Satyrn Agent | `25b9154e95848fe92e1d0ccf4d61aa044e0dddeb` | `300f782` |
| ds4-py | `4fd49a89be19d8dd542c1aad28655624ad5dbbbd` | `e5fa3f2` |

### Block results in the overnight report

| Block | Valid / slots | Fixed passes | All checks | Est. cost | Outcome summary |
| --- | ---: | ---: | ---: | ---: | --- |
| M-04 rerun (ds4-py `bae2371`) | 1/2 | 0/2 | 6/36 | `$0.73` | C1 valid failed with false completion; G1 invalid retry-feedback binder fault |
| M-04 fixed screen (ds4-py `c22e0a4`) | 1/2 | 0/2 | 4/36 | `$0.73` | G1 valid failed with one rejection; C1 invalid `ClearToolResults` note-count fault |
| M-04 cleared-note aborted block | 0 started | 0 | 0 | about `$0.05` | Stopped at worker preflight; host lacked cgroup v2 |
| M-04 cleared-note screen 2 | 0/2 | 0/2 | 1/36 | `$0.85` | C1 invalid bound merged-request fault; G1 invalid project-Python and retry-budget faults |
| M-04 cleared-note screen 3 | 2/2 | 0/2 | 1/36 | `$0.69` | Both valid failed; G1 ran a real acceptance check and rejected it |
| M-04 larger-n confirmation | 6/8 | 0/8 | 33/144 | `$3.10` | Control 3/4 valid (23/72 checks, 2 false completions); gate 3/4 valid (10/72 checks, 0 false completions, 13 public acceptance checks and 5 rejections); C2 timeout and G3 verifier symlink fault invalid |
| MR-2 loop screen 3 | 1/2 | 0/2 | 4/36 | `$0.55` | T1 valid `parser_error` (2/18); C1 invalid compaction binder fault; no nudge observed |
| MR-2 loop screen 4 | 0/2 | 0/2 | 4/36 | `$0.60` | Both slots invalid compaction binder faults at 52 and 71 turns |

The larger-n confirmation remains the primary larger-n result for its block.
Its invalid slots (C2 timeout and G3 verifier symlink) stay in the eight-slot
denominator. It makes no winner claim.

### Local-only repairs landed during the overnight and MR-2 window

None of these commits are on upstream `origin/main` yet. Every local repair
lists its branch commit so ticket review can tell fixed-local faults from open
faults.

- ds4-py `c22e0a4`: ignore transient Pydantic `_FrameworkAdded` framing notes in
  compaction projection.
- ds4-py `a3bc941`: normalize cleared-tool-results note counts during unkeyed
  recovery.
- ds4-py `1d17b2b`: rejoin separate canonical requests to a bound merged
  request and keep cleared-note keys during normal request keying.
- ds4-py `f1e3bc9`: recover a stale-key opening request during bound-merge
  recovery.
- ds4-py `e895aa9` and `2fcaff0`: enable built-in `detect_loops` nudge in minimal
  Pax by default and add `DS4_PAX_DETECT_LOOPS` control toggle.
- ds4-py `4fd49a8`: project instruction capability nudges as system prompts
  (fixes `detect_loops` nudge projected as a capability instruction instead of
  the prepared system prompt).
- Satyrn Agent `25b9154`: run acceptance checks with the seeded project
  interpreter from `UV_PROJECT_ENVIRONMENT` and match Goal exhaustion to the
  host output retry budget. Screen 3 confirmed a valid G1 run that executed a
  real acceptance check and rejected it.
- Satyrn Evals `ed16726`: omit workspace symlinks from verifier snapshots
  without following them.
- Satyrn Evals `5cf99ae`: forward `DS4_PAX_DETECT_LOOPS` into the agent sandbox
  so the control toggle reaches the agent.
- Localpowers `1d43b92` (and per-slot timeout work in `worker-batch.py`):
  per-slot counted timeout and per-slot environment variables in
  `worker-batch.py`.

Final local test state recorded in the overnight report: ds4-py 3,367 passed
and 23 skipped; Satyrn Agent 915 passed and 35 skipped; Satyrn Evals 942 passed,
28 skipped, and 98 subtests; Localpowers 73 passed. `prek` passed on each changed
repository.

### Open defect findings and ticket candidates from the official log

Each item below records where it was observed. Per Paul decision on
2026-12-31, a ticket for a crash or binder fault can state that isolated
reproduction on clean upstream `main` is still needed. Ticket text must not
claim verified reproduction on clean `origin/main` unless a subthread proves
it. Every ticket draft must also list the local overlay commit range and any
local-only repair already applied, so reviewers can tell local integration
deltas from upstream code.

#### OF-1: Compaction binder coverage and bound-request faults in long runs (OPEN)

- Error string A (still open after all local repairs below):
  `compaction history does not cover the bound transcript`. Occurs after ds4
  compaction at a missing bound key, recorded at `before_compact reason
  tool_result` after earlier compactions. In MR-2 screen 4 after ds4-py
  `f1e3bc9`, C1 (`agent_failed`, invalid, exit 1, 52 turns, 1 compaction, 1/18
  checks) and T1 (`agent_failed`, invalid, exit 1, 71 turns, 2 compactions,
  3/18 checks) both hit this error with no trace nudge event before the fault
  (raw evidence `mr2-loop-detector-screen4-2026-12-31`, manifest SHA-256
  `9dc12dc36dbac769f5b4df0467401c37899a66661cda32865b476f833e0a171a`).
- Error string B (observed before later local repairs, not reproduced in
  screen 3): retry-feedback binder fault (M-04 rerun G1 on ds4-py `bae2371`),
  `ClearToolResults` note-count fault (M-04 fixed screen C1 on ds4-py
  `c22e0a4`), and bound merged-request fault (M-04 cleared-note screen 2 C1).
  Local repairs `c22e0a4`, `a3bc941`, `1d17b2b`, and `f1e3bc9` targeted these
  variants. Screen 3 passed 2/2 valid slots with 0 binder faults after those
  repairs, but screen 4 showed error string A still fails at longer turns.
- Provenance: observed on local ds4-py integration overlay (series through
  `f1e3bc9`, base upstream `origin/main` `e5fa3f2`). Many local binder edits sit
  on top of `origin/main`. Ticket must state `needs isolated reproduction on
  clean upstream origin/main` and give the local commits and minimal history
  conditions (Pydantic compaction with `ClearToolResults` or summarizing
  compaction, multiple compactions, bound-merge with cleared notes, Pax
  minimal loop path).
- Impact: blocks paid long-run Localpowers blocks and MR-2 detector screens.
  MR-2 paid detector screens paused until this fault is reproduced locally and
  repaired. Live status at write time: `Localpowers` owner turn 306 is
  actively investigating this binder bug on local integration. Ticket review
  must check whether that turn landed a further local fix commit before
  setting ticket status or labels.

#### OF-2: Verifier snapshot fails grading on workspace symlinks (FIXED LOCALLY)

- Observed: G3 in M-04 larger-n confirmation ended `grader_failed` because an
  agent-created workspace `venv` contained a symlink. Slot stays invalid in the
  original eight-slot denominator; its four public goal accepts and two
  rejections do not count as hidden grading.
- Local fix: Satyrn Evals `ed16726` omits workspace symlinks from verifier
  snapshots without following them. Upstream `origin/main` is `d9c95ea`.
- Ticket candidate: upstream verifier snapshot symlink handling (file a
  ticket only, no PR in this pass). Ticket must link `ed16726` as an unpushed
  local reference and state exact repro (case workspace with `.venv` symlink
  or similar symlink in workspace before verifier packaging). Also record
  related non-cgroup-v2 host preflight rejections below if reviewer merges them.

#### OF-3: Acceptance-check interpreter and retry-budget faults (FIXED LOCALLY)

- Observed: M-04 cleared-note screen 2 G1 was invalid from project-Python and
  retry-budget faults before `25b9154`.
- Local fix: Agent `25b9154` uses `UV_PROJECT_ENVIRONMENT` seeded interpreter
  and host output retry budget. Later larger-n gate slot ran real public
  acceptance checks (13 checks, 5 rejections, 8 goal accepts).
- Scope check for ticket review: verify whether upstream `satyrn-agent`
  `origin/main` (`300f782`) contains the same acceptance-check runner path or
  whether this code is local-only on integration. File an upstream ticket only
  for behavior present on upstream `origin/main` (or explicitly state that
  the affected path is local integration code if Paul chooses to track
  upstream parity).

#### OF-4: Loop-detector projection and toggle-forwarding gaps (FIXED LOCALLY)

- Observed: `detect_loops` nudge capability part was projected as a capability
  instruction rather than the prepared system prompt, and Evals did not
  forward `DS4_PAX_DETECT_LOOPS` into the agent sandbox.
- Local fixes: ds4-py `4fd49a8` (nudge projection) and Evals `5cf99ae` (toggle
  forwarding). Screen 3 and screen 4 observed no trace nudge event. Model-free
  replay evidence is in
  [MR-2 replay](2026-12-31-mr2-loop-replay.md). Screen 5 is frozen at Localpowers
  commit `0f00b11` with stack Evals `5cf99ae`, Agent `25b9154`, ds4-py `4fd49a8`
  (screen 5 result not yet recorded in this log).
- Ticket review rule: these are local integration loop-detector remedies and
  config forwarding. File upstream tickets only for general upstream harness
  or capability-projection gaps on `origin/main`, and cross-link OF-1 rather
  than duplicating binder failures in detector tickets.

#### OF-5: Non-cgroup-v2 host failures consume preflight/pod setup time (OPEN)

- Observed: an M-04 cleared-note block aborted before slots started (0 started,
  about `$0.05`) when a host lacked cgroup v2. A separate pod was rejected
  before upload for non-cgroup-v2. Linux container host requirements are
  already documented on upstream `main` (`docs/run-evals.md`, PR #82).
- Ticket candidate (enhancement, `runpod`): fail faster or preflight-check
  cgroup v2 and worker prerequisites before full environment install on
  RunPod hosts, or surface unsupported host rejection cleanly in worker setup
  logs. Check existing issues before filing (no open duplicate known in this
  record).

### Items reviewed and excluded from upstream defect tickets in this pass

These items come from the overnight report and `What is still missing from
this report` above. They are study inputs, Localpowers-local planning work,
or evidence provenance gaps rather than verified upstream code defects.
Ticket triage must not file them as upstream bug tickets without Paul
approval. Cross-reference existing upstream issues where they overlap.

- Study and planning items with no upstream code defect: M-03a Superpowers
  reference preregistered trial missing (M-06 depends on it); M-05 Add
  Complaint fixture, `localpowers-pax` package scaffold, and local scripted
  proof before paid M-05; MR-2 detector-effect evidence until a valid screen
  observes nudges; Study A / Study B shell work, LPE3 efficiency study, and
  Easy follow-up studies listed above.
- Model behavior or outcome observations from a single exploratory block:
  gate vs control acceptance-check counts and false completions in the
  M-04 larger-n confirmation; F1/F2 pass/false-completion rates in earlier
  M-03 blocks. Keep in study records, not upstream bug tickets.
- Items that overlap existing open upstream `localpowers` issues and must map
  to existing issues rather than new duplicate tickets during triage:
  - Tracked resumable batch runner and runner identity/CLI fields: overlaps
    `satyrn-evals#99` and `#102` (and `#59` / `#74` where linked). Runner
    features such as per-slot timeout and per-slot env vars live in local
    Localpowers `worker-batch.py` today; decide under `#99` or a new issue
    after reading `#99` current scope.
  - Extended `preflight-identity` fields, public-record observed fields, and
    design-freeze contract: cross-check `satyrn-evals` open issues and `#59`
    before filing.
  - Static contract limits (runtime import error can pass static check) and
    Phase 2 grader contract: `satyrn-evals#100` is open and assigned to
    `rochecompaan`. Do not open a duplicate grader ticket; add evidence or
    link on `#100` only if Paul approves.
  - Same-UID `/proc` environment reads: `satyrn-evals#33` is open on purpose.
  - E-04/E-05 missing provenance artifacts (approval-time evidence, launch and
    final workspace digests, slot 111 partial workspace and missing check
    observations, four exploratory roots without top-level `result.json`,
    `satyrn-agent-workshop-n6-2026-12-27` disposition, final billing and
    independent pod-termination proof, GPU costs as estimates): historical
    Localpowers evidence-index provenance limits. List separately in ticket
    triage for Paul to decide which (if any) belong in an upstream harness
    evidence-retention issue versus a Localpowers-only provenance note.
  - Local-only Agent branch coverage gap (97.86% earlier, 97.59% at presence
    repair on local branch) and `feat/model-free-runtime-checks` branch at
    `782b8ab` not integrated: local integration hygiene items, not upstream
    tickets unless reproduced against upstream `origin/main` tests.

This section feeds the ticket triage pass for Roche. It does not itself
file issues or authorize paid runs.

## Official log update for OF-1 and OF-4 (2026-12-31)

This section supersedes the open status of error string A in `OF-1` and the
pending screen 5 status in `OF-4` above. Sources are commits `0b68ccd` and
`2719017` on Localpowers `main`, plus [screen 5 results](2026-12-31-mr2-loop-detector-screen5-results.md)
and [overnight results](2026-12-31-overnight-results.md).

### What screen 4 root-cause review found

Screen 4 had two causes, not one stale-key opening fault:

1. The Evals sandbox did not forward `DS4_PAX_DETECT_LOOPS`. Both screen 4 arms
   loaded `detect_loops`, so the control arm also emitted nudges. Evals
   `5cf99ae` forwards the variable and adds a regression test.
2. `LoopNudgePart` rendered as an instruction-voice capability part. Inline
   system prompt merging joined it to the preceding tool-return request, and
   ds4-py projected it as `capability-instruction` instead of `system-prompt`.
   The binder did not rejoin the merged and split requests and lost bound
   keys. ds4-py `4fd49a8` projects instruction-voice capability parts as
   system prompts and adds a regression test.

Local tests for those two repairs: ds4-py 3,368 passed and 23 skipped, and
Evals 942 passed and 28 skipped. Both `prek` checks passed.

### Screen 5 result (new post-compaction multi-nudge binder fault)

Screen 5 ran the matched arms on that repaired stack. Screen 5 control C1
(`DS4_PAX_DETECT_LOOPS=0`) was valid: `agent_failed` exit 1,
`outcome_reason: request_limit`, zero nudges, 370 turns, 285,208 tokens, 22
compactions, and 6/18 checks. Its event log had zero capability or nudge events
and zero binder faults. Screen 5 treatment T1 (default enabled) loaded
`detect_loops` and emitted 15 nudges: `agent_failed` invalid, exit 1, 319 turns,
164,034 tokens, 11 compactions, and 5/18 checks. Screen 5 cost about `$1.22`,
and both pods were deleted.

- Open error string (still on treatment arm after all local repairs):
  `compaction history does not cover the bound transcript`.
- Failure point: after a compaction at `11:50:35`, nine bound keys were
  missing while nine more nudges were added after that compaction.
- Contrast with control: the control ran 22 compactions with `detect_loops`
  disabled and had zero binder faults. The treatment ran 11 compactions with
  15 `LoopNudgePart` nudges and failed on keys added after a compaction.
- Evidence: raw evidence root `mr2-loop-detector-screen5-2026-12-31`, manifest
  SHA-256 `eeb2006b761508e69d587e5bb95d7519ef5704943c41f0d314b138b9720f89eb`.
- Screen 5 totals: fixed-sample passes 0/2, valid slots 1/2, both slots in the
  two-slot denominator, and no detector effect claim.
- Ticket status rule: the screen 4 `LoopNudgePart` projection and toggle
  forwarding causes are fixed locally at ds4-py `4fd49a8` and Evals `5cf99ae`.
  Only the post-compaction multi-nudge binder fault remains open. Ticket text
  must name this exact open case and must not claim clean `origin/main`
  reproduction without a test. Per Paul decision, state `needs isolated
  reproduction on clean upstream origin/main`.
- Live local work at write time: `Localpowers` owner turn 312 is
  reconstructing the screen 5 T1 sequence locally from its event log without
  GPU use. Later local repair commits supersede this status line in the dated
  log.

### Updated cost and label facts

- Updated overnight block estimate including screen 5: about `$8.47` excluding
  short preflight retries. RunPod daily snapshot at about 12:08 UTC reported
  `$8.83` for the day, below the `$20` cap. All pods from screen 5 were deleted
  (`list_pods` returned no live pods in owner record).
- GitHub label `blocker` was renamed to `evals-blocker` on `satyrn-evals`,
  `satyrn-agent`, and `ds4-py` (red `#B60205`, description `Blocks a Localpowers
  eval run or study block`). Issue `#100` now has `evals-blocker` and
  `localpowers`. Platform labels (`cuda`, `runpod`, `mac`, `devenv`) are not
  used. Ticket triage skips items specific to RunPod.
