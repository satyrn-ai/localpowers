# Ryjin and conjured targets: a 30 percent skeptical take

- Date: 2026-12-28
- Status: research note and proposal. No trial claim.
- Related records: `2026-12-25-pydantic-acp-harvest.md`,
  `2026-12-27-case-agent-inputs-backlog.md`,
  `2026-12-27-phase2-minimum-remediations-results.md`,
  `2026-12-27-lpe1-project-facts-results.md`,
  `2026-12-27-phase2-case-review.md`, `PATHS.md`, and `ROADMAP.md`.

## Why

Small local models can write tests that pass and still miss the requirement.
The Localpowers Phase 2 evidence shows this pattern. The plain A0 arm passed
2 of 6 trials, and the A1 minimum arm passed 0 of 6 trials. Several agents
wrote a weak test, reported that the test passed, and still failed hidden
grader checks. A plan-authored oracle can make the required behavior concrete
before code exists. The proposed form is a "conjured target" or expected diff:
a call, expected values, unknown fields, a spec citation, and relations that
must hold.

Ryjin can help more than a test runner normally can. It has fast pytest and
unittest execution, AST and semantic analysis, import and affected graphs,
test and fixture collection, coverage, probes, failure locals, DAP, and JSONL
output. Pydantic AI Harness and Pax can supply skills, subagents, guardrails,
and completion checks. The useful question is how much of the oracle layer
ryjin must own. This note gives the case for the work and keeps a 30 percent
skeptical view.

## Key points

- **Keep three layers separate.** Spec and plan authoring, deterministic
  validation and execution, and workflow enforcement must stay apart. No
  layer supplies the other layer's answer.
- **The independent oracle evidence is strong.** Spec2Repo found that agents
  write unit tests from the same spec reading as the implementation, so they
  stop when those tests pass, not when the code is correct. BeSpec and Expecto
  support structured behavioral specifications. DeCon found that more than
  62% of generated assertions were wrong against ground truth. CodeSpecBench
  found repository-level specification generation harder than code
  generation. SecTDD found a 19.3 percentage point average gain from showing
  visible tests upfront, but it also found harm in 2 of 9 conditions. The
  First Prompt Counts the Most found that I/O examples without natural
  language lowered scores by more than 60%, while examples plus rough
  language improved results.
- **The literature gives no direct study of plan-level conjured targets.**
  The closest areas are executable behavioral specifications, test oracles,
  programming by example, and test-driven agent workflows. This note treats
  conjured targets as a synthesis, not a proven technique.
- **Specs and prior plans add provenance and coverage.** They add conflict
  history and reusable accepted targets. Ryjin adds symbol resolution, public
  interface checks, call and import graphs, affected selection, coverage,
  runtime probes, and precise failure classes.
- **Keep the oracle independent.** The target author must use the spec and
  accepted public interfaces for expected values. Ryjin graph data can
  validate the target and measure coverage, but it must not supply expected
  values.
- **Ryjin knows structure and runtime facts.** It knows syntax, modules,
  imports, tests, fixtures, coverage, and observed runtime values. It does
  not know full Python types, framework wiring, dynamic behavior, spec
  meaning, style judgment, or hidden checks.
- **A subagent is a role boundary.** It is a context boundary, not a model
  size rule. Use deterministic code first. Use a fresh narrow-context 12B for
  semantic target work.
- **The first path stays outside the ryjin core.** Use ryjin commands and a
  thin Python prototype in Localpowers, then test it on one case and one
  preregistered comparison.
- **Bigger ideas carry more risk.** The larger ideas include a first-class
  `ryjin targets` layer, a ryjin system fact index, spec and plan mining,
  Pydantic Harness and Pax enforcement, and rewind and Nono protection.
- **Some valuable work does not belong in ryjin.** Target acceptance, plan
  semantics, model orchestration, sandbox policy, hidden grading, and model
  evaluation belong in Localpowers, Satyrn Evals, Pydantic Harness, or Pax.

### The 30 percent skeptical take

- **Ryjin is a new project at version 0.5.3.** Its core promise is fast
  drop-in pytest and unittest execution. A target DSL, expression evaluator,
  lifecycle, and acceptance system is a different product. It can slow core
  work and increase maintenance risk before the core is stable.
- **Python symbol and type resolution is hard.** Re-exports, decorators,
  dynamic imports, framework registration, Pydantic models, and
  monkeypatching can defeat a static graph. A draft can produce a
  valid-looking call with the wrong meaning. Use a type checker or a runtime
  probe for that work.
- **Deterministic validation proves form, not truth.** It can show that a
  target parses, resolves, executes, has the right shape, and has a valid
  citation. It cannot show that the expected value matches the spec. A wrong
  expectation passes all deterministic checks. A weak relation can also pass
  while the real behavior is wrong.
- **A target format grows into a test framework.** Fixtures, setup, async
  work, HTTP clients, database state, parametrization, and teardown all
  appear. The project then owns a new assertion language with less ecosystem
  support than pytest.
- **Comparison rules are not fully deterministic.** Floats, timestamps, HTML,
  ORM objects, order, and excluded fields need rules. False rejects can send
  a model into a long repair loop.
- **Evaluation adds a trust boundary.** A target evaluator imports and calls
  project code. Target files and specs also need protection from the agent.
  This is more attack surface than a test runner normally owns.
- **The benefit is unmeasured.** The scaffold can save turns, or the model
  call can still dominate. The target loop can also add calls, latency, and
  failures. Do not assume a gain before a preregistered trial shows it.
- **Draft data can anchor the model.** If the draft shows current symbols,
  private helpers, or output shapes, the model can copy the current system
  instead of the spec. Keep expected values and implementation bodies out of
  the authoring input.
- **A slower single-thread 12B can still win.** One careful call can cost
  less than a complex pipeline with extra memory and failure modes. Extra
  components make runs harder to reproduce.

## The first, easiest, most obvious path

1. **Keep the format in Localpowers.** Keep the target file format and its
   lifecycle in Localpowers. Use a Pydantic model for the target schema with
   `task`, `spec`, `state`, `cases`, `call`, `expect`, `unknown`, `why`, and
   `relations`. Store accepted targets beside the plan or in a project
   directory such as `.ryjin/targets/`.
2. **Build a thin Python prototype.** Use the existing ryjin commands:
   `ryjin collect --json --list`, `ryjin plan --json`, `ryjin affected`,
   `ryjin --llm`, `ryjin --probe`, and `ryjin --locals`. Use pytest or a
   small subprocess runner for execution. Do not add Rust code to ryjin.
3. **Do four deterministic tasks.** Make sure that the target schema and
   spec citation are valid, resolve public symbols and signatures where the
   project tools permit, run pure callable targets in the project
   interpreter, and report shape, value, unknown, and relation results as
   JSONL.
4. **Protect targets and specs.** Keep target and spec files read-only or
   hash-checked. Do not add an update-from-actual path. Use Nono or the
   existing sandbox for execution. Keep hidden checks separate from accepted
   targets.
5. **Use a fresh 12B author and reviewer.** Use one fresh narrow-context 12B
   subagent for target authoring from the spec and accepted public
   interfaces. Use a second fresh reviewer or a human approval step for
   conflicts and rejection.
6. **Wire one case through Harness.** Wire the prototype to one case through
   a small Pydantic AI Harness capability. Use deterministic post-edit checks
   and a `Goal` completion test. Keep Pax integration as a later user
   interface layer.
7. **Preregister one comparison.** Compare against the current arm. Measure
   pass rate, valid checks, turns, wall time, tokens, request count, target
   false accept, target false reject, and target coverage. Stop if the gain
   is not clear.
8. **Ask Koudai only after evidence.** If the prototype shows value, propose
   the smallest ryjin addition with evidence, such as `ryjin targets
   validate` plus `ryjin targets check` and JSONL events. Ask Koudai to keep
   it optional and separate from pytest compatibility.

The first slice must stay small: pure public call expressions with simple
values. FastAPI, database, template, and multi-step scenarios can come later
if the simple slice works.

## Dreaming big

- **First-class `ryjin targets` commands.** `draft` can build call skeletons
  from the public symbol graph. `validate` can make sure that schema,
  citation, and interface rules hold. `check` can execute targets and emit
  structured failure classes. This turns ryjin into an oracle runner, not
  only a test runner.
- **A ryjin system fact index.** Ryjin can expose modules, public symbols,
  signatures, dependency edges, entry points, test and fixture maps, hazards,
  coverage, and observed runtime facts with source ranges and hashes. A
  model-driven subagent can query this fact sheet instead of reading the
  full corpus. Facts must stay separate from intent and style judgment.
- **Spec and plan corpus mining.** Prior plans and accepted targets can seed
  new targets, find conflicts, and show hand-offs with no coverage. A spec
  hash can mark stale targets. Accepted targets can become a regression set
  across phases.
- **Pydantic AI Harness and Pax integration.** A ryjin Pax plugin can wire a
  capability, a subagent, and a skill. Harness `Goal`, `RequireVerification`,
  `Guardrails`, `Permissions`, `SubAgents`, `Skills`, `Planning`, `PlanMode`,
  `StepPersistence`, `ToolOutputLimits`, `DetectLoops`, `ToolBudgets`, and
  `WrapUpAtLimits` can enforce the red-green target loop. Keep the core
  policy in Harness capabilities so headless Satyrn Agent runs can use it.
  The Pax plugin supplies `/targets` commands, review, status, and rendering.
  The target check can be an authoritative `RequireVerification` command
  only if `ryjin` is added to its command list and `--expect-red` cannot
  count as a passing check.
- **Rewind and tamper resistance.** Use Nono, read-only mounts, and hashes to
  protect specs and accepted targets. Use step persistence or workspace
  snapshots to restore the last accepted state after failed or cheating
  attempts. Keep rejected targets and state changes for audit.
- **Target quality and reward-hack tests.** Measure false accept and false
  reject, target coverage across call-graph edges and hand-offs, relation
  strength, stale targets, and attempts to edit or bypass targets. Use
  mutation or hidden behavior families to test target quality.
- **Model-guided repair loops.** Use a verifier subagent with ryjin probes
  and failure locals. Add repair ratchets and loop limits. Do not let a weak
  self-test close the loop.

## Valuable work that does not belong in ryjin

- **Spec to target authoring.** Target acceptance and rejection policy belong
  to the SDD plan workflow in Localpowers and Superpowers.
- **Plan and spec storage.** Expected-diff syntax ownership and conflict
  review belong to Localpowers records and the plan format. Ryjin can consume
  or validate the schema.
- **Subagent orchestration.** Skills, guardrails, completion checks, and
  repair loop policy belong to Pydantic AI Harness and Pax.
- **Sandbox isolation.** Nono policy, hidden check protection, trusted
  grading, and raw evidence retention belong to Satyrn Evals and the sandbox
  layer.
- **Arm design and telemetry.** Preregistration, scorecard fields, telemetry,
  and request-limit classification belong to Localpowers and Satyrn Evals.
- **Type and style tools.** Type checking, linting, formatting, and upgrade
  tools belong to ty, pyright, ruff, pyrefly, and the project toolchain.
  Ryjin can call or consume them.
- **Coding style and spec meaning.** Architecture judgment, spec meaning, and
  conflict resolution need the spec, project rules, a model, and human
  review. Ryjin can supply structural facts only.
- **Model study.** Model selection, routing, fine-tuning, and model evaluation
  belong in a separate Localpowers or Satyrn Evals study.
- **Hidden acceptance design.** Anti-cheating policy belongs to the
  evaluation harness. Ryjin can supply graph, coverage, and tamper signals.
  The harness owns the decision.
- **Target acceptance interface.** User interface commands, review screens,
  and plugin distribution belong to Pax and the Localpowers plugin.

## Sources

- **Ryjin 0.5.3.** https://github.com/koxudaxi/ryjin and
  https://ryjin.koxudaxi.dev/
- **Pydantic AI Harness and Pax.** Local checkout
  `../../PycharmProjects/pydantic-ai`, with harvest in
  `2026-12-25-pydantic-acp-harvest.md`.
- **Spec2Repo.** https://arxiv.org/abs/2612.13254
- **BeSpec.** https://arxiv.org/abs/2607.02949
- **Expecto.** https://arxiv.org/abs/2612.40337
- **DeCon.** https://arxiv.org/abs/2501.02901
- **CodeSpecBench.** https://arxiv.org/abs/2604.12268
- **SecTDD.** https://arxiv.org/abs/2608.09740
- **TDFlow.** https://arxiv.org/abs/2510.23761
- **TENET.** https://arxiv.org/abs/2509.24148
- **Tests as Prompt.** https://arxiv.org/abs/2505.09027
- **TDD for Code Generation.** https://arxiv.org/abs/2402.13521
- **The First Prompt Counts the Most.** https://arxiv.org/abs/2411.06774
- **Is Programming by Example solved by LLMs?**
  https://arxiv.org/abs/2406.08316
- **ImpossibleBench.** https://arxiv.org/abs/2510.20270
- **Auditing Reward Hackability in Code RL Training Environments.**
  https://arxiv.org/abs/2606.16062
- **Reliability of Test-Execution Feedback from LLM-Generated Tests in Code
  Refinement.** https://arxiv.org/abs/2612.33596
