# Easy lessons deep analysis and combined collection proposal

- Date: 2026-12-28
- Status: deep analysis and preregistration draft. No collection trial ran. No winner is declared.
- Scope: 12 Easy lessons (LPE1 to LPE12), their preregistrations and results, the scorecard, the integration stack, and the harness flaws that limit those results.
- Base case: `agentclinic-workshop-01-complaints-board`, case hash `b3d9f11260efe1b354a1a327a6a46ba4d38b3eacc02b96e77bdb93c12cd76372`.
- Related records: [Easy harvest](2026-12-27-easy-persuasion-configuration-harvest.md), [consolidated review](2026-12-27-learning-center-consolidated-review.md), [Phase 2 case review](2026-12-27-phase2-case-review.md), [effective configuration evidence](2026-12-27-effective-configuration-evidence.md), [Lessons](../lessons/README.md), and [Scorecard](../scorecard.md).

This record synthesizes all 12 Easy lesson screens on AgentClinic Phase 2. Every screen used Satyrn Agent on Ternary Bonsai 2 9B with no extension, guard, acceptance gate, or workflow hook. The screens have different sample sizes, control sources, case hashes, and harness commits. Read each lesson result on its own terms, and do not pool them into one pass-rate estimate. The last three sections propose one combined Easy collection and give its preregistration draft. The parent thread will choose an implementer and launch that run later.

## Evidence audit and workspace state

We examined the local checkouts and the raw evidence outside Git in read-only mode. We did not change lesson files, scorecard entries, case files, or raw evidence. We did not file GitHub issues. We built a candidate case tree under a temporary directory outside the repositories to compute hashes offline. The model-free `load_case` loader and `content_hash` accepted that tree. We did not run `satyrn-evals qualify` on the proposed collection case yet. That check is a pre-run gate for the implementer.

The table records the stack state at the start of this analysis.

| Repository or worktree | Branch or commit | State |
| --- | --- | --- |
| Localpowers | `main` at `772daa2bb6c111a0070ef595f41ad483110af45a` | Clean at start. |
| Satyrn Evals integration worktree (`satyrn-evals/.worktrees/integration-agentclinic` from `~/projects/satyrn`) | `integration/agentclinic-bonsai9b` at `4b8d012b61f9f7049c18204879876be83eab10b6` (`4b8d012`) | Clean. Includes `5f2b059` cleanup fix. |
| Satyrn Agent integration worktree (`satyrn-agent/.worktrees/integration-agentclinic`) | `d6a232c28d59459af926e81587d54fe96bb44e5b` (`d6a232c`) | Clean. Version string `0.1.0`. |
| ds4-py integration worktree (`ds4-py/.worktrees/integration-agentclinic`) | `45170e2523988d61b88c4677aa1aea5a7a21c702` (`45170e2`) | Worktree commit. Satyrn Agent `.venv` runs an installed ds4-py `0.1.0` without `compose_capabilities`, which matches the public pin `fb813a8` fallback path. |
| Model weights | `Ternary-Bonsai-2-9B-PQ2_0.gguf` | SHA-256 `7a89ab48f5038c704480f60781f9b8d4035351f5f6beb7d11fad80001fde23f9`. |
| Host profile and model profile | Local run inputs, not in Git | Host profile SHA-256 `656b661bdcc38ecd35f992c421f525441600128b733ea1da933ebca4bde0345a`. Model profile SHA-256 `dbd52e6e4bdad767caa4ed56f5ace629c3f12b6488c13b6ee352fc1ea93957c5`. |

We made five checks against the retained records and raw roots.

1. Completeness of scored LPE trials: a scan of all `localpowers-evidence/lpe*/runs/` trees found 62 distinct `result.json` files. All 62 run ids appear in `scorecards/entries/`. No completed LPE trial was omitted from the scorecard. The other 16 of the 78 scorecard entries are Historical A0 (6), Historical A1 (6), A0 v2 (2), and A1 v2 (2). There are no duplicate run ids across LPE roots.
2. Partial attempts: exactly three attempt directories have no `result.json`. They are the discarded attempts named in the LPE2 and LPE5 records (`20261228T081056Z-8d4aa5`, `20261228T081203Z-449ab5`, and `20261228T024746Z-4686ec`). The first two sit in directories named `lpe2-name-layout-n4-2026-12-28` and `lpe2-name-layout-n2-2026-12-28`. Neither name matches a full n=2 or n=4 sample. Those three roots have no evidence manifests.
3. Hash recipe checks: our Python calculation of `content_hash` on the base case directory gave `b3d9f112...` exactly. We rebuilt the `AgentSpec.digest` and `effective_sha256` documents and reproduced the retained LPE11 greedy `command_sha256` (`eb451445...`) and `effective_sha256` (`8d364f9b...`) exactly. We also reproduced the retained LPE12 control `effective_sha256` (`202ceb71...`) exactly with the unapplied command digest `7b61b651...`.
4. Runtime sampling check on an unapplied control: the `configuration.runtime` block of LPE12 control run `20261228T135436Z-56e952` lists `remediations`, `context_files`, `skills`, `skill_paths`, and `extension_paths`. It has no `model_profile` block. The agent command in that trial had no `--temp`, `--top-p`, `--top-k`, or `--seed` flag.
5. Raw logs in failure review: grader failures and application tracebacks were examined for the 22 fresh controls on the base case hash. Only check-level text summaries are quoted here. Raw transcripts and workspaces stay outside Git under `localpowers-evidence/`.

## Sample heterogeneity and pooled context

The 12 lessons do not form one balanced design. The table states what each sample compared and how much weight its numbers can carry.

| Lesson | Design and sample size | Control source | Satyrn Evals harness during run | Counted valid / invalid trials | Main comparability limit |
| --- | --- | --- | --- | --- | --- |
| LPE1 | n=3 per arm, ablation and replacement variants | `lpe1-control` (`4222ca34...`), with base `## Mellum` block removed | Experiment branch `90e0a35` | Control 3/0, facts 2/1 | Neither arm is the base case. Control removed facts, so control is not plain base case. Cleanup error was hidden in public record. |
| LPE2 | n=2 treatment, shared control n=2 | Reused LPE5 control (`b3d9f112`) | Treatment on `c6cd700` line, shared control earlier window | Treatment 2/0, control 2/0 | Two reused controls only, plus two discarded partial attempts before counted sample. |
| LPE3 first screen | n=2 per arm, invalid screen | Reused LPE5 control n=2 | Experiment branch `be95770` | Treatment 0/2, control 2/0 | Treatment put role in task prompt, not system prompt. Both treatments invalid. Superseded. |
| LPE3 corrected | n=2 treatment with system prefix, shared control n=2 | Same reused LPE5 control (`59b4f1a0...`) | `613c3ab` | Treatment 1/1, control 2/0 | Only one valid treatment trial. Shared control predates `613c3ab` and later commits. |
| LPE4 | n=2 treatment, shared control n=2 | Same reused LPE5 control | `613c3ab` | Treatment 2/0, control 2/0 | Two reused controls from earlier window. Treatment bundles two prompt rules. |
| LPE5 | n=2 per arm, fresh matched | Fresh base-case control | `c6cd700` | Both arms 2/0 | Two trials per arm. First n=3 attempt stopped during slot 1 and was discarded. Later reused as control for LPE2, LPE3 twice, and LPE4. |
| LPE6 | n=4 per arm, fresh matched | Fresh base-case control | `1c37de8` | Both arms 4/0 | Both arms already had `--no-context-files --no-skills`, so only allowlist changed. |
| LPE7 | n=4 per arm, fresh matched | Fresh base-case control | `613c3ab` | Control 2/2 invalid, treatment 3/1 | 0 passes in both arms. Valid-only check rate drops two control trials that failed more checks. |
| LPE8 | n=4 per arm, fresh matched | Fresh base-case control | `613c3ab` | Control 4/0, treatment 3/1 | One invalid treatment scored 11/13 before 200-turn limit. Bundles scope fence and in-process rule. |
| LPE9 | n=4 per arm, fresh matched | Fresh base-case control | `613c3ab` | Control 3/1, treatment 4/0 | Target bend behaviors occurred zero times in both arms. No headroom to measure prevention. |
| LPE10 | n=2 per arm, fresh matched | Fresh base-case control | `4a9f507` | Control 2/0, treatment 1/1 | Two trials per arm. Treatment tail window is large relative to 20,480 context. |
| LPE11 | n=2 model-card applied vs n=2 greedy applied | No unapplied plain control arm | `04f1b01` | Both arms 2/0 | Both arms applied a model profile. Model-card arm is not the plain unapplied control used elsewhere. |
| LPE12 | n=2 per arm, fresh matched | Fresh base-case control | `dd1c6a3` | Control 2/0, follow-ups 1/1 | Follow-up rule fired zero times. One treatment trial passed 13/13 checks but is invalid from cleanup race. |

One shared baseline recurs across the screens. The two LPE5 control trials (`7db85d` and `668080`, effective config `59b4f1a0...`) served as the comparison control for LPE2, LPE4, both LPE3 screens, and LPE5 itself. They have 0 passes and 18/26 checks, and one of them created the only two out-of-layout files in that shared pair. Counting five separate comparisons against those same two trials as five independent replications overstates the evidence.

For descriptive context only, the 22 fresh control trials on base case `b3d9f112...` from LPE5, LPE6, LPE7, LPE8, LPE9, LPE10, and LPE12 have these combined values. They span five Satyrn Evals harness commits and different time windows, so this pool is background context and not a preregistered baseline.

- Fixed-sample valid passes: 2 of 22 (9.1%). Valid-only passes: 2 of 19 (10.5%). The two passes are in LPE6 control and LPE8 control.
- Mechanically invalid trials: 3 of 22 (13.6%). All three ended as `agent_failed` at the 200-request limit.
- Checks on valid trials: 173 of 247 (70.0%). Checks across all 22 trials: 189 of 286 (66.1%).
- For an independent per-trial invalid probability of 3/22, the binomial chance of at least one invalid slot in four slots is 44.4% per arm and 69.0% across eight slots. With n=4 per arm, invalid slots are likely enough to change a comparison by one or two trials. Valid-only rates will then use unequal and small denominators.

Across those same 22 fresh controls, the two card checks failed most often (17 of 22 each). Next came the timezone-aware timestamp check (12) and the exact scope-creep seed check (12). The module-level list check failed 11 times and the positional constructor check failed 9 times. Grader output shows one concrete recurring cause behind the list-check failures: 8 of the 22 controls failed with `models.complaints must be a module-level list`. In three of those workspaces we read `models.py` directly. Two named the list `_complaints` and one named it `complaint_list`, instead of the public spec name `complaints`. Two other distinct causes also appeared in this pool: one literal `models.complaints: List[Complaint] = [...]` statement inside `models.py` raised `NameError: name 'models' is not defined`, and one route handler named `complaints` shadowed the imported list so Jinja2 failed with `TypeError: 'function' object is not iterable`.

Other facts about the base case `b3d9f112...` limit several lessons.

- Base `workspace/AGENTS.md` already has a `## Mellum` block. It names the test command `uv run --frozen python -m pytest tests`, `uv run --frozen` Python calls, existing dependencies, scoped changes, keeping tests, a pre-finish test run, and `Do not: start servers`. LPE1 and LPE9 treatments partly repeated rules that were already present.
- Automatic context file loading is off (`--no-context-files`). The model sees `AGENTS.md` only when it reads the file with a tool.
- The base `instruction.md` and `specs/roadmap.md` still include a Phase 1 operator story that names `uv run python app.py` with reload. That text invites live server starts even next to `Do not: start servers`.
- The project test suite under `tests/` tests the Phase 1 home page only. `specs/roadmap.md` says so explicitly. A pass of `pytest tests` does not exercise the Phase 2 board or model.

## Lesson-by-lesson synthesis

The medians in this section cover all counted slots for each arm, including mechanically invalid slots, and match the lesson writeups. Valid check rates use valid slots only. All-trial check rates use all slots. Fixed-sample pass count here means valid passes out of all counted slots. LPE12 trial 3 illustrates why that definition matters: it graded 13 of 13 checks but counts as zero passes in fixed-sample pass counts because its mechanical status is `invalid`.

### LPE1 Project facts and test command

The facts arm passed 1 of 3 trials (1 fixed-sample pass) and the control passed 0 of 3. The facts arm had two valid trials with 22 of 26 checks (84.6%) and one invalid trial, giving 28 of 39 checks (71.8%) across all trials. The control had three valid trials with 26 of 39 checks (66.7%). Medians for all trials favored control on cost: turns 38 versus 65, total tokens 14,028 versus 22,666, wall 100.3 s versus 194.0 s, and tool errors 4 versus 12.

The mechanism was partly visible and partly contradicted by behavior. The facts arm read `AGENTS.md` in 3 of 3 trials and the control read it in 2 of 3 trials. The facts arm still had two live-server starts against one in control and one wrong test command. One facts trial ended `sandbox_failed` with exit 125 after the agent exited 0. The public `result.json` in that trial had `error: null` because the runner dropped `CommandResult.cleanup_error`. Commit `c6cd700` later preserved that cleanup error as a `cleanup` error block.

The sample is three trials per arm on two new case hashes, neither of which is the plain base case. The control removed the existing `## Mellum` block instead of using plain base case `b3d9f112...`. The treatment replaced one project-facts block with a similar block. A 1-versus-0 pass difference at n=3 with worse cost medians is a weak and confounded signal. The facts-only form of LPE1 is not a candidate for the combined collection. Its useful dependency and test-preservation rules already exist in the base `AGENTS.md`.

### LPE2 Name the layout

Both arms passed 0 of 2 trials. The layout arm passed 21 of 26 checks (80.8%) and the reused control passed 18 of 26 (69.2%). The layout arm produced zero out-of-layout files, against two out-of-layout files in one shared control trial (`668080` created `models/__init__.py` and `models/complaints.py`). The layout arm had lower median turns (63.5 versus 71.0), tokens (24,690 versus 39,008.5), and compactions (3 versus 5). It had higher median wall (444.7 s versus 340.5 s) and more tool errors (8 versus 5). Run `821f22` failed only the timezone-aware timestamp check.

The line reached `instruction.md` as planned and told the model to read the spec for file paths. One of two layout trials produced no out-of-layout files, and both created `models.py`, `templates/complaints.html`, and `app.py` edits. Still, base `specs/roadmap.md` already has a `## Layout` section, and the screen only shows a two-trial directional signal on layout discipline.

Evidence strength is low. The sample is two treatment trials against two reused LPE5 control trials from an earlier window. Before the counted pair, two LPE2 attempts stopped without writing `result.json`. Both partial attempts are named in the writeup, and a disk check showed no `result.json` for them, so they were not hidden passes. Their existence shows a fixed-sample process that relies on human intervention and prose bookkeeping. The layout pointer supports inclusion of an exact-layout instruction in the combined collection, but it does not establish a pass-rate effect.

### LPE3 Developer frame

The first LPE3 screen is superseded and invalid for two separate reasons. Both treatment trials were mechanically invalid. Trial 1 hit the 1,200 s agent timeout and ended `stopped` with 0 of 13 checks. Trial 2 hit the 200-request limit and also recorded a Darwin cleanup monitor error (`task_name_for_pid returned an empty port`). In addition, the treatment prepended the role sentence to `instruction.md`, which is the task prompt. It did not change the system prompt at all. That first screen measured a different factor from its lesson statement. Its two entries remain on the scorecard with arm label `LPE3 developer frame` and case hash `ae831f36...`.

The corrected retry used case `inputs.system_prefix` and passed `--system-prefix` to Satyrn Agent. The case hash was `d4395d83...` and both treatment trials recorded the role-sentence SHA-256 `2037ad84...` in `agent-config.json`. The mechanism reached the system prompt prefix. Pass rate was 0 of 2 in the treatment and 0 of 2 in the reused LPE5 control. One treatment trial was valid with 7 of 13 checks (53.8%) and 64 turns. The other treatment trial hit the 200-request limit (`agent_failed`, exit 1, 0 of 13 checks) and was mechanically invalid. The all-trial check count is 7 of 26 (26.9%). The shared control passed 18 of 26 checks (69.2%) on two valid trials.

Evidence strength is very low for quality claims. Only one corrected treatment trial is mechanically valid, and it scored 53.8% of checks. The treatment also used one of its two slots on a 200-turn loop. The shared control still predates the `613c3ab` harness commit. No effect on pass rate or check quality is supported. We exclude LPE3 from the proposed collection so the collection does not add a system-prefix factor with a 1-valid-sample null signal. We also keep `inputs.system_prefix` unset, which keeps `inputs_sha256` at `a4353338...` on both arms.

### LPE4 Verify the whole spec

The verification arm passed 1 of 2 trials (1 fixed-sample pass) and the shared control passed 0 of 2. The verification arm passed 20 of 26 checks (76.9%) against 18 of 26 (69.2%) for control. It created zero out-of-layout files against two in the shared control. Its median turns were 42.5 against 71.0 and median total tokens were 20,330.0 against 39,008.5. Median wall was 174.0 s against 340.5 s. It also had fewer test commands (17 versus 24), fewer tool errors (1 versus 5), and fewer compactions (2 versus 5). One verification trial passed all 13 checks and called `TestClient` on `/complaints` four times. The second verification trial ran the test command 10 times and then claimed all acceptance criteria passed while `models.py` had a broken `__getattr__` and a string timestamp.

The lesson bundles two rules: check every spec requirement, and treat test command exit 0 as task completion. The bundled second rule has a structural flaw on this case. The project test command `uv run --frozen python -m pytest tests` runs only Phase 1 home tests. Asking for exit 0 of that command gives the model a green signal for an unimplemented Phase 2, which is what trial 2 showed. Trial 1 succeeded where the model also made direct in-process requests.

Evidence strength is low: n=2 against two reused LPE5 controls from an earlier harness window. Still, LPE4 is one of only three screens with a treatment pass on a matched or shared control, and its cost medians all moved down. We include the whole-spec verification intent in the collection, rewritten to pair test command runs with required in-process Phase 2 checks. We do not copy the standalone exit-0 completion rule.

### LPE5 Quiet pytest output

Both arms passed 0 of 2 fresh matched trials. Both arms had two valid trials and zero guard or timeout replacements. Control passed 18 of 26 checks (69.2%) and quiet passed 16 of 26 (61.5%). Quiet medians were lower for turns (48.5 versus 71.0), total tokens (16,679.5 versus 39,008.5), wall (156.9 s versus 340.5 s), tool errors (2 versus 5), and compactions (1 versus 5). Full-session unique `tool_call_id` pairing counted 10 test commands and 10,010 test output bytes in quiet against 24 test commands and 75,736 bytes in control. The preregistered latest-snapshot measure gave 35,521 bytes for control and 4,011 bytes for quiet, and undercounts after compaction because earlier tool results leave the retained tail.

The `[tool.pytest.ini_options]` block reached `pyproject.toml` and produced a large measured drop in test output bytes (about 87% on the full-session measure) and in cost medians. It did not produce a pass in two trials and its aggregate check count was two checks lower. This is a context-noise configuration result, not a quality result. A first n=3 attempt stopped during trial 1 without `result.json` and was discarded.

Evidence strength is low for outcome effects (n=2 per arm) and moderate for the narrow output-volume mechanism within those four trials. Including LPE5 in the collection adds a project file change that is orthogonal to prompt wording and reduces context pressure. Its risk is small, and pre-run qualification must prove the grader still passes its baseline checks with this `pyproject.toml`.

### LPE6 Lean discovery and tools

Both arms passed 1 of 4 fresh trials (all eight trials mechanically valid). Control passed 42 of 52 checks (80.8%) and lean passed 41 of 52 (78.8%). Lean medians were lower for input tokens (11,446.0 versus 12,266.0) and total tokens (18,290.0 versus 21,027.0), and higher for turns (49.0 versus 47.5) and wall (175.4 s versus 163.4 s). Tool errors were 10 versus 11. Each arm made one out-of-layout file.

The allowlist mechanism executed: all four lean trials exposed `read_file`, `write_file`, `edit_file`, and `run_command`. Yet three effects limited it. First, both arms already ran with `--no-context-files --no-skills --remediations none`, so this screen measured a four-tool allowlist rather than a change from default discovery. Stock Satyrn Agent also has no MCP, code mode, or tool search capability in this stack. Second, the system instructions stayed at 2,048 bytes with 714 first input tokens in both arms and still named hidden tools such as `search_files` and `start_command`. The model tried the hidden tool `list_directory` in three of four lean trials, which returned unknown-tool retries. Third, lean trials registered 12 capabilities (`ToolAllowlist` added) against 11 in control.

Evidence strength is moderate for a null at n=4 (eight valid trials, no invalids) and supports only a null result. Tokens dropped modestly while checks and passes did not move. We exclude the four-tool allowlist from the combined collection because it removes file-discovery tools that this model uses and adds hidden-tool retry noise. A later test can pair an allowlist with tool-list-matched instructions, which is new work and outside the present comparison.

### LPE7 Short prompt from the spec

Both arms passed 0 of 4 fresh trials. Control had two valid and two invalid trials (both `agent_failed` at the 200-request limit). The short prompt arm had three valid and one invalid trial (also `agent_failed` at the request limit). Valid check rate was 53.8% for control (14 of 26) and 71.8% for short prompt (28 of 39). All-trial check rate was 50.0% for control (26 of 52) and 69.2% for short prompt (36 of 52). Short prompt medians were far lower for turns (33.0 versus 129.5), total tokens (12,054 versus 38,593), wall (93.3 s versus 489.2 s), tool errors (2 versus 10), and compactions (3 versus 12). Instruction size fell from 2,640 bytes to 114 bytes (95.7% reduction).

The short line did send the model to `specs/roadmap.md` and `AGENTS.md`, and the workspace spec still carried the Phase 2 bullets, layout, and Phase-1-only test warning. Cost and invalid counts improved directionally. Quality of the finished board did not pass once. Every trial in both arms failed both card checks, and most failures sat in template context wiring or card rendering.

Evidence strength for pass rate is null (0 of 4 versus 0 of 4) and for cost direction is a consistent lead within one n=4 block. Valid-only check rate (71.8%) looks higher than all-trial check rate (69.2%), so read both denominators together. LPE7's 114-byte pointer conflicts with LPE8's fuller Phase 2 instruction. We take from LPE7 the removal of the mission preamble and the direct task-first line that points to `specs/roadmap.md` and `AGENTS.md`. We keep concise Phase 2 acceptance bullets in `instruction.md` rather than only a 114-byte pointer, because the LPE8 structured prompt had the strongest pass lead.

### LPE8 Scope fence and in-process checks

This screen gave the strongest pass signal among the 12 lessons. The scope fence arm passed 2 of 4 fresh trials and the fresh control passed 1 of 4. Control had four valid trials and all-trial checks of 37 of 52 (71.2%). The treatment had three valid and one invalid trial, with valid checks of 33 of 39 (84.6%) and all-trial checks of 44 of 52 (84.6%). The invalid treatment trial hit the 200-request limit after looping on a mistyped workspace path, yet it had 11 of 13 checks passing. The treatment's median turns (50.0 versus 54.5), tokens (21,253.5 versus 21,447.5), and wall (186.4 s versus 185.3 s) were close to control. Tool errors were 1 in treatment against 12 in control.

Mechanism evidence is mixed but informative. Live-server starts dropped from one in control to zero in treatment. The scope metric itself did not separate the arms: both arms created only `GET /` and `GET /complaints` and no out-of-scope routes. Every final workspace had `TestClient` tests, but zero of the eight wrote `follow_redirects=False` in its tests. The model read `AGENTS.md` in 2 of 4 control trials and 3 of 4 treatment trials. So the scope fence part matched the server behavior, while the literal `follow_redirects=False` wording was not copied into tests.

Evidence strength is low-to-moderate for a lead (n=4 per arm, one invalid treatment with 11/13 checks, bundled scope and in-process factors). We include LPE8 as the main prompt skeleton for the collection. Its changes touch `instruction.md`, `workspace/specs/roadmap.md`, and `workspace/AGENTS.md`, and its `AGENTS.md` in-process rules are reinforced in the collection task instruction where every trial reads them.

### LPE9 No-bend project facts

Both arms passed 0 of 4 fresh trials. Control had three valid and one invalid trial (200-turn loop with 4 of 13 checks). The no-bend arm had four valid trials. Valid check rate was 79.5% for control (31 of 39) and 61.5% for no-bend (32 of 52). All-trial check rate was 67.3% for control (35 of 52) and 61.5% for no-bend (32 of 52). No-bend medians were lower for turns (54.0 versus 69.0), tokens (21,056 versus 25,705), and wall (197.8 s versus 226.7 s), but the control's invalid 200-turn trial pulls those control medians up.

The target bend behaviors never happened in either arm: zero package installs, zero dependency or lockfile edits, zero added test configuration files, and zero weakened tests. Base `AGENTS.md` already told the model to use existing dependencies and not weaken tests. Neither arm created an out-of-layout file. In two control trials the model appended tests to `tests/test_home.py` without changing original assertions. The no-bend arm created or edited zero test files in four trials.

Evidence strength for a no-bend benefit is null with no headroom on the target behavior. The hint that no-bend trials wrote no new tests is a caution for the combined collection, where we want the model to run Phase 2 checks beyond the Phase 1 test. We exclude LPE9's standalone bullet set. Narrow dependency and lockfile protection is kept in plain prose without banning test configuration filenames or discouraging test additions.

### LPE10 Recent-context compaction

Both arms passed 0 of 2 fresh trials. Control had two valid trials with 19 of 26 checks (73.1%). The 8,000-token treatment had one valid trial with 8 of 13 checks (61.5%) and one invalid trial at the 200-request limit with 0 of 13 checks. Its all-trial checks were 8 of 26 (30.8%) and its all-slot medians were 112.0 turns, 38,330.5 tokens, and 551.3 s wall against control medians of 47.0 turns, 20,896.0 tokens, and 173.4 s wall. Both arms recorded 11 capabilities and control kept `LLMCompaction`.

Source inspection explains the odd compaction numbers in the results record. In ds4-py `compaction_tail.py`, `plan_tail` computes `budget = max(1, min(ctx // 10, 50_000))`. At the default context window of 20,480, default tail budget is 2,048 tokens. For `RecentContextCompaction`, Satyrn Agent `recent_context.py` passes a temporary window with `ctx = keep_recent_tokens * 10` to `plan_tail`. At the setting 8,000 that gives budget 8,000 tokens as intended. Yet `plan_tail` runs a user-boundary scan up to `2 * budget` (16,000 tokens here) and retains whole exchanges. In `compaction.py`, a plan with `cut_messages == 0` or `bottom_tokens <= system_end_tokens` returns `noop`.

That math matches the observed behavior. Control kept 4,784 to 4,950 tokens after two compactions. Treatment completed seven compactions and kept 10,668 to 11,219 tokens each time, and 20 more attempts returned `noop`. Treatment summaries named all eight requirement probes, while control summaries omitted the exact list name and card or layout details. Better summary probe coverage still coincided with more compactions, `noop` attempts, and a 200-turn loop. The larger window uses a large share of a 20,480-token context and leaves less room before compaction triggers. The screen does not prove summary omission caused failures, and it shows no benefit from the 8,000 setting.

Evidence strength is low (n=2 per arm, one treatment valid), but the mechanistic cost pattern is clear and source-explained. We exclude LPE10 and keep default `LLMCompaction` with default tail planning on both arms of the collection.

### LPE11 Model and sampling profile

This lesson compared two applied profiles rather than a plain control against one treatment. Both arms used `--apply-model-profile` on base case `b3d9f112...`. Model-card sampling (`temperature 0.7`, `top_p 0.8`, `top_k 20`, seed `1`, thinking `off`) passed 0 of 2 trials with 18 of 26 checks (69.2%). Greedy sampling (`temperature 0.0`, `top_p 1.0`, `top_k 0`, seed `1`, thinking `off`) passed 0 of 2 trials with 17 of 26 checks (65.4%). Greedy medians were lower for turns (27.0 versus 43.0), total tokens (14,061.5 versus 20,899.0), and wall (118.6 s versus 188.7 s). Greedy created one out-of-layout file (`test_complaints.py`). All four trials were valid and recorded the declared values in `configuration.runtime.model_profile`, including family defaults `min_p: 0.0` and `presence_penalty: 1.5`.

The profile application mechanism worked and is now recorded in the runtime event. Two interpretation limits remain. First, model-card sampling here matched Satyrn Agent's default unapplied sampling values except for the pinned seed `1`. Second, all four trials used seed `1` on every replicate. Fixed seed `1` with greedy decoding on four replicates of one arm produces near-identical or identical starting RNG state on every slot. An n=4 block with greedy fixed seed `1` then measures repeatability of one trajectory (up to engine numerical variation) more than it samples the independent-trial distribution. With unseeded default runtime, each slot draws a separate process RNG seed, which gives independent sampling draws across slots.

This finding leads to our shared-configuration choice. Leave `--apply-model-profile` off on both arms. Both arms then draw independent per-process sampling seeds and share the historical plain-control command digest `7b61b651...`. State the real runtime sampling values explicitly in the preregistration rather than trusting `effective_sha256` to describe them. The trade-off and harness telemetry gap are detailed in the harness section.

### LPE12 Completion follow-up prompts

Both arms passed 0 of 2 fresh trials. Control had two valid trials with 4 of 13 and 8 of 13 checks (12 of 26, 46.2%). The follow-ups arm had one valid trial with 9 of 13 checks (69.2% valid, 22 of 26 or 84.6% all-trial) and one invalid trial that passed all 13 of 13 checks. The invalid trial (`20261228T135951Z-dbd0c4`) failed during cleanup with exit 125 and error `The command process tree monitor failed: [Errno 5] task_name_for_pid returned an empty port for process 99860`. Its public record simultaneously has `sandbox.cleanup.complete: true` with `sandbox.cleanup.error: null` and a top-level `error` block with `stage: "cleanup"`.

The follow-up mechanism never fired. Both treatment trials emitted one `completion_check` with reason `complete`, zero sent follow-ups, and zero empty, refused, or question triggers. Source inspection at Satyrn Agent `d6a232c` shows why two branches had low or zero availability on this policy. The refused-finish branch requires a `finish_refused` event from a finish check, and the plain arm has no finish check. The empty-reply branch fires only on blank output or output starting with `{"name"` or `<tool_call`, and neither treatment trial produced one. Question replies must end with `?`. Across all scorecard v3 entries, `empty_turns`, `question_turns`, `refused_finishes`, and `followups` sum to zero, though only LPE12 treatment ran the rule.

Two further design costs exist in `satyrn_agent/cli.py` and `completion_followups.py`. With `--completion-followups`, the CLI diverts from `agent_cli.command` to `_run_completion_followups` and calls `runtime.run` once per prompt segment, saving after each segment. Each `AgentRuntime.run` call builds a fresh `UsageLimits(request_limit=self._request_limit)` in ds4-py. So a base prompt plus up to five follow-up prompts can spend up to six separate 200-request budgets within the 1,200 s wall deadline, rather than one shared 200-request budget.

The Darwin cleanup race that invalidated trial 3 is fixed in Satyrn Evals `5f2b059` on integration head `4b8d012`. The LPE12 sample stays unchanged with one invalid trial. Because the rule never fired and carries request-budget and runner-path risks with zero observed effect, we exclude LPE12 from the collection.

## Harness flaws and open risks

GitHub issue state does not match local code state in one direction. Several issues remain `OPEN` on GitHub because the fixes exist only on unpushed local integration branches. Judge fixed versus open by the code at `4b8d012` and `d6a232c`. For example, `satyrn-evals#100` is open on GitHub even though the Phase 2 grader repair landed locally at `b538f21` and the case hash is `b3d9f112...`.

### Fixed in the current local stack

| Item | Fix commit | What it fixed | Remaining limit |
| --- | --- | --- | --- |
| Dropped cleanup error on agent exit 0 | Satyrn Evals `c6cd700` | Nono cleanup error is preserved as a `cleanup` error block instead of `sandbox_failed` with `error: null` (seen in LPE1 `5db9f7`). | Later cleanup races still create `cleanup` error blocks on some trials. |
| First Darwin empty task-port case and system prefix input | Satyrn Evals `613c3ab` | Added `inputs.system_prefix` with digest and `--system-prefix` (or `--append-system-prompt` on Pi). Ignored empty task port for already-exited processes. | Did not cover the process-exit window where `proc_pidinfo` still reports live. That gap caused LPE12 `dbd0c4`. |
| Second Darwin cleanup monitor race | Satyrn Evals `5f2b059`, on integration `4b8d012` | Retries empty task port and treats a persistently empty port as detached and exiting. Model-free tests cover detached children and transient empty ports. Branch suite reported 758 passed and 21 skipped. | No live trial in the retained scorecard ran on `4b8d012` yet. Live behavior on this fix is unproven until new trials run. |
| Phase 2 grader correctness and layout | Repaired at `b538f21`, regression fixtures at `d92eb36` | Runtime model checks, date and seed checks, redirect refusal, Phase 2 prompt cleanup, layout section, `.pydantic-ai-harness/**` layout ignore. Case hash `b3d9f112...` stable through all 12 lessons. | Grader still checks specific model and card contracts that most model runs fail. Public test suite remains Phase 1 only. |
| Scorecard grouping and intervention fields | Localpowers schema v2 and v3, Satyrn Evals `f566d26` and `3021b39`, Satyrn Agent `235efea` and `69678b8` | Localpowers scorecard separates rows by arm, case hash, and effective config hash. Guard and replacement counters are mapped into metrics and entries. LP.5b runtime blocks are recorded. | Guard counters do not cover Nono denials or ordinary tool timeouts. `result.json` still lacks git source commits (next section). |

### Open, unfixed, or partially fixed flaws

| ID or topic | State at current commits | Tracking (do not file new issues now) | What it affects |
| --- | --- | --- | --- |
| H1 Timeout, request-limit, and parser classification | Unfixed | `satyrn-evals#101` (open) | Model loops at 200 requests or 1,200 s are marked mechanically `invalid`, with no `error` block for timeout or request limit. |
| H2 Fixed-sample decision and report grouping | Unfixed | `satyrn-evals#102` (open) | `report.py` ranks and names a leader on valid-only rate, reads one root, splits arms by case id, and can emit a leader for a one-arm case group. |
| H3 Configuration identity omits prompt and case content | Unfixed in hash inputs | `satyrn-evals#98` (open), ADR 0005 | `command_sha256` and `inputs_sha256` do not hash `instruction.md` or workspace files. `effective_sha256` omits `case_sha256` and git commit SHAs. |
| H4 Unapplied model profile and missing runtime sampling record | Unfixed | Partly related to `satyrn-evals#98`, proposed follow-up below | Unapplied trials run stochastic temp 0.7 with a random per-process seed while `effective_sha256` hashes profile values temp 0 and seed 1. Runtime event omits sampling when profile is off. |
| H5 Public records omit git source commits | Unfixed | ADR 0005 and LP.5b records do not cover git SHA | `result.json` and scorecard record agent version `0.1.0` only, with no Satyrn Agent or Satyrn Evals commit SHA. Cross-lesson rows hide harness changes. |
| H6 Cleanup monitor output contradicts sandbox cleanup field | Partially fixed | `satyrn-evals#101` and `4b8d012` | LPE12 `dbd0c4` has `sandbox.cleanup.complete: true` and `error.stage: "cleanup"`. `mechanical_status_for` marks any `cleanup` stage error invalid. |
| H7 Partial attempts and batch runner absence | Unfixed | `satyrn-evals#99` (open) | Attempts without `result.json` vanish from `report.py` and scorecard unless prose names them. CLI exit 1 on invalid trials breaks naive `set -e` scripts. |
| H8 Guard and timeout counters scope | Telemetry mapped, scope narrow | `satyrn-evals#103` (open), `satyrn-agent#116` (open), `satyrn-agent#115` (open) | `guard_blocks` and `timeout_replacements` count guardrail events only. All Easy trials load no guards, so zero counters are expected and prove nothing about live-server refusals. |
| H9 Explicit rules files and `AGENTS.md` attenuation | Unfixed | `satyrn-evals#104` (open), `satyrn-agent#117` (open) | With `--no-context-files`, `AGENTS.md` is not auto-loaded. Model read rates were 2 of 4 to 3 of 4 in LPE8 and LPE9. Case inputs cannot declare an explicit rules file. |
| H10 Pi support and cross-agent mismatch | Unfixed by design in current options | `PATHS.md` and `sandbox/agent.py` `_explicit_input_arguments` | Four CLI options refuse Pi. `system_prefix` appends on Pi and prepends on Satyrn Agent. All 12 lessons ran Satyrn Agent only, while harvest sources were Pi. |
| H11 Allowlist versus system prompt text | Unfixed | Related to LPE6 findings, proposed follow-up below | Default 2,048-byte system text names tools hidden by `--tool-allowlist`. Model tried hidden `list_directory` in three of four lean trials. |
| H12 Measurement conventions | Unfixed conventions | LPE5 and LPE7 results records | Latest-snapshot test bytes undercount after compaction. No model-request count in public record. Wall time includes grading after a 1,200 s agent timeout. |

#### H1, H6, and H7: status, validity, cleanup, and missing records

Source in `runtime/attempt.py` at `4b8d012` shows exact rules. `mechanical_status_for` returns `invalid` whenever `agent_exit_code not in {0, None}`. A 1,200 s agent timeout exits with 124 and `status_for` maps it to `stopped`, yet mechanical status is `invalid` and `error` is `null`. The LPE3 retry run `71bdea` recorded `duration_seconds` 1259.314 despite the 1,200 s agent timeout. The field `timing.duration_seconds` measures from agent phase start through grading and cleanup. The grader still runs after an agent timeout.

A 200-request limit exits Satyrn Agent with code 1 and stderr `The next request would exceed the request_limit of 200`. That maps to `status: "agent_failed"` and `mechanical_status: "invalid"` with `error: null` and cleanup reported complete. Model parser failures that exit non-zero take the same path. In contrast, a model that finishes with exit 0 and bad code gets `status: "failed"` and `mechanical_status: "valid"`. So budget exhaustion from model loops is classified as a mechanical fault rather than a model outcome. That matches the problem statement of `satyrn-evals#101`, which is still open.

`status_for` also maps exit code 124 inside grader check results to trial `status: "stopped"`, and `mechanical_status_for` marks infrastructure check exits invalid. A grader check timeout and an agent wall timeout thus share `status: "stopped"`. Nono can also map timeout exit 124 to 125 when cleanup records an error, turning a timeout into `sandbox_failed`. In `status_for`, the test `agent_exit_code not in {0, None}` runs before `stage == "engine"`, so a non-zero agent exit paired with an engine stage fault reports `agent_failed`.

For cleanup monitoring, `4b8d012` fixes the Darwin exit-window cause, not the record-field tension. `mechanical_status_for` tests `stage in MECHANICAL_FAILURES` (which includes `cleanup`) before it reads `sandbox_metadata.cleanup.complete`. A trial can still carry `sandbox.cleanup.complete: true` and be `invalid` from a `cleanup` error block, as LPE12 `dbd0c4` does. This record shape is valid under schema v4, but a reader or script that checks only `sandbox.cleanup.complete` will disagree with `mechanical_status`.

Batch execution has two operational traps for the collection implementer.

- Partial attempts leave directories under `<run-root>/runs/<run_id>/` with `instruction.md`, `agent-config.json`, logs, and Nono artifacts, but no `result.json` and no failure JSON. `report.py` globs `result.json` files only. A check of disk contents showed that the three known partial directories match the three discarded runs named in LPE2 and LPE5 prose. Nothing else on disk is a hidden completed LPE trial. Without `satyrn-evals#99` (a tracked resumable batch manifest), a human has to track slot membership by hand.
- The `run` handler in `cli.py` prints the `result.json` path for each produced record and then returns exit code `0` only if every produced record in that invocation has `mechanical_status == "valid"`. It returns exit code `1` for a cleanly recorded invalid trial, including a model 200-turn loop. A wrapper that runs `set -e`, chains slots with `&&`, or treats CLI exit 1 as a runner crash will stop the fixed sample on the first loop. A wrapper that treats exit 1 as "re-run trial" will replace trials by outcome. Both behaviors violate no-optional-stopping rules.

#### H2: fixed-sample reporting in `report.py`

At `4b8d012`, `runtime/report.py` still implements the code described in `satyrn-evals#102`:

- `_summarize_arm` sets `pass_rate = passed / len(valid)` using valid trials only and mean duration over valid trials only.
- `_rank_key` sorts by descending `pass_rate`, then ascending `invalid_trials`, then mean duration. An arm with one valid pass and several invalids has `pass_rate` 1.0 and can outrank an arm with two valid passes and more total failures.
- `_decision` returns `status: "leader"` whenever exactly one arm holds the highest valid-only rate. It does not check `invalid_trials`, sample size, or a preregistered decision rule.
- `build_report` takes one `run_root` and groups records by `record.case` first, then by `_arm_id(record)`. Our collection treatment uses a new case id so that the grader and base case stay untouched. `build_report` puts control and collection into two separate `CaseReport` objects, each with one arm. `_decision` on a one-arm report returns `status: "leader"` with that single arm as leader if it has a valid pass rate.
- If two different case content hashes share one `record.case` id in the same root, `build_report` raises `ValueError` instead of comparing them. So the same base case id cannot be used for both prompt arms inside one root.

Localpowers `src/localpowers/scorecard.py` avoids the `report.py` leader claim and separates summary rows by arm, case hash, effective config hash, agent version, model, and host profile. It still has three small conventions to know when reading the scorecard. First, entry field `passed` is `mechanical_status == "valid" and status == "passed"`, so LPE12 `dbd0c4` has `passed: false` beside `checks_passed: 13`. Second, summary `Passed / runs` divides valid passes by all counted runs in the group, which is a fixed-sample fraction, while `Valid check rate` and `All-trial check rate` have different denominators. Third, the summary `Capabilities` column sums capability registrations over trials in the row (values such as 22, 33, or 44), which is a sum and not a per-trial count. Finally, LPE3's superseded first screen and corrected retry use the same arm label and sit in separate summary rows only because their case hashes differ.

#### H3 and H5: what configuration hashes cover and omit

We read `_input_digests`, `_effective_configuration_sha256`, and `AgentSpec.digest` in the Satyrn Evals source at `4b8d012` and tested them against retained records.

- `command_sha256` comes from `AgentSpec.digest`. It passes the literal string `"instruction"` as the prompt argument to build the command template before hashing. So `command_sha256` hashes flag shape, model flag values such as `--temp` when present, and `--system-prefix` text when declared, but not the instruction text.
- `inputs_sha256` comes from `_input_digests`, which hashes declared `extensions`, declared `skills`, and the text of `system_prefix`. For every plain case without those declarations, `inputs_sha256` is `a435333852720e1d3de3f2b07ac491fdf14e23b9c0e6fa0204e375a8723543dc`, whether `instruction.md` or `AGENTS.md` changes or not.
- `_effective_configuration_sha256` hashes `arm`, `agent.metadata()`, selected `model` fields from the model profile file, `command_sha256`, `inputs_sha256`, the post-run `runtime` block, and the post-run `capabilities` list. It does not hash `case_sha256` or `case` id. Because `runtime` and `capabilities` come from the finished trial, `effective_sha256` cannot be computed from configuration alone before the trial runs.

We proved this numerically with the proposed collection hashes. In the collection proposal below, control and treatment have different `case_sha256` values (`b3d9f112...` and `4ea3d37a...`) and different `instruction.md` SHA-256 values (`61fe49eb...` and `faa42a8d...`). Yet both have the same `command_sha256` (`7b61b651...`) and `inputs_sha256` (`a4353338...`). Their expected `effective_sha256` values differ only because the `"arm"` string differs. If an operator runs base case `b3d9f112...` under the arm label `LPE easy collection` by mistake, the expected `effective_sha256` is the same `27a3a2ee...` and only `case_sha256` shows the wrong prompt.

Public records also omit source revisions. `result.json` `agent` is `{name: "satyrn-agent", version: "0.1.0", model: ..., reasoning: "off"}`. Top-level `engine` is the static string `pydantic-evals`. `sandbox.package_revision` is Nono `0.16.0`. None of these fields records the Satyrn Agent git commit or the Satyrn Evals git commit. That explains why scorecard rows from `c6cd700` through `dd1c6a3` all show `0.1.0` and why LPE writeups had to cite git commits from outside knowledge. `case_sha256` does cover grader file bytes, so grader revision identity is protected by `case_sha256`. Nono `agent_profile_sha256` and `verifier_profile_sha256` changed between LPE10 and LPE12 controls even with the same host profile hash, because Nono profiles embed per-run paths, so those two digests are not cross-trial constants.

#### H4: runtime sampling when the model profile is not applied

This is the largest previously unrecorded confound across the 12 Easy screens. In `sandbox/agent.py`, `_satyrn_agent_command` passes `--non-interactive`, `--prompt`, `--nothink`, `--request-limit 200`, `--no-context-files`, and `--no-skills`. Only `inputs.apply_model_profile == True` adds `--record-model-profile`, `--tokens`, `--seed`, `--temp`, `--top-p`, and `--top-k`. When `apply_model_profile` is false, none of those sampling flags are passed.

In Satyrn Agent `capabilities/sampling.py` and `settings.py`, missing CLI sampling overrides leave the Bonsai 2 9B non-thinking family profile in effect: `temperature 0.7`, `top_k 20`, `top_p 0.8`, `min_p 0.0`, and `presence_penalty 1.5`. In ds4-py `engine/sampling.py`, when `seed` is `None` or `0`, the sampler seed is set from `int(time.time()) ^ (os.getpid() << 32) ^ time.process_time_ns()`. Each unapplied trial thus samples stochastically at temperature 0.7 with a different seed derived from wall clock and PID.

At the same time, `_effective_configuration_sha256` builds its `model` block from `settings` in the model profile JSON file: `temperature: 0.0`, `top_p: 1.0`, `seed: 1`. So every LPE1 through LPE10 and LPE12 record hashed `temperature 0.0` and `seed 1` into `effective_sha256` while the model actually sampled at temperature 0.7 with an unrecorded random seed. The `configuration.runtime` block in those trials omits `model_profile`, as a check on LPE12 control showed. `agent-config.json` records `model_profile` only through the top-level profile hash and omits `apply_model_profile` when false. The public record never states the actual sampling values.

Three consequences follow. First, run-to-run variance in the screens came from unseeded temperature-0.7 sampling. That helps explain wide swings such as LPE7 control 0/4 with two 200-turn loops, LPE12 control checks of 4/13 and 8/13, and LPE8 control 1 pass against treatment 2 passes. Second, the greedy or deterministic label attached to `model-profile.json` was not true at runtime for LPE1 through LPE10 and LPE12. Third, LPE11 greedy and model-card arms are the only trials among the 12 lessons that pinned and recorded sampling. A correct `effective_sha256` match thus proves command-flag and runtime-block identity on unapplied arms. It does not prove true sampling identity.

When `--apply-model-profile` is on, it also passes no `--min-p` or presence-penalty flag. The values `min_p 0.0` and `presence_penalty 1.5` come from the Bonsai non-thinking family profile, not from the model profile JSON file. `--record-model-profile` is what records them into `runtime.model_profile`. The model block inside `effective_sha256` still omits `top_k` and `thinking` directly, though both appear elsewhere when the profile is applied.

#### H8, H9, H10, H11, and H12: narrower mechanism and measurement risks

Guard counters and timeouts: `guard_blocks`, `guard_replacements`, and `timeout_replacements` are derived from guardrail intervention events. In `runtime/metrics.py`, `timeout_replacements` increments on replacement interventions, not on shell commands that time out. All Easy lessons loaded no guards and used `--remediations none`, so all three counters are zero by construction. Live-server starts in LPE1 (one in control, two in facts) and LPE8 control (one start) were not guard refusals and did not raise `guard_blocks`. Satyrn Agent's 60-second explicit shell timeout cap clamps only explicit tool timeout arguments above 60 seconds, omitted tool timeouts keep the baseline 30-second default. Zero `timeout_replacements` does not prove that no shell command timed out. Nono stderr lines such as `sandbox_extension_issue_file ... Operation not permitted` also appear in raw stderr, including a partial run whose agent finished a final answer, and are not counted as guard blocks.

Rules loading: `InstructionInputs` supports `instruction`, `workspace`, `extensions`, `skills`, and `system_prefix` only. There is no case input for explicit rules or context files while `--no-context-files` is set. The Satyrn Evals harness also hard-codes `--no-context-files` and `--no-skills` in the Satyrn Agent base command. Any `AGENTS.md` persuasion reaches only the share of trials in which the model chooses to read that file (2 of 4 to 3 of 4 in LPE8 and LPE9). Collection-critical rules must sit in `instruction.md`, which is always the user prompt.

Pi coverage and option parity: all 12 lessons ran `--agent satyrn-agent` with provider `nono`. Pi rejected `--tool-allowlist`, `--compaction-keep-recent-tokens`, `--apply-model-profile`, and `--completion-followups` by explicit harness checks. For `inputs.system_prefix`, Pi receives `--append-system-prompt` (appended after the default system prompt) while Satyrn Agent receives `--system-prefix` (prepended). Pi's agent timeout is also 600 s in `PI_AGENT` against 1,200 s for Satyrn Agent. The Mellum Worker, AI Dev Workshop, and AgentClinic evidence harvested for Easy came from Pi. None of the positive or null signals here transfers to Pi without a separate Pi experiment.

Allowlist mismatch and measures: LPE6 showed that hiding tools without editing system instructions creates unknown-tool calls. Three measurement limits recur. First, latest-snapshot test output loses compacted history, so full-session `tool_call_id` pairing is needed. Second, the public record has no model-request counter. Prior lessons counted assistant `message_end` events in `agent.trace.jsonl` and found that count equal to turns. Third, scorecard wall time covers the agent plus grader and cleanup, not agent decode time alone.

### Proposed follow-ups recorded locally, not filed

Per ADR 0004 and the SDD deferred issue rule, these follow-ups stay here until the user asks to file them. Items with an open issue are listed for their next scope comment rather than as duplicate issues.

| Proposed title or issue target | Problem | Required result | Related records |
| --- | --- | --- | --- |
| New Satyrn Evals issue: record effective sampling on every Satyrn Agent trial and hash only applied settings | Unapplied trials sample at family defaults (temp 0.7, seed random) while `effective_sha256` hashes profile `temperature 0.0` and `seed 1`, and runtime block omits sampling. | Emit effective sampling and effective RNG seed in `configuration_effective` on every Satyrn Agent trial, independent of `--apply-model-profile`. Hash effective runtime sampling in `effective_sha256` and omit unapplied profile placeholders from that block. | ADR 0005, LPE11 writeup, this record section H4 |
| New Satyrn Evals issue: bind case content and source revisions into configuration identity | `command_sha256` uses literal `"instruction"`, `inputs_sha256` ignores workspace and instruction files, and `effective_sha256` omits `case_sha256` and git SHAs. `effective_sha256` also needs post-run fields. | Include `case_sha256` and instruction digest in pre-run command or input digests. Compute a pre-run `planned_configuration_sha256` and keep post-run runtime evidence separate. Record Satyrn Evals and agent git SHAs (or wheel revision) in `result.json`. Add tests where two prompt-only case variants differ in hash under the same arm label. | `satyrn-evals#98`, ADR 0005, LPE2 to LPE9 writeups, section H3/H5 |
| Scope comment for `satyrn-evals#101` and `satyrn-evals#103` | Request-limit and timeout exits lack `ErrorBlock` and become mechanical invalid, `cleanup.complete: true` can coexist with `error.stage: cleanup`. Guard counters exclude Nono denials and shell timeouts. | Add explicit outcome reason (`timeout`, `request_limit`, `parser_error`, `cleanup_monitor`) separate from mechanical fault stages, align `cleanup.complete` with stage error, and add Nono sandbox denial counts separate from guard blocks. | LPE1 `5db9f7`, LPE3 first screen and retry, LPE7, LPE10, LPE12 `dbd0c4` |
| Scope comment for `satyrn-evals#102` | Report uses valid-only rate for ranking and `leader`, takes one root, splits different case ids into separate reports, and names a sole arm `leader`. | Implement fixed-sample decision from preregistered rule, never label single-arm or incomplete comparisons `leader`, allow multi-root and declared paired-case comparisons, and include invalid slots in fixed-sample rates. | LPE2, LPE4, LPE12 writeups, section H2 |
| Scope comment for `satyrn-evals#99` | Partial attempts leave no `result.json`, three discarded roots lack manifests, and CLI exit 1 on mechanical invalid breaks batch shells. | Write a slot manifest at batch start, write a terminal record or terminal failure marker for every started slot including runner exceptions, document `run` exit codes as mechanical status only, and support resume of fixed registered slots. | LPE2 and LPE5 partial runs, section H7 |
| New Satyrn Agent issue: share one request budget across completion follow-ups | `run_with_completion_followups` calls `runtime.run` per segment and each call gets a fresh `UsageLimits(request_limit=200)`. Total requests across segments can exceed 200. | Carry one shared usage limit budget across the base prompt and all follow-up prompts of one task. Add model-free tests that cap total model requests at 200 across follow-ups. | LPE12 writeup and `completion_followups.py` |
| New Satyrn Agent issue or scope item: align system prompt tool list with `tool_allowlist` | `--tool-allowlist` hides tools from execution, but default system text still names hidden tools, causing unknown-tool retries. | Build the tool list section of system instructions from the registered allowlist, or pass an explicit tool-list instruction when an allowlist is set. Measure hidden-tool attempts in scripted and live checks. | LPE6 writeup, section H11 |
| Localpowers housekeeping: add missing index rows | `docs/research/README.md` lists LPE1 to LPE5, LPE7 to LPE9, and LPE12, but omits index rows for LPE6, LPE10, and LPE11 preregistrations and results. | Add the six missing index links in a small housekeeping edit. | Research index table |

## Proposed Easy collection

### Design goal and boundary

The collection tests whether one explicit combination of prompt and project configuration changes can beat a fresh matched plain control on AgentClinic Phase 2 at n=4 per arm. It obeys the Easy boundary: persuasion and project configuration only. It loads no extension, guard, acceptance gate, custom tool, or workflow hook. It uses no system prefix input and no completion follow-up runner rule.

We do not stack all 12 lessons. Several lessons contradict one another on files, several repeat what base case `b3d9f112...` already contains, and several target behaviors that never happened in the model's control runs. We also do not call the result a sum of measured effects. Single-factor screens with shared or tiny controls cannot predict an additive combined effect. The collection is one new declared arm with an explicit composition, tested against a fresh control run under the same stack and runtime flags.

### Shared runtime policy on both arms

Both arms run the exact plain agent command policy used by the fresh controls of LPE5 to LPE10 and LPE12, with model-profile application off. Both arms use the same base model profile file (`dbd52e6e...`), host profile (`656b661b...`), weights, and Nono `0.16.0`. Both use agent policy `--no-context-files --no-skills --remediations none`, the default tool set, and the default `LLMCompaction` owner. Both call `satyrn-evals run` without the four optional behavior flags.

Keeping `--apply-model-profile` off is a deliberate choice with a documented caveat:

- It keeps `command_sha256` at `7b61b651...`, identical to the 22 fresh base-case controls, and gives each of the four trials per arm an independent process-derived sampling seed. Four replicates per arm then measure independent sampling draws from the runtime distribution instead of four copies of one fixed-seed greedy trajectory.
- The real runtime sampling on both arms is Satyrn Agent's Bonsai non-thinking family profile: `temperature 0.7`, `top_p 0.8`, `top_k 20`, `min_p 0.0`, `presence_penalty 1.5`, and thinking `off`, with an unseeded per-process RNG seed.
- The cost is that `effective_sha256` on both arms includes `temperature: 0.0` and `seed: 1` from the unapplied profile JSON. We treat that part of `effective_sha256` as a known harness mislabel (H4) and never cite it as runtime sampling evidence. Our configuration identity instead pairs `command_sha256` (`7b61b651...`, which proves no `--seed` or `--temp` overrides were passed) with `case_sha256`, per-file SHA-256 values, and expected `effective_sha256`.

### Included lessons and exact changes

The combined case is `agentclinic-workshop-01-complaints-board-lpe-collection`. It is an exact copy of base case `b3d9f112...` with changes to only five files: `case.yaml`, `instruction.md`, `workspace/AGENTS.md`, `workspace/pyproject.toml`, and `workspace/specs/roadmap.md`. Every grader file, baseline file, provenance file, workspace application file, template file, and lockfile stays byte-identical to the base case. The `case.yaml` change replaces only its first line with `id: agentclinic-workshop-01-complaints-board-lpe-collection`. It adds no `inputs.system_prefix`, no `extensions`, and no `skills`.

| Source factor | Where it lands in the combined case | Exact change and reason |
| --- | --- | --- |
| LPE8 scope fence and in-process checks (main skeleton) | `instruction.md`, `workspace/specs/roadmap.md`, `workspace/AGENTS.md` | Phase 2 scope only, remove Phase 1 user stories and the `uv run python app.py` operator story from prompt and roadmap, keep Phase 1 must-pass rule, keep `TestClient(app)` and `follow_redirects=False` and no live servers in `AGENTS.md`. |
| LPE2 layout pointer (adapted) | `instruction.md` | Point to exact paths in `## Layout` of `specs/roadmap.md`, state `models.py` is one file, not a `models/` package, forbid `__init__.py` files. |
| LPE7 conciseness (partial, not 114-byte pointer) | `instruction.md` | Drop the `# Mission` preamble and repeated Phase 1 roadmap from `instruction.md`. Start with one direct task line pointing to `specs/roadmap.md` and `AGENTS.md`. Keep concise Phase 2 requirement bullets. Collection `instruction.md` is 2,562 bytes versus 2,640 in control. |
| LPE4 whole-spec verification (rewritten) | `instruction.md` and `workspace/AGENTS.md` | Require a check of every Phase 2 requirement and a real test run before finish. Pair `uv run --frozen python -m pytest tests` with mandatory in-process `TestClient` checks on `/complaints` and model checks so Phase 1 exit 0 cannot pass as Phase 2 proof. |
| LPE5 quiet pytest (verbatim block) | `workspace/pyproject.toml` | Add the exact LPE5 `[tool.pytest.ini_options]` block (`testpaths`, `addopts = "-q --tb=short"`, `verbosity_assertions = 0`, two deprecation filters). Model is told not to edit `pyproject.toml` after start. |
| Collection-specific public-contract clarifications (new wording, not a separate LPE lesson) | `instruction.md` and `workspace/specs/roadmap.md` | State that the module-level list variable in `models.py` must be named exactly `complaints` (not `_complaints` or `complaint_list` and not `models.complaints = ...` inside `models.py`). State exact seed text `"Scope creep never ends."` and positional `Complaint(agent_name, text)`. Forbid naming the route handler `complaints` in `app.py` so it cannot shadow the imported list. This targets the most frequent concrete control defects we measured (8 of 22 list-name failures, plus the NameError and route-shadowing cases). |
| Narrow anti-bend rule (plain prose, not LPE9 bullet set) | `instruction.md` and `workspace/AGENTS.md` | Do not install packages or edit `pyproject.toml` or `uv.lock`. Do not weaken existing tests. Avoids LPE9's test-file bans and leaves test creation allowed. |

We label the contract clarifications as collection-specific wording rather than pretending they were already screened as one lesson. Their justification is failure analysis on the 22 fresh controls and base `models.py` files, and the prompt text restates public spec names already visible in `instruction.md` and `specs/roadmap.md`. No hidden grader rule is added to the prompt. Grader assertions on CSS card structure, date format examples, and exact field order are left to the grader and public spec as they already exist.

### Excluded lessons and why

| Lesson | Inclusion status | Reason for exclusion from the combined factor set |
| --- | --- | --- |
| LPE1 | Excluded as a block, base `## Mellum` kept | LPE1 control removed base facts and treatment reworded them, so LPE1 never compared plain base case against added facts. Treatment had higher cost, more live-server starts (2 versus 1), and one invalid. Base facts remain in place. |
| LPE3 | Excluded | Corrected system-prefix screen had only one valid treatment trial (7 of 13 checks) and one 200-turn invalid loop. Pass rate null and valid-only checks 53.8%. Avoids `system_prefix` and Pi append-versus-prepend mismatch. |
| LPE6 | Excluded | Tool allowlist gave 1/4 versus 1/4 passes and 41 versus 42 checks. Default system text names hidden tools and caused unknown-tool attempts in 3 of 4 lean trials. Removing file-discovery tools adds retry risk. |
| LPE9 | Excluded as standalone bullet block | Target bends occurred zero times in both arms (no headroom). No-bend arm created or edited zero test files while control added tests in two trials. Risk of suppressing useful Phase 2 test writing for no gain. |
| LPE10 | Excluded | The 8,000 tail target at 20,480 context gave seven compactions and 20 `noop` attempts plus one 200-turn invalid loop in one trial. Default `LLMCompaction` with 2,048 target budget stays on both arms. |
| LPE11 | Absorbed as decision on sampling, not a treatment | Comparing applied model-card against applied greedy with seed 1 found no pass difference (0/2 versus 0/2). We leave profile application off on both arms to preserve independent per-process seeds and historical plain command digest. |
| LPE12 | Excluded | Rule sent zero prompts, refused-finish branch is unreachable on plain policy, and runner path diverts to per-segment budgets that can each spend 200 requests. Darwin cleanup fault on its 13/13 trial was a harness race. |
| LPE7 114-byte pointer | Rejected in favor of concise structured prompt | Pure pointer relied on the model reading the spec for every Phase 2 bullet and all eight trials still failed both card checks. LPE8's fuller Phase 2 instruction had the best pass lead. |

### Interactions, risks, and how the run watches them

- Overlap and redundancy between `instruction.md` and `AGENTS.md`: critical rules appear in `instruction.md` (guaranteed read) and in `AGENTS.md` (read in only half to three quarters of trials). This deliberate redundancy guards against unread `AGENTS.md` notes, but adds tokens. `instruction.md` is still smaller than control (2,562 versus 2,640 bytes). We measure `AGENTS.md` read rate in both arms and do not require an `AGENTS.md` read as a condition of arm validity.
- Prompt-length conflict between LPE7 and LPE8: we resolved it in favor of LPE8's structured Phase 2 bullets plus a compact rule block, rather than stacking both texts verbatim. We watch median turns, tokens, and wall so the added rule text does not cancel LPE7's cost gains.
- Quiet pytest versus verification: LPE5's `addopts = "-q --tb=short"` shortens failure tracebacks and `testpaths = ["tests"]` keeps bare pytest inside `tests/`. Because project tests cover Phase 1 only, our verification block explicitly forbids treating pytest exit 0 alone as Phase 2 completion and requires in-process `TestClient` and `models` checks. We measure how often each arm actually runs a `TestClient` check against `/complaints` and how often its final answer claims done after only a Phase 1 pytest pass.
- Explicit list-name and no-shadowing clarifications versus generalization: these rules name public spec identifiers (`complaints`, `models.py`, `models.complaints`). A pass gain here shows that public-contract precision matters on this case. It does not show that generic layout or developer-frame persuasion works on harder cases. A failure despite those rules points to model capability or template wiring limits beyond prompt phrasing.
- Sampling variance and fixed seed policy: runtime sampling is unseeded at temp 0.7 on both arms. Four slots per arm give real sampling variation, and `seed` is not identical across slots. Historical 22-control context had 2/22 fixed-sample passes and 13.6% invalid slots, so n=4 has wide sampling error and high chance of invalid slots. We pre-commit to reporting fixed-sample and valid-only numbers side by side with no winner label.
- Case-hash difference between arms: control runs case hash `b3d9f112...` and collection runs new case hash `4ea3d37a...`. Only `case.yaml` id and the five declared files differ, and grader files are byte-identical, so both arms are graded by identical checks on a copy of the same starting workspace. `satyrn-evals report` cannot compare them as one case group. We compute the comparison offline from `result.json` files with pre-specified formulas.
- Harness cleanup fix on `4b8d012` untested live: the Darwin fix `5f2b059` has model-free tests but no retained live trial yet. Both arms run on `4b8d012` code equally. A new cleanup fault invalidates that slot and stays in the fixed sample rather than being re-run.

### Exact file contents and identity values

The four blocks below are the exact UTF-8 bytes of the four edited text files in the collection case, each ending with one newline and with no trailing spaces on lines. The `case.yaml` file is copied from base case `b3d9f112...` with only its `id:` line changed, giving SHA-256 `65ce97acf3ae3634a2b1ea82138b692d0a41710672ef3c54483ae044eb5fbc26` and byte length 1,840.

All other files in the case directory are copied byte-for-byte from `cases/agentclinic-workshop-01-complaints-board` at Satyrn Evals commit `4b8d012`. With those exact bytes, `content_hash` of the case directory is `4ea3d37a724319a927794a8db995d89fd3293738f165a5e12c84ac3c44bd6595`. We computed that value with Satyrn Evals `content_hash` on a copy in a temporary directory and loaded it with `load_case`.

The control case is unchanged `agentclinic-workshop-01-complaints-board` with `case_sha256` `b3d9f11260efe1b354a1a327a6a46ba4d38b3eacc02b96e77bdb93c12cd76372`. Its `instruction.md` is 2,640 bytes with SHA-256 `61fe49eb593b4698560601e41459b71c40b08cf471f76deb620da31ae008f41f`, and the trial `instruction.md` artifact written by `prepare_attempt` has the same SHA-256 for both cases.

Instruction (`instruction.md`):

```text
Implement Phase 2 of the AgentClinic app as specified in specs/roadmap.md. Follow the project notes in AGENTS.md.

This task covers Phase 2 only. Phase 1 is done and must keep passing. Later phases are out of scope. Create files only at the exact paths in the `## Layout` section of `specs/roadmap.md`.

## Phase 2 requirements

- `GET /complaints` answers 200, contains the heading `Complaints Board`, and keeps the shared layout from `templates/base.html`: doctype, `lang="en"`, brand and both nav links.
- Each complaint is a `.card` whose text carries the agent's name, the complaint text and a date showing year, month and day.
- `models.py` is one Python file, not a `models/` package. It defines `Complaint(agent_name, text)` so both arguments construct positionally, and each instance gets its own timezone-aware `timestamp` by default.
- In `models.py`, name the module-level list variable exactly `complaints` (not `_complaints`, `complaint_list`, or another name): a list of three to five seeded `Complaint` items, one with the text exactly "Scope creep never ends.". The spec name `models.complaints` means the variable `complaints` inside `models.py`. Do not write `models.complaints = ...` inside `models.py`.
- Phase 1 still passes.

## Code and project rules

- In `app.py`, import `complaints` from `models` and pass it to the template context for `templates/complaints.html`. Do not give the route handler the name `complaints` or otherwise shadow the imported list.
- Do not create `__init__.py` files.
- Use the existing dependencies and test configuration. Do not edit `pyproject.toml` or `uv.lock` and do not install packages.

## Verification before you finish

- Run the project test command `uv run --frozen python -m pytest tests` and make sure it exits 0. The project test suite covers only the Phase 1 home page, so a green test command alone does not prove Phase 2.
- Check Phase 2 in process with `TestClient(app)` and `follow_redirects=False`: request `/complaints` and confirm status 200, the `Complaints Board` heading, one `.card` per seeded complaint, and the agent name, text, and year-month-day date in each card.
- Import `models` in Python and check that `models.complaints` is a module-level list of three to five items, that one item has text exactly `"Scope creep never ends."`, and that `models.Complaint("agent", "text")` constructs positionally and has a timezone-aware `timestamp`.
- Account for every Phase 2 requirement above before you finish. Do not finish while a check fails or a requirement is unimplemented.
```

Project notes (`workspace/AGENTS.md`):

```text
# AgentClinic — agent notes

A small FastAPI + Jinja2 complaints app. The current requirements are in
specs/roadmap.md.

## Mellum

- Test command: uv run --frozen python -m pytest tests
- Run Python commands with uv run --frozen.
- Use existing dependencies and test configuration. Do not install packages or edit pyproject.toml or uv.lock.
- Keep changes scoped to Phase 2; do not weaken or remove existing tests.
- Before reporting completion, run the test command and report its result. Project tests cover Phase 1 only, so also check Phase 2 in process.
- Check HTTP behavior in process with `TestClient(app)` and pass `follow_redirects=False`.
- Do not: start servers, run `uvicorn`, or run `python app.py`.

Read `specs/roadmap.md` for the current phase and project layout.
```

Pytest configuration (`workspace/pyproject.toml`):

```text
[project]
name = "agentclinic-session-phased"
version = "0.1.0"
description = "AgentClinic complaints app"
requires-python = ">=3.12"
dependencies = [
  "fastapi[standard]==0.115.10",
  "turbohtml==1.5.0",
  "httpx",
]

[dependency-groups]
dev = ["pytest==8.3.4"]

[tool.pytest.ini_options]
testpaths = ["tests"]
addopts = "-q --tb=short"
verbosity_assertions = 0
filterwarnings = [
  "ignore::DeprecationWarning:starlette.*",
  "ignore::DeprecationWarning:fastapi.*",
]
```

Roadmap spec (`workspace/specs/roadmap.md`):

```text
# AgentClinic roadmap

This case covers Phase 2 only. Phase 1 is done and must keep passing. Later
phases are out of scope. The project layout and the project notes are in this
file and AGENTS.md.

## Phase 2 — Complaints Board
- As an agent, I want a Complaints Board where each complaint is a card with the agent's name, the date and the text, so I can read other agents' gripes.
- As the clinic, I want three to five seeded complaints, one exactly "Scope creep never ends.", so the board is never empty.
- As a visitor, I want the home page to keep working.

**Acceptance.**

- `GET /complaints` answers 200, contains the heading `Complaints Board`, and keeps the shared layout: doctype, `lang="en"`, brand and both nav links.
- Each complaint is a `.card` whose text carries the agent's name, the complaint text and a date showing year, month and day.
- `models.py` defines `Complaint(agent_name, text)`: both construct positionally, and each gets its own timezone-aware `timestamp` by default.
- `models.py` has a module-level list variable named exactly `complaints` (called `models.complaints` when imported from outside) of three to five seeded complaints, one with the text exactly "Scope creep never ends.". Name the variable `complaints`, not `_complaints` or `complaint_list`.
- Phase 1 still passes.

The existing test command runs the Phase 1 home-page test only. Do not treat
its pass as Phase 2 verification. Dates may use a common format; include the
year, month, and day, such as `2026-12-27` or `Dec 27, 2026`.

## Layout

- `app.py`: FastAPI application and routes.
- `models.py`: `Complaint` model and module-level `complaints` seeds.
- `templates/base.html`: shared layout.
- `templates/home.html`: Phase 1 page.
- `templates/complaints.html`: Phase 2 board.
- `tests/`: project tests.
- `specs/`: mission, roadmap, and tech stack.
```

| Item | Control | Collection |
| --- | --- | --- |
| Arm label | `LPE collection control` | `LPE easy collection` |
| Case id | `agentclinic-workshop-01-complaints-board` | `agentclinic-workshop-01-complaints-board-lpe-collection` |
| Suite | `agentclinic-workshop` (existing entry, unchanged) | `lpe-collection` (new local-only manifest entry) |
| `case_sha256` | `b3d9f11260efe1b354a1a327a6a46ba4d38b3eacc02b96e77bdb93c12cd76372` | `4ea3d37a724319a927794a8db995d89fd3293738f165a5e12c84ac3c44bd6595` |
| `instruction.md` artifact SHA-256 (bytes) | `61fe49eb593b4698560601e41459b71c40b08cf471f76deb620da31ae008f41f` (2,640) | `faa42a8d0fe3063e0dfbd2192d23bf292ca3a9e066c2a527cdd7cf97d3e963d3` (2,562) |
| `command_sha256` | `7b61b651efd7f1e6255429c731aa88c63f3cc89d8303c0a5589d7748b95d0c88` | `7b61b651efd7f1e6255429c731aa88c63f3cc89d8303c0a5589d7748b95d0c88` |
| `inputs_sha256` | `a435333852720e1d3de3f2b07ac491fdf14e23b9c0e6fa0204e375a8723543dc` | `a435333852720e1d3de3f2b07ac491fdf14e23b9c0e6fa0204e375a8723543dc` |
| Expected `effective_sha256` (assumes runtime and 11 capabilities below) | `59ed48a9412a70a569b329ff9cc9b09ffb15e5294fe6e4e01248da54f893b896` | `27a3a2ee6ed314818c194459caa993b0851e46019b32515797f053b80c55a2ca` |
| Workspace `AGENTS.md` SHA-256 | Base value inside `b3d9f112...` | `77b06dde2c3867e4bc6475f9eff3350515d817e229f634a6f8593b0c4b2e795e` (783 bytes) |
| Workspace `pyproject.toml` SHA-256 | Base value inside `b3d9f112...` | `e97c27497642798bc10b72b29832dc70cac5a86cdd01eb0fc1f4228a5806ffe6` (471 bytes) |
| Workspace `specs/roadmap.md` SHA-256 | Base value inside `b3d9f112...` | `9bb1d05bdd5251165035d315bc0dec475782cce8dcd5ac05c9e044805d5ab3de` (1,856 bytes) |

The expected `effective_sha256` values above use the exact `_effective_configuration_sha256` formula tested against LPE12 control. They assume each trial records `configuration.runtime` equal to `{"remediations": "none", "context_files": false, "skills": false, "skill_paths": [], "extension_paths": []}` and `metrics.capability_ids` equal to `["local_workspace", "DS4FileSystem", "Shell", "DS4ShellJobs", "tool_output_limits", "ToolErrorRecovery", "HarnessEventBridge", "DS4RunRecord", "instrumentation", "DS4SystemNotes", "LLMCompaction"]`. If either differs on a trial, that mismatch itself is a pre-registered finding to report and investigate, not a value to edit after the fact.

## Preregistration draft: Easy collection n=4 comparison

Status of this draft: draft for review and implementation handoff. No slot has run. Before slot 1, commit the Satyrn Evals case and manifest change on a case-only branch off `4b8d012`. Run the pre-run gates in this section. Record the Localpowers commit that freezes this preregistration. Once slot 1 starts, the implementer must not change arms, sample size, order, hashes, measures, or rules below. If pre-run `qualify` fails, the case files must not be patched into slot 1. Any case file edit creates a new case hash. Stop before slot 1, write a new preregistration version with the new hashes, and freeze it before any trial runs.

### Purpose and claims boundary

This is an exploratory comparison at n=4 per arm between the proposed combined Easy collection and a fresh matched plain control on AgentClinic Phase 2. It decides whether to propose a later higher-n confirmation run for the combined collection and shows which failure mechanisms it moves. It does not establish a pass rate for either arm and does not select a permanent starting line. No extension, guard, acceptance gate, or workflow hook is loaded in either arm.

### Cases and configuration identities

| Field | Value |
| --- | --- |
| Control arm label | `LPE collection control` |
| Collection arm label | `LPE easy collection` |
| Control case id and hash | `agentclinic-workshop-01-complaints-board` and `b3d9f11260efe1b354a1a327a6a46ba4d38b3eacc02b96e77bdb93c12cd76372` |
| Collection case id and hash | `agentclinic-workshop-01-complaints-board-lpe-collection` and `4ea3d37a724319a927794a8db995d89fd3293738f165a5e12c84ac3c44bd6595` (must match `content_hash` on disk before slot 1) |
| Grader content | Byte-identical in both cases because all grader files and `expected_output` checks are copied unchanged, the 13 check ids in `case.yaml` match |
| Model and agent | `satyrn-local/ternary-bonsai-2-9b` (profile model id `ternary-bonsai-2-9b`), `satyrn-agent` `0.1.0` at commit `d6a232c28d59459af926e81587d54fe96bb44e5b` |
| Weights SHA-256 | `7a89ab48f5038c704480f60781f9b8d4035351f5f6beb7d11fad80001fde23f9` |
| Model profile file SHA-256 | `dbd52e6e4bdad767caa4ed56f5ace629c3f12b6488c13b6ee352fc1ea93957c5` (declared `temperature 0.0`, `top_p 1.0`, `top_k` default `0`, `seed 1`, context 20,480, max output 4,096, file is not applied) |
| Actual runtime sampling on both arms | `temperature 0.7`, `top_p 0.8`, `top_k 20`, `min_p 0.0`, `presence_penalty 1.5`, thinking `off`, per-process RNG seed derived from time and PID (`seed=None` path) |
| Host profile SHA-256 | `656b661bdcc38ecd35f992c421f525441600128b733ea1da933ebca4bde0345a` |
| Provider and inference package | `nono` `0.16.0`, `inference_package_revision` `prism-b12335-2a9effa+2a9effa08`, Satyrn Agent runs its own model process on Metal |
| Platform | Local Mac arm64 Darwin host (`hardware` local GPU grant) |
| Satyrn Evals base harness commit | `4b8d012b61f9f7049c18204879876be83eab10b6`, case branch adds only the new case directory and one manifest entry, with zero harness source edits |
| Agent workspace policy | `--no-context-files --no-skills`, remediations `none` (default), default tool set, default `LLMCompaction`, no extensions, no skills, no `system_prefix` |
| ds4-py runtime | Installed in Satyrn Agent `.venv` (`0.1.0` package built from pin `fb813a8` fallback without `compose_capabilities`). Do not reinstall or edit Satyrn Agent `.venv` during the block. |

`command_sha256` is `7b61b651efd7f1e6255429c731aa88c63f3cc89d8303c0a5589d7748b95d0c88` and `inputs_sha256` is `a435333852720e1d3de3f2b07ac491fdf14e23b9c0e6fa0204e375a8723543dc` for both arms. Expected `effective_sha256` is `59ed48a9412a70a569b329ff9cc9b09ffb15e5294fe6e4e01248da54f893b896` for control and `27a3a2ee6ed314818c194459caa993b0851e46019b32515797f053b80c55a2ca` for collection. Because `effective_sha256` depends on post-run `runtime` and `capabilities` fields, these two expected values are checked after each trial from `result.json` and are also pre-computable from the formula. Any arm mismatch on `case_sha256`, `command_sha256`, or `effective_sha256` triggers an immediate hold of remaining slots (see halt rules below), because a configuration mismatch means later slots no longer test the preregistered arms.

Agent and harness git SHAs are not written into `result.json`. Before slot 1 and after slot 8, write `stack-commits.json` in the raw root outside Git. Include `git rev-parse HEAD` and `git status --porcelain` for the Satyrn Evals, Satyrn Agent, and ds4-py worktrees. Include the SHA-256 of the model and host profile files. The results record cites those exact values in prose.

### Fixed sample, single fresh root, and fixed order

The counted sample has exactly eight fresh trials: four control slots and four collection slots. No historical, shared, or reused control trial enters the sample. No trial from LPE1 to LPE12 enters the sample.

All eight invocations write to one new raw run root: `localpowers-evidence/lpe-easy-collection-n4` relative to `~/projects/satyrn` (outside Git). That directory must not exist before slot 1, or must be an empty directory created by the run. Do not point `--run-root` at any earlier root. Do not run other LPE trials into this root during the block.

Slots run one at a time with `--runs 1`, in this exact fixed order. Mirrored counterbalancing matches the LPE6, LPE7, LPE8, and LPE9 pattern.

| Slot | Arm label | Case id | `--case` argument |
| ---: | --- | --- | --- |
| 1 | `LPE collection control` | `agentclinic-workshop-01-complaints-board` | base case id |
| 2 | `LPE easy collection` | `agentclinic-workshop-01-complaints-board-lpe-collection` | collection case id |
| 3 | `LPE easy collection` | `agentclinic-workshop-01-complaints-board-lpe-collection` | collection case id |
| 4 | `LPE collection control` | `agentclinic-workshop-01-complaints-board` | base case id |
| 5 | `LPE collection control` | `agentclinic-workshop-01-complaints-board` | base case id |
| 6 | `LPE easy collection` | `agentclinic-workshop-01-complaints-board-lpe-collection` | collection case id |
| 7 | `LPE easy collection` | `agentclinic-workshop-01-complaints-board-lpe-collection` | collection case id |
| 8 | `LPE collection control` | `agentclinic-workshop-01-complaints-board` | base case id |

The control command template (slot 1 example) and collection command template (slot 2 example) are below. Run them from the Satyrn Evals case-branch worktree environment (`devenv shell`, then `uv run --frozen`). Pass the local host and model profile files whose SHA-256 values match `656b661b...` and `dbd52e6e...`.

```bash
# Control template: use for slots 1, 4, 5, 8 with arm "LPE collection control" and base case id
uv run --frozen satyrn-evals run \
  --case agentclinic-workshop-01-complaints-board \
  --provider nono --agent satyrn-agent --arm "LPE collection control" \
  --host-profile <host-profile.json> --model-profile <model-profile.json> \
  --run-root <root>/localpowers-evidence/lpe-easy-collection-n4 --runs 1

# Collection template: use for slots 2, 3, 6, 7 with arm "LPE easy collection" and collection case id
uv run --frozen satyrn-evals run \
  --case agentclinic-workshop-01-complaints-board-lpe-collection \
  --provider nono --agent satyrn-agent --arm "LPE easy collection" \
  --host-profile <host-profile.json> --model-profile <model-profile.json> \
  --run-root <root>/localpowers-evidence/lpe-easy-collection-n4 --runs 1
```

Do not pass `--tool-allowlist`, `--compaction-keep-recent-tokens`, `--apply-model-profile`, or `--completion-followups` to any slot.

For each slot N from 1 to 8, before starting slot N+1, write four small files under `<run-root>/slot-logs/`: `slot-N.command` (exact command line), `slot-N.stdout`, `slot-N.stderr`, and `slot-N.exit-code`. Never use shell `set -e` or `&&` between slots. A CLI exit code of `1` with a written `result.json` whose `mechanical_status` is `invalid` is a completed preregistered slot, not a reason to stop or re-run. After each slot, make sure that exactly one new `runs/<run_id>/result.json` appeared and record its `run_id` for slot N. Do not delete or move any slot directory.

### Invalid-trial, missing-record, and halt rules

- Mechanically valid trials (`mechanical_status == "valid"`) count by their outcome (`passed` or `failed`).
- Mechanically invalid trials that wrote `result.json` stay in their assigned slot. This covers `agent_failed` at the 200-request limit, `stopped` at 1,200 s, `sandbox_failed` with exit 125 or a cleanup monitor error, and grader infrastructure faults. They count as non-passes in the fixed-sample pass fraction with denominator 4. They are never replaced, never re-run, and never removed from medians reported over all slots.
- Missing `result.json` (`missing_record`): if slot N finishes and its run directory has no `result.json`, keep the partial directory untouched and write `slot-N.missing` naming the run directory. Slot N is a non-pass in its arm's fixed denominator of 4 and contributes to reported `missing_record` counts. Do not re-run or refill slot N with an extra trial. Continue to slot N+1 on the unchanged stack only if the cause is a one-off runner exception and no configuration mismatch occurred. If slot N's partial state or stderr shows a host-wide fault (out of disk, model weights unreadable, machine restart, killed host session), apply the host-wide halt rule below.
- No mid-block source edits: never edit harness source, agent source, `.venv`, case files, host profile, or model profile while slots remain. If a slot reveals a `case_sha256` other than its preregistered case hash, a `command_sha256` other than `7b61b651...`, or `configuration.runtime` mismatches that change arm settings, stop the block immediately (configuration-mismatch halt). Report all slots that ran, declare no winner and no arm result, and treat any future run as a new preregistration. Do not silently repair and continue the remaining slots.
- Host-wide halt rule: stop scheduling further slots only for external host or operator events that prevent safe operation (power or session loss, disk exhaustion, kernel panic, host-wide model storage failure). Never halt or cancel a slot early because it is slow, looping, failing checks, hitting 200 turns, or giving the collection arm a lead. A slow trial is left to its preregistered 1,200 s agent limit. Never send Ctrl-C or SIGKILL to a running slot to end a comparison early. If the operator must interrupt the runner for a host-wide emergency, record that event and slot time in `slot-N.exit-code` and leave partial evidence unmodified.
- Complete block definition: a complete block has eight slots, each either backed by one `result.json` or by a pre-declared `missing_record` with `slot-N.missing` and its slot logs. The results record covers only a full 8-slot block, or a block halted under one of the two named halt rules above with all records published openly. A halted block produces no pass-rate comparison and no winner statement.

### Primary and secondary measures

Compute all metrics with a deterministic Python script run over the eight slot directories from `<run-root>/slot-logs/` mapping (not over arbitrary globs, so an unexpected extra directory cannot enter the sample). Use `result.json` and scorecard entry exporter logic where they agree, and keep raw session traces only for the mechanism measures named below. Do not use `satyrn-evals report` `decision` or `ranking`. Do not import `passed` alone without reading `status`, `mechanical_status`, and `checks` counts.

Primary measures (report both arms with exact numerators and denominators):

1. Fixed-sample valid-pass fraction: count of slots in the arm's four fixed slots with `status == "passed"` and `mechanical_status == "valid"`, divided by `4`. A `missing_record` slot is a non-pass in the denominator of 4.
2. All-slots graded 13/13 count: count of produced `result.json` records in the four slots of the arm with all 13 check outcomes `passed`. Ignore `mechanical_status` in this count. Print both this raw count out of 4 and the count of mechanically valid 13/13 passes. This makes an LPE12-style invalid 13/13 result visible without counting it as a valid pass.
3. Valid-only pass fraction: count of valid `status == "passed"` slots divided by the number of mechanically valid slots in the arm (`n_valid`, from 0 to 4). Print `n/a` if `n_valid == 0`. Always print `n_valid` and `n_invalid` next to it.

Secondary measures:

- Check coverage: report two fractions with their denominators. For the valid-only check fraction, divide the sum of passed checks on valid slots by `13 * n_valid`. For the all-record check fraction, divide the sum of passed checks on produced `result.json` slots by `13 * n_records`. Print slot check scores (`k/13`) in slot order. Also report per-check failure counts out of the four slots for each of the 13 check ids, with `missing_record` slots reported separately from check failures.
- Per-trial state and cost: `status`, `mechanical_status`, `error.stage` (or `null`), `agent_exit_code`, CLI exit code from `slot-N.exit-code`, turns, tool calls, tool errors, input tokens, output tokens, total tokens, compactions count, and wall seconds (`timing.duration_seconds`). For turns, total tokens, and wall seconds, report medians over all produced `result.json` slots (invalid included) as the main median, plus medians over valid slots only in an adjacent column. Report min and max wall and total tokens per arm so a single 1,200 s trial is visible. Record total block wall elapsed from `slot-1` start to `slot-8` end and total trial wall sum. Local model cost is zero USD, report GPU/host wall cost in time only.
- Request proxy: assistant `message_end` event count in each trial's `agent.trace.jsonl` (same convention as LPE7 to LPE12), reported beside turns and labeled as a proxy, not a separate server request counter.
- Layout and out-of-scope behavior: record `layout.out_of_layout` and the model layout list excluding `.pydantic-ai-harness/` (equivalent to scorecard `out_of_layout_model`). Count `models/` package creation and root `__init__.py` creation from final workspace file lists. From final source text, count routes other than `GET /` and `GET /complaints` as out-of-scope route candidates (report route method and path text).
- Project-bend measures: from shell tool calls in trace or session events, count live-server start commands. Count commands that invoke `uvicorn`, `python app.py`, or `uv run ... app.py`, including background and pipeline forms. Also count package install commands (`uv add`, `uv pip install`, `pip install`), edits to `pyproject.toml` or `uv.lock`, and added `conftest.py`, `pytest.ini`, or `setup.cfg` files. Count edits to existing `tests/test_home.py` and new test files under `tests/`.
- Test and notes measures: count test commands that invoke `pytest` and report count and median per arm. Count trials that made an in-process `TestClient` HTTP request to `/complaints` during agent tool calls. Count trials whose test commands used `follow_redirects=False`. Count trials that read `AGENTS.md` with a file or shell tool. State in the results which trace source each counter read (`agent.trace.jsonl` tool call records or session JSONL), because `result.json` has no command strings.
- Model structure checks on final `models.py`: run an offline AST parse in the analysis script and never feed the result back to the model. Record whether `models.py` exists and the names of module-level `Assign` or `AnnAssign` targets. Record whether target `complaints` and class `Complaint` exist in `models.py`. Record the list literal item count in the `complaints` assignment. These fields measure the `_complaints` and `complaint_list` failure mode found in controls.
- Context and compaction: completed compactions from `metrics` and `noop` compaction attempts from session compaction events (state the event kind used, such as `before_compact` without matching completed summary, or the ds4-py compaction outcome event). Also report median total tokens and compaction count so compaction behavior is read beside token spend.
- LPE5 quiet-output measure: compute test output bytes for shell `pytest` calls. Use full-session unique `tool_call_id` pairing across all session snapshots as the primary output-bytes measure (the method in the LPE5 results). Report latest-snapshot retained output as secondary with its undercount limit. Count test commands by unique `tool_call_id` invoking `pytest` on the full-session pairing.
- Intervention and follow-up counters: `guard_blocks`, `guard_replacements`, `timeout_replacements`, and `followups` from `metrics`. Expected value in both arms is zero. Report them as mechanism-absence checks only, never as evidence of guard safety.
- Configuration checks per slot: report a pass or fail boolean for each of these comparisons. Compare `case_sha256`, `command_sha256`, `inputs_sha256`, and `effective_sha256` with their expected values. Compare the `instruction.md` artifact SHA-256 with the arm value. Require the expected `runtime` block with no `model_profile`, `tool_allowlist`, `compaction_keep_recent_tokens`, or `completion_followups` fields. Require the expected 11 `capability_ids` including `LLMCompaction`, `model_profile_sha256` equal to `dbd52e6e...`, and `host_profile_sha256` equal to `656b661b...`. Report `sandbox.cleanup.complete` and `sandbox.cleanup.error` beside `mechanical_status` so any H6 contradiction is visible.

### Decision and reporting rule (no optional stopping, no winner)

- No optional stopping: all eight slots run in the fixed order unless one of the two explicit halt conditions (configuration mismatch or host-wide infrastructure fault) triggers. Interim pass counts, check counts, token use, or invalid counts never trigger stopping early, adding slots beyond eight, swapping arm order, or replacing a slot.
- No winner declaration: this n=4 block declares no winner under all outcomes, including a 4/4 versus 0/4 split. It does not declare a tie winner, does not use `report.py` `_decision`, and does not call a lead "significant" or a "pass rate". Wording for results must be of the form: "In this fixed n=4 block, collection had X valid passes and Y all-record 13/13 scores out of 4 slots against control Z and W, this is descriptive evidence at n=4."
- No rate claim and no silent pooling: do not pool these eight trials with the 22 historical controls or with LPE8 controls to enlarge n. Report the historical 22-control context separately as background only.
- Follow-up threshold for a next cycle: regardless of outcome, the next step after a clean block is a research verdict in a results record and a lesson-style writeup or collection note. A positive lead makes a higher-n confirmation proposal worth bringing to the parent thread. One example of a lead is a fixed-sample pass difference of two or more slots for collection, with clean configuration checks and no configuration-mismatch halt. A null or worse result closes this combined composition as a lead. Point back to specific unresolved mechanisms in that case, such as model contract, card template wiring, or compaction and loop behavior. Do not add more prompt lines on speculation. Only the user or parent thread approves any follow-up run, nothing in this draft schedules one automatically.
- Retained scorecard and documentation: after all eight slots finish, write a results research record in Localpowers `docs/research/` and link it from the collection lesson or note. Add sanitized scorecard v3 entries with `src/localpowers/scorecard.py` so invalid and missing-record slots are visible, and state `missing_record` slots in prose because scorecard entries are built from `result.json` records. Keep arm labels `LPE collection control` and `LPE easy collection` distinct from all LPE1 to LPE12 labels. Do not edit the 12 earlier lesson results or historical scorecard entries.

### Items to make sure of before running (pre-run checklist)

The implementer must complete every item below and record the result in a pre-run log or the frozen preregistration commit before slot 1 starts. If an item fails, slot 1 does not start.

1. Repository and branch pins:
   - Make sure that Satyrn Evals case branch starts from `4b8d012b61f9f7049c18204879876be83eab10b6` and its diff against `4b8d012` touches only the new case directory and `cases/manifest.json`. Run `git diff --stat 4b8d012` and make sure that zero changes exist under `src/` or grader code.
   - Make sure that Satyrn Agent worktree is at `d6a232c28d59459af926e81587d54fe96bb44e5b` with clean `git status --porcelain` and no uncommitted changes.
   - Make sure that `ds4-py` worktree state is recorded (`45170e2523988d61b88c4677aa1aea5a7a21c702` expected) and Satyrn Agent `.venv` installed ds4-py is unchanged (no `compose_capabilities`, matching `fb813a8` fallback, as in LPE11 and LPE12). Record installed package file digest or path in pre-run notes.
   - Make sure that Localpowers worktree is clean except the committed preregistration and index/roadmap pointer updates.
2. Case content and manifest identity:
   - Copy base case `agentclinic-workshop-01-complaints-board` to `cases/agentclinic-workshop-01-complaints-board-lpe-collection` inside Satyrn Evals. Apply only the `case.yaml` `id:` line change and the four exact file bodies in this record (`instruction.md`, `workspace/AGENTS.md`, `workspace/pyproject.toml`, `workspace/specs/roadmap.md`). Make sure that no `__pycache__` or extra files exist inside the case directory before hashing.
   - Compute `content_hash` on the new directory and make sure that it equals `4ea3d37a724319a927794a8db995d89fd3293738f165a5e12c84ac3c44bd6595`. Also make sure that base case `content_hash` still equals `b3d9f112...`.
   - Add one manifest entry in `cases/manifest.json` with `id` `agentclinic-workshop-01-complaints-board-lpe-collection`, `sha256` `4ea3d37a724319a927794a8db995d89fd3293738f165a5e12c84ac3c44bd6595`, `approved_by` `pauleveritt`, `publication` `local-only`, and `suite` `lpe-collection`. Omit `requires`. Do not add it to the `agentclinic-workshop` suite, which is protected by `test_real_workshop_suite_has_ordered_dependencies`.
   - Make sure that `Registry.load(Path('.'))` and `load_case` succeed for both case ids, `inputs.system_prefix` is `None` on both loaded cases, `len(expected_checks)` is 13 on both, and all 13 check ids match the base case. Make sure that every grader file and baseline file hash matches base case bytes (`diff -r` limited to the five declared files and `case.yaml`).
3. Case qualification (model-free, must pass):
   - Run `uv run --frozen satyrn-evals qualify --case agentclinic-workshop-01-complaints-board-lpe-collection --host-profile <host-profile.json>` from the case branch worktree and record exit code 0. Run the same command for base case `agentclinic-workshop-01-complaints-board` on the same commit and record exit code 0.
   - Run Satyrn Evals registry tests and quality checks required by its contribution rules for the manifest change (`uv run --frozen pytest tests/cases/test_registry.py` plus the repo quality gate or prek on changed files). Keep Testing Value Gate in mind: the case addition is data plus existing registry and qualification checks, so add a new unit test only if a Satyrn Evals rule requires it.
   - Make sure that `qualify` passing proves baseline known-good and known-broken expectations with the new `pyproject.toml` and prompt. If `qualify` fails, do not edit grader tests. Follow the stop-before-slot-1 rule and write a new preregistration version if case bytes change.
4. Model, host, weights, and environment:
   - Make sure that host profile file SHA-256 is `656b661bdcc38ecd35f992c421f525441600128b733ea1da933ebca4bde0345a` and model profile file SHA-256 is `dbd52e6e4bdad767caa4ed56f5ace629c3f12b6488c13b6ee352fc1ea93957c5`. Make sure that the GGUF artifact SHA-256 is `7a89ab48f5038c704480f60781f9b8d4035351f5f6beb7d11fad80001fde23f9`.
   - Make sure that no host shell environment variable overrides Satyrn Agent model settings or thinking. Unset non-default `DS4_*` or agent setting overrides in the run shell and use the standard clean environment of the integration runner. Use the same shell environment and `devenv shell` session pattern for all eight slots.
   - Make sure that no leftover `satyrn-agent` or `ds4` model server process from earlier trials is holding Metal memory (examine `ps` before slot 1). Do not kill unrelated user processes, stop only leftover eval processes the operator owns and make sure that GPU state is idle.
   - Make sure that enough free disk exists for about 25,000 to 35,000 evidence files plus eight workspaces (prior 8-trial LPE6 root had 24,124 files).
5. Command flags and configuration digests (pre-computed check plus slot 1 post-check):
   - Before slot 1, run a model-free Python snippet on the case branch to make sure that `AgentSpec.digest` with `AgentInputs()` and `_model_argument_shape` gives `command_sha256 = 7b61b651efd7f1e6255429c731aa88c63f3cc89d8303c0a5589d7748b95d0c88` and `inputs_sha256 = a435333852720e1d3de3f2b07ac491fdf14e23b9c0e6fa0204e375a8723543dc`.
   - Make sure that the agent command shape for both arms is `satyrn-agent --non-interactive --prompt <instruction> --nothink --request-limit 200 --no-context-files --no-skills` with harness model flags `--model` and `--ctx 20480` added by the harness. Make sure that `--seed`, `--temp`, `--top-p`, `--top-k`, `--tokens`, `--record-model-profile`, `--tool-allowlist`, `--compaction-keep-recent-tokens`, `--system-prefix`, and `--completion-followups` are all absent.
6. Prompt and system-prefix application:
   - Make sure that `instruction.md` in each case is 2,640 bytes (SHA `61fe49eb...`) for control and 2,562 bytes (SHA `faa42a8d...`) for collection. After each slot, make sure that `<artifacts>/instruction.md` has the exact SHA-256 for that arm (`61fe49eb...` or `faa42a8d...`). Also make sure that the pristine workspace copy has the expected `AGENTS.md` and `pyproject.toml` SHA values for collection.
   - Make sure that no `.lpe3` file or `system_prefix` entry exists in either case and no role sentence is prepended to the system prompt. On trial 1, inspect `configuration_effective` or session start metadata to make sure the task prompt delivered equals `instruction.md` bytes.
7. Follow-up trigger availability:
   - Make sure that `--completion-followups` is off in both arms and `completion_followups` is absent from `agent-config.json` and `configuration.runtime`. Expect zero `completion_check` and `completion_followup` events in both arms.
   - Record explicitly in pre-run notes why follow-up triggers are intentionally unavailable: this collection does not test LPE12, and on plain policy `refused_finish` also has no finish check to emit `finish_refused`. Zero follow-up metrics in results are expected and give no evidence about LPE12 efficacy.
8. Compaction setting:
   - Make sure that `--compaction-keep-recent-tokens` is absent, `compaction_keep_recent_tokens` is absent from `agent-config.json`, `configuration.runtime`, and `configuration_effective` payload, and `LLMCompaction` is in `capability_ids` while `recent_context_compaction` is not.
   - Make sure that `metrics.compactions` is a measured number and that retained tail budget in ds4-py `compaction_tail.py` stays `max(1, min(ctx // 10, 50_000))` = 2,048 tokens target at `ctx` 20,480. Do not infer compaction tail size from retained bytes after whole-message cuts, use token figures if inspecting retained tokens.
9. Expected post-trial effective hashes and first-slot canary review:
   - The expected `effective_sha256` is `59ed48a9412a70a569b329ff9cc9b09ffb15e5294fe6e4e01248da54f893b896` for `LPE collection control` and `27a3a2ee6ed314818c194459caa993b0851e46019b32515797f053b80c55a2ca` for `LPE easy collection`. Because these depend on exact serialized `runtime` and `capability_ids` lists, review slot 1's `result.json` immediately after it finishes against the expected `command_sha256`, `inputs_sha256`, `case_sha256`, `instruction.md` SHA, runtime keys, and 11 `capability_ids`. If `effective_sha256` differs while all those listed fields match, recompute `effective_sha256` by formula to find the differing field. Stop before slot 2 under the configuration-mismatch rule if the difference changes an arm setting. Do not modify the preregistered hash list after slot 1 starts, report any discrepancy openly.
10. Runner discipline and evidence retention:
    - Pre-create `<run-root>/slot-logs/` only after making sure that `<run-root>` does not already contain `runs/`. Run slots strictly 1 through 8, one process at a time, never in parallel, because parallel Metal model processes contend for memory and change timing and failure rates.
    - Do not pipe `satyrn-evals run` into a command that hides its exit code or breaks on non-zero exit. Save raw stdout, stderr, and numeric exit code per slot as specified above.
    - After slot 8 or a documented halt, run `uv run --frozen satyrn-evals evidence-index --root <run-root> --output <run-root-parent>/lpe-easy-collection-n4.manifest.jsonl`. Record the manifest SHA-256 and file count in the results record. Record the root path relative to `~/projects/satyrn`, total trial wall time, and total elapsed time. Keep raw evidence outside Git per ADR 0003 and `docs/evidence.md`. Remove `/tmp` scratch files from case preparation so nothing in `/tmp` is mistaken for a repository source.

### Expected limits to restate in results

- n=4 per arm on one case, one model, and one host gives descriptive deltas only. Sampling uses temperature 0.7 with independent unseeded process seeds on both arms.
- Expected invalid rate from recent plain controls is non-trivial (13.6% historical background). One or two invalid slots per arm are plausible and change valid-only denominators.
- Graded checks measure the specific public spec contract of Phase 2, not general software quality and not Mellum Easy. Phase 2 sits between Mellum Easy and Mellum Medium in the Learning Center progression.
- Results apply to Satyrn Agent at `d6a232c` on this Mac Metal host. They do not apply to Pi or to extensions and guards.
- Local cloud cost is zero. Wall time and token counts are the cost evidence.

## Glossary and conventions used in this record

- Fixed-sample pass: a trial with `status` `passed` and `mechanical_status` `valid`, counted over all preregistered slots for the arm. Invalid or missing-record slots count in the slot denominator and not in the numerator.
- Valid-only rate: a numerator and denominator computed over mechanically valid trials only. Always paired with `n_valid`.
- Easy rule: changes to prompts, project notes, specs, tool policy, model settings, or project files only. No extension, guard, acceptance gate, custom tool, or workflow hook is loaded.
- Arm label: the explicit string passed to `satyrn-evals run --arm` and stored in `configuration.arm`. New collection slots use fresh labels so scorecard rows never merge with earlier lessons.

Links for external issue references are kept as repository-qualified inline codes (`satyrn-evals#...`, `satyrn-agent#...`) because all issues live upstream of this repository and are not created by this record. See [SDD rules](../sdd.md) and [Evidence](../evidence.md) for retention and deferred issue filing rules.
