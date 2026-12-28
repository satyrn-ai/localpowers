# Localpowers roadmap

This file is the proposed development plan for Localpowers. It groups related
work into candidate feature cycles. A cycle needs its own issue, design record,
plan when needed, and review before implementation. The order below is a
proposal. Change it when evidence requires a change.

The roadmap becomes a GitHub Milestones plan after the repository has a remote.
Until then, this file is the single roadmap record.

## Goals

- Capture the prior art from Mellum Worker, AI Dev Workshop, AgentClinic, and
  the Tinypowers tickets.
- Build a trusted baseline for small models with no help.
- Follow the Mellum escalation path.
- Test or disprove the persuasion thesis.
- Test deterministic Pi extensions, Pax extensions, Pydantic AI Harness
  workflows, and ds4 low-level controls.
- Keep Superpowers artifact formats and workflow so Localpowers can replace
  Superpowers later.
- Drive Satyrn Evals development from the gaps found in this work.

## Proposed cycles

| Cycle | Proposed work | Exit evidence | Status |
| --- | --- | --- | --- |
| LP.0 Bootstrap and kickoff | Create the repository, Satyrn development setup, Zensical site and theme, SDD records, `KICKOFF.md`, `PATHS.md`, and this roadmap. | Strict site build and the quality gate pass. The initial commit exists. | complete |
| LP.1 Harvest inventory | Build a source inventory and port map for `mellum-worker`, AI Dev Workshop, AgentClinic, Superpowers, Pydantic AI, and the Tinypowers tickets. Record license, permission, paths, and raw-evidence handling. | Harvest records in `docs/research/` with source hashes and a port map. No raw evidence in Git. | complete |
| LP.2 Satyrn Evals gap closure | Turn the kickoff gap analysis into small Satyrn Evals issues and plans. Cover trusted isolation, Pax agent support, arm selection, extension and skill configuration, trace metadata, JSONL conversion, suite metadata, and host gates. | Satyrn Evals issues link to a Localpowers gap record. The first gap cycle has a reviewed pull request. | complete; follow-ups tracked |
| LP.3 Trusted baseline | Run a preregistered baseline of the selected small model with no help on the selected suites. Record failures, costs, and timing. Define the escalation arms before the deciding run. | A preregistered research record and retained trial evidence. The baseline is reproducible from a clean checkout. | complete |
| LP.3b Phase 2 benchmark qualification and starting line | Repair and qualify the Phase 2 Complaints Board case, define configuration identities, and establish the starting line for remediation experiments. | A qualified Phase 2 case hash, fixed grader regression fixtures, explicit A0 v2/A1 v2 identities, and a fresh n=2 exploratory preregistration and block. | complete |
| LP.4 Deterministic Pi extensions | Port and clean up the AI Dev Workshop extension behavior from `phase-4-run`. Recreate the tests with scripted and live checks. Compare against the baseline. | One or more reviewed extension cycles with scripted-model tests and a measured comparison. | held: Satyrn Agent work comes first |
| LP.5a Declared agent inputs and capability loading | Let cases declare explicit extensions and skills; make Satyrn Agent context and skill policy explicit; add project capability loading. | Satyrn Evals and Satyrn Agent branches with model-free tests, ADR, guide, and strict site build. | complete |
| LP.5b Effective configuration and intervention evidence | Record explicit arm/configuration identity, effective agent arguments, input hashes, guard blocks, timeout replacements, and capability registration. | Records separate configurations and show which interventions fired; scorecard groups by arm and case hash. | complete |
| LP.5c Acceptance verification and completion enforcement | Test authoritative verification and completion requirements, including Harness `RequireVerification` and `Goal`, with case and arm separation. | A preregistered acceptance experiment with failure, quality, and budget results. | complete: [spec](docs/specs/2026-12-28-lp5c-acceptance-verification-design.md), [plan](docs/plans/archive/2026-12-28-lp5c-acceptance-verification.md), [preregistration](docs/research/2026-12-28-lp5c-acceptance-verification-preregistration.md), [results](docs/research/2026-12-28-lp5c-acceptance-verification-results.md), [user guide](docs/acceptance-verification.md) |
| LP.5d Loop recovery and budget management | Evaluate `DetectLoops`, `ToolBudgets`, `WrapUpAtLimits`, `ClearToolResults`, and compaction tuning for invalid runs and budget spread. | Reviewed experiments with a measured verdict for each mechanism. | candidate |
| LP.5e Pax workflows, task decomposition, and repair ratchet | Evaluate Pax `coder`, sub-agents, task control, skills, repo context, session recall, and repair-ratchet workflows. | Reviewed workflow cycles with run records and a verdict for each experiment. | candidate |
| LP.5f Easy persuasion and configuration lessons | Measure Easy lessons that use only persuasion and project configuration; no extensions, guards, or workflow hooks. | One lesson writeup per trial or experiment, with measured deltas for LP.8b and LP.8c. | complete: 12 Easy screens and collection n=4 and n=8 blocks measured |
| LP.6 Low-level ds4 experiments | Evaluate the candidates in Tinypowers #43. Start with think-until-first-write and per-step decode policy. Decide if forced envelopes, rewind, and logit choices earn their cost. | A research verdict for each candidate, including a null result when the mechanism does not help. | deferred |
| LP.7 Superpowers compatibility | Keep the artifact formats and workflow of Superpowers. Document the differences and test compatibility against the local Superpowers checkout. | A compatibility map, reference workflows, and checks that use Superpowers-shaped plans and records. | continuing objective |
| LP.8a Learning center skeleton | Recreate the Small AI Learning Center structure in the Localpowers Zensical site: introduction, getting started with Satyrn Agent, glossary, pathologies, lessons, scoreboard, and evidence links. | Public navigation and the first Satyrn Agent getting-started page pass the strict site build. Published pages have no secrets, host paths, or private data. | complete |
| LP.8b Versioned scorecards and measured lessons | Generate sanitized, arm-aware scorecard and lesson pages from retained reports and research records; publish the Phase 2 case review and measured lessons. | Scorecard entries and grouping include arm, case hash, agent version, and host profile; lessons cite retained evidence. | current |
| LP.8c Challenge pages and progression | Add challenge cases and progress pages after the Satyrn Agent evidence format is stable. | Challenge pages and checks pass. Comparative claims use preregistered runs only. | next |

## Easy lesson writeups (no extensions)

The Easy group changes prompts, project notes, specs, project files, tool
policy, or model settings only. It does not load an extension, guard, or
acceptance gate. Each trial or experiment gets its own lesson writeup, in the
Mellum Worker lesson shape. The index is
[Lessons](docs/lessons/README.md); sources and measurements are in
[Easy persuasion and configuration harvest](docs/research/2026-12-27-easy-persuasion-configuration-harvest.md).

| Writeup | Change | Status |
| --- | --- | --- |
| [LPE1 Project facts and test command](docs/lessons/easy/lpe1-project-facts.md) | Short `AGENTS.md` facts block for test command, uv, no server, and no dependency changes. | measured exploratory screen; no winner |
| [LPE2 Name the layout](docs/lessons/easy/lpe2-name-layout.md) | Point the model to the spec layout and exact paths. | measured exploratory screen; no winner |
| [LPE3 Developer frame](docs/lessons/easy/lpe3-developer-frame.md) | Prepend the meticulous Python developer role to the system prompt prefix. | measured corrected system-prefix exploratory screen; no winner |
| [LPE4 Verify the whole spec](docs/lessons/easy/lpe4-verify-spec.md) | Require every spec requirement and a real test run before completion. | measured exploratory screen; no winner |
| [LPE5 Quiet pytest output](docs/lessons/easy/lpe5-quiet-pytest.md) | Configure pytest `testpaths`, `addopts = "-q --tb=short"`, `verbosity_assertions = 0`, and warning filters in `pyproject.toml`. | measured exploratory screen; no winner |
| [LPE6 Lean discovery and tools](docs/lessons/easy/lpe6-lean-discovery-tools.md) | Disable skills, context discovery, MCP, code mode, and tool search; expose simple file and shell tools. | measured exploratory screen; no winner |
| [LPE7 Short prompt from the spec](docs/lessons/easy/lpe7-short-prompt.md) | Use a short task line and spec pointer instead of repeating the roadmap in the instruction. | measured exploratory screen; no winner |
| [LPE8 Scope fence and in-process checks](docs/lessons/easy/lpe8-scope-in-process.md) | Current phase only; `TestClient`, `follow_redirects=False`, no live server. | measured exploratory screen; no winner |
| [LPE9 No-bend project facts](docs/lessons/easy/lpe9-no-bend.md) | Plain `Do not:` facts for dependencies, test config files, and weakened tests. | measured exploratory screen; no winner |
| [LPE10 Recent-context compaction](docs/lessons/easy/lpe10-recent-context.md) | Set the recent-context compaction window to 8,000 tokens and compare with the default. | measured exploratory screen; no winner |
| [LPE11 Model and sampling profile](docs/lessons/easy/lpe11-model-profile.md) | Declare and apply the model profile; compare model-card and greedy sampling with the same context, output limit, seed, and thinking level. | measured exploratory screen; no winner |
| [LPE12 Completion follow-up prompts](docs/lessons/easy/lpe12-completion-followups.md) | Capped `Continue.` after an empty reply or refused finish, plus one question skip. | measured exploratory screen; no winner |
| [LPE Easy collection](docs/lessons/easy/lpe-easy-collection.md) | Combined supported Easy prompt and project configuration changes against a fresh matched control at n=4 per arm, then an independent n=8 confirmation per arm. | measured n=4 exploratory block and n=8 confirmation; directions repeated |

Guards and gates stay in Medium and later. A guard is not credited unless its
`guard_blocks` count shows that it fired. The synthesis of all 12 screens and
the proposed combined Easy collection are in the
[Easy deep analysis](docs/research/2026-12-28-lpe-easy-deep-analysis.md). The
collection n=4 comparison is in the
[LPE Easy collection preregistration](docs/research/2026-12-28-lpe-easy-collection-preregistration.md)
and [results](docs/research/2026-12-28-lpe-easy-collection-results.md). The
n=8 confirmation is in the
[n=8 preregistration](docs/research/2026-12-28-lpe-easy-collection-n8-preregistration.md)
and [results](docs/research/2026-12-28-lpe-easy-collection-n8-results.md). The
n=4 block completed with collection 4/4 valid passes against control 0/4. The
n=8 block completed with collection 6/8 fixed-sample valid passes against
control 2/8 and repeated the pass-rate and cost directions. The collection is
a confirmed Easy starting line for this case and stack. It is not a general
Easy result. LP.5c kept the collection case unchanged and tested the gate on
the plain base case with a new acceptance variant.

LP.5c is complete. The default-off acceptance gate uses Harness
`RequireVerification` and `Goal`. The preregistered n=8 block on the plain base
case and the shared public acceptance case variant completed with all 24
records and all 24 configuration checks. Arm C had 5/8 fixed-sample valid
passes against arm B 2/8 and arm A 2/8, with 1 false completion against 3 and
5. The preregistered decision rule returns a positive result, with one
`verification_redirect` and no Goal rejections or exhaustions; one trial is a
gate false accept. Read the
[LP.5c spec](docs/specs/2026-12-28-lp5c-acceptance-verification-design.md), the
[LP.5c plan](docs/plans/archive/2026-12-28-lp5c-acceptance-verification.md), the
[preregistration](docs/research/2026-12-28-lp5c-acceptance-verification-preregistration.md),
the [results](docs/research/2026-12-28-lp5c-acceptance-verification-results.md),
and the [acceptance verification user guide](docs/acceptance-verification.md).
LP.5d is the next roadmap cycle. A later gate follow-up should exercise the
Goal rejection and exhaustion path and repair the public check module-path
gap. Future preflight identity files must be generated from qualified case
manifests and loaded case data, not hand-entered.

## Satyrn Evals gap workstream

The Localpowers work must drive these Satyrn Evals changes. Each item belongs
in its own Satyrn Evals issue and review cycle.

| Gap | Satyrn Evals issue or source |
| --- | --- |
| Verifier isolation and hidden-grader protection | `#29` |
| Same-user process environment isolation | `#33` |
| Darwin quality gate | `#64` |
| Container host guide | `#69` |
| Satyrn Agent support and headless metadata | `#59`, `satyrn-agent#101` |
| Pax agent support, host profile, trace adapter, and ACP path | `#75` (open, held), related `satyrn-agent#54` |
| Prompt sequences and extension, skill, and approval policy | `#60`; case inputs ADR 0012 |
| Pi JSONL session converter and sanitizer | `#61` |
| Manifest license and permission state | `#63` |
| Suite grouping and dependency metadata | `#65` |
| Lazy import rule for phase graders | `#62` |
| Multiple models and repeated arms | `#47` (closed by PR #57), arm comparison `#72` |
| Trace throughput and budget metrics | `#68` |
| Arm matrix, repeat comparison, and decision report | `#72` |
| Step success, scripted-model workflow test, and snapshot replay | `#74` |
| Raw evidence index and retention policy | Localpowers [evidence index](docs/research/2026-12-25-ai-dev-workshop-evidence-index.md); Satyrn Evals `#73` |
| Inference model-load qualification and early server exit | `#77` (closed; the fail-fast is in PR #91, the `check-inference` command stays open) |
| Prompt sequence execution in Satyrn Agent and repeated-prompt session keys in ds4-py | `satyrn-agent#112` and the ds4-py branch `fix/restore-repeated-message` (no issue) |
| Case-declared Pi and Satyrn Agent extensions, skills, and context | [Case agent inputs backlog](docs/research/2026-12-27-case-agent-inputs-backlog.md); implementation on feature branches |
| Phase 2 grader correctness and starting-line evidence | [Consolidated review](docs/research/2026-12-27-learning-center-consolidated-review.md); LP.3b |

## Cycle rules

- Each cycle needs a human decision before implementation.
- Write or draft user documentation between the spec and the plan, then update
  it after implementation.
- Do not create GitHub issues until the user asks. Record proposed cycles and
  follow-ups in the report or research record, then file them later.
- Do not make a comparative claim without preregistration.
- Do not put raw telemetry, full prompts, or large trial output into Git.
- Keep the Superpowers artifact formats and workflow as a compatibility target.
- Use the Testing Value Gate before adding a test.
- Record model roles and pin changes in `PATHS.md`.
- Do not reuse a historical baseline under a changed agent policy or case hash.
  Give each configuration an explicit identity.
