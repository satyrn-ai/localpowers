# LP.1 harvest inventory implementation plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use
> superpowers:executing-plans to implement this plan task-by-task. Steps use
> checkbox (`- [ ]`) syntax for tracking.

**Goal:** Record source hashes, permissions, raw-evidence handling, and a port
map for the Localpowers prior-art sources in `docs/research/`.

**Architecture:** One harvest inventory record is the index and summary port
map. One harvest note for each source group records its parts and destinations.
One evidence index records the AI Dev Workshop raw evidence layout, counts,
schema, and local manifest. No product code changes.

**Tech Stack:** Markdown, Zensical, prek (Ruff, ty, yamllint, file hygiene).

**Design:** `KICKOFF.md`, `ROADMAP.md`, `PATHS.md`, [development process](../../sdd.md)

- Status: closed
- Date: 2026-12-25
- Cycle: LP.1 Harvest inventory
- Approval: The user approved the start of LP.1 on 2026-12-25.
- Execution: Inline in the current session. No subagent tool is available.

## Global Constraints

- Use ASD-STE100 Simplified Technical English, Issue 9, Strict mode for all
  project documents. Use the `simple-english` skill. No tool guarantees
  compliance or certification.
- Keep path values relative to `~/projects/satyrn` in records. Do not add
  machine absolute paths, credentials, tokens, email addresses, or other
  private data.
- Do not put raw telemetry, full prompts, or large trial output in Git. Use
  source hashes, counts, and selected metadata.
- Use the Testing Value Gate. Do not add automated tests for documentation
  text. Use direct checks:
  - `uv run --frozen prek run --all-files --show-diff-on-failure`
  - `uv run --frozen zensical build --strict --clean`
  - a local Markdown link and anchor check.
- Add each new public page to `nav` in `zensical.toml`.
- Do not push. Do not change another checkout or worktree. Read prior-art
  checkouts only.
- Keep one home for each fact. Link between records. Do not copy project state
  into several records.
- Update the roadmap status only when the cycle closes.

## Review Focus

- A record holds a machine absolute path, a home directory path, or a private
  value.
- A record quotes raw telemetry, a prompt, or a transcript from the evidence
  directory.
- A relative link or anchor does not resolve in the strict site build.
- A claim has no source commit, hash, or issue link.
- A license or permission statement conflicts with the source checkout or the
  Satyrn Evals issue record.
- The harvest inventory and a source note hold different counts or hashes for
  one source.

---

### Task 1: Record the AI Dev Workshop evidence index

**Files:**
- Create: `docs/research/2026-12-25-ai-dev-workshop-evidence-index.md`
- Modify: `zensical.toml`
- Local only (gitignored): `raw-evidence/ai-dev-workshop-evidence-jsonl-manifest.jsonl`

**Interfaces:**
- Consumes: `../jetbrains/ai-dev-workshop-mellum-evidence` and the local
  manifest at `raw-evidence/ai-dev-workshop-evidence-jsonl-manifest.jsonl`.
  The manifest holds 974 JSONL records for 3,052,792,632 bytes. Its SHA-256 is
  `2cf8c997e2d172b26d0226901bf0a43322c4e56074008941f97221d458f075f3`.
- Produces: the evidence index page and a `Research` section in the site nav.

- [x] **Step 1: Generate the per-directory index table**

Run a one-off Python script against the evidence directory. Record for each of
the 53 top-level directories: file count, JSONL count, and size. Record the
total of 800,739 files and 974 JSONL files. Record the eight most frequent file
extensions. Do not print or copy file content.

Expected: the table has 53 rows and the JSONL counts total 974.

- [x] **Step 2: Record the session event schema**

Examine the top-level keys and event `type` values of a sample of JSONL files.
Record the common keys and event types in field terms. State that the schema
varies by trial and that Pi session logging wrote the file.

Expected: the record names field names and types only. It contains no real
transcript text.

- [x] **Step 3: Write the evidence index page**

Write `docs/research/2026-12-25-ai-dev-workshop-evidence-index.md`. Include the
source path, size, file count, and JSONL totals. Include the per-directory
table, the schema summary, and the local manifest path and SHA-256. Include the
raw-evidence rule and a short list of large trial families. Name the
measurement by the directory or protocol file. Add a link to the AI Dev
Workshop harvest note.

Add a `Research` section to `nav` in `zensical.toml` with this page.

- [x] **Step 4: Run the site build**

Run: `uv run --frozen zensical build --strict --clean`
Expected: exit code 0.

- [x] **Step 5: Commit**

```bash
git add docs/research/2026-12-25-ai-dev-workshop-evidence-index.md zensical.toml
git commit -m "docs(research): index the AI Dev Workshop evidence"
```

---

### Task 2: Write the AI Dev Workshop harvest note

**Files:**
- Create: `docs/research/2026-12-25-ai-dev-workshop-harvest.md`
- Modify: `zensical.toml`

**Interfaces:**
- Consumes: the evidence index from Task 1 and the branch facts:
  `dev` at `6364f8f06d38fa9ff89417d1e964917d0b3bf134`,
  `phase-4-run` at `0442e265d1569cc96d93f1c6fbdbc0d7a955c567`,
  current checkout branch `satyrn-accept` at
  `a744bcca582747fc33fc0ad4e13de7d7d5048de1`.
- Produces: the AI Dev Workshop source record and its port map.

- [x] **Step 1: Write the source and permission record**

State the path `../jetbrains/ai-dev-workshop`, the two supported branches, and
the current checkout branch. State the absence of a `LICENSE` file. State the
permission fact from `PATHS.md`: the code is the work of Paul Everitt, and he
is with JetBrains. State that the raw evidence stays outside Git.

- [x] **Step 2: Record the branch inventory**

Record that both branches have 12 `.ts` extension files. Record the branch
difference. `dev` holds the Phase 1 to Phase 4 app and root test files.
`phase-4-run` holds `pi-extension.md` and 17 scripted tests under `tests/pi`.
It also holds `tests/conftest.py` and 5 Python tests under `tests/`. Record
that `plan-approval.ts` differs by 2 insertions and 1 deletion between the
branches. Record the pinned Superpowers package in `.pi/settings.json`:
`git:github.com/obra/superpowers@22f0b463e7a5e579904dd6211a520321035526f7`.

- [x] **Step 3: Record the extension inventory and port map**

Make a table with each of the 12 extension files. Give its line count on
`phase-4-run`, its function in one sentence, and its destination. Use these
destinations: LP.4 for the extension ports and scripted tests. Use LP.5 for
the state-keyed hook and workflow candidates. Use LP.7 for the Superpowers
compatibility input and LP.3 for the fixture and grader reference. Include
`pi-extension.md`, `.pi/project.json`, `.pi/settings.json`,
`.pi/skills/fastapi-testing/SKILL.md`, `AGENTS.md`, `specs/`, the Superpowers
spec and plan files, the app, templates, and tests. Include the evidence
directory, the grader, and the grading notes.

State that the raw evidence, `../jetbrains/ai-dev-workshop-mellum-evidence`,
stays local. Link to the evidence index.

- [x] **Step 4: Add the page to nav and run the site build**

Add the page to the `Research` section in `zensical.toml`.
Run: `uv run --frozen zensical build --strict --clean`
Expected: exit code 0.

- [x] **Step 5: Commit**

```bash
git add docs/research/2026-12-25-ai-dev-workshop-harvest.md zensical.toml
git commit -m "docs(research): harvest the AI Dev Workshop source"
```

---

### Task 3: Write the Mellum Worker harvest note

**Files:**
- Create: `docs/research/2026-12-25-mellum-worker-harvest.md`
- Modify: `zensical.toml`

**Interfaces:**
- Consumes: `../pauleveritt/mellum-worker` at
  `7d4576ec814335d333ce7acd38f1b10caf7726cb`, branch
  `docs/sft-tunes-easy-screen`, with one untracked file
  `learn/code/suites/medium/base/data.db`. Consumes the local snapshot
  `mellum-source` with 3,956 files and 26,706,089 bytes. The tree SHA-256 is
  `ea99e258b23d6324d572a740fb36c909504c79ddb75cb829c08c0048271e11ec`
  (excluding runs, caches, and editor directories).
- Produces: the Mellum Worker source record and its port map.

- [x] **Step 1: Write the source and license record**

State the path, the commit, the branch, and the untracked file. State the MIT
license (Copyright 2026 Paul Everitt) and the snapshot facts. State that the
15 GB `runs/` directory stays local. State that the snapshot is a linked
worktree at detached HEAD `0e4a9b6859cbe447adbca537c5738f24a862d214`. State
that its core docs match the current checkout.

- [x] **Step 2: Record the inventory**

Record the tracked file counts per top-level area. The counts are `evals`
2,750, `runs` 2,245, `learn` 608, `docs` 241, and `ladder` 224. The other
counts are `tests` 79, `extensions` 35, `remedies` 31, `scripts` 27, and
`skills` 11. Record that the checkout has 6,289 tracked files. Record 34
TypeScript extension files and the 56 eval directories. Name the main
documents: `docs/flow-harness.md`, `docs/harness-learnings.md`,
`docs/recipe.md`, `docs/developing-with-extensions.md`, `docs/sdd.md`,
`learn/index.md`, `learn/pathologies.md`, `learn/lessons/`,
`learn/code/flow_run.py`, and `learn/code/suites/`.

- [x] **Step 3: Write the port map**

Make a table of source parts and destinations. Map the ladder to LP.3. Map the
flow harness, `mellum-flow.ts`, and learnings to LP.5. Map remedies and
extensions to LP.4 and LP.5. Map the suites to Satyrn Evals #65 and the LP.3
baseline. Map the learning center and pathologies to LP.8 and LP.3. Map the
evals directory and `runs/` to the local evidence store and LP.3. Map the
backend notes to LP.8. Map the `mellum-setup` skill to LP.8. State that the
docs, learning center, and templates need a port decision and a sanitized copy
in a reviewed cycle.

- [x] **Step 4: Add the page to nav and run the site build**

Add the page to the `Research` section in `zensical.toml`.
Run: `uv run --frozen zensical build --strict --clean`
Expected: exit code 0.

- [x] **Step 5: Commit**

```bash
git add docs/research/2026-12-25-mellum-worker-harvest.md zensical.toml
git commit -m "docs(research): harvest the Mellum Worker source"
```

---

### Task 4: Write the AgentClinic and Superpowers harvest notes

**Files:**
- Create: `docs/research/2026-12-25-agentclinic-harvest.md`
- Create: `docs/research/2026-12-25-superpowers-harvest.md`
- Modify: `zensical.toml`

**Interfaces:**
- Consumes: `../pauleveritt/agentclinic` at
  `ac5de471d7eb90f331572e8f17586be4efc83f96`, branch `main`, MIT license.
  Consumes `../../PycharmProjects/superpowers` at
  `522986dabe61efd8bee711a6ffe30df679cf6195`, branch `main`, version `7.1.0`,
  MIT license (Copyright 2025 Jesse Vincent).
- Produces: the AgentClinic and Superpowers source records and port maps.

- [x] **Step 1: Write the AgentClinic harvest note**

Record the path, commit, license, and the README purpose. Record the inventory
with a bullet for each area:
- `docs/` 6 files.
- `setups/` 5 setup TOML files plus `engines.toml`.
- `pi/arms/` 2 JSON files.
- `src/agentclinic/` 15 Python modules.
- `starter/` Phase 1 app.
- `tests/` 3 test files.
- `.agents/skills/` 3 skills.
- `results/` 5 setup directories.
- `work/` 2.0 GB, `.cache/` 401 MB, and `node_modules/` 188 MB, all local.

Record the pinned tools from `docs/setup.md` and `package.json`. The pins are
Pi `1.8.0` and llama.cpp b12977 at commit `1579b0254`. They also include
PrismML `prism-b12335-2a9effa` and antirez ds4 at `68112aa`. Record that the
Superpowers pin is read from the arms and `install.py`.

Write the port map. Map the two arms and model/nonext choice to Satyrn Evals
#60 and the LP.2 arm work. Map `metrics.py` and the results tables to Satyrn
Evals #68 and the new arm matrix and decision report cycle. Map
`docs/decisions.md` and `docs/results.md` to LP.3 preregistration inputs. Map
the starter app to the AgentClinic workshop cases. Map the skills to LP.8. Map
`work/`, `.cache/`, and `results/` to the local evidence store.

- [x] **Step 2: Write the Superpowers harvest note**

Record the path, commit, version, license, and the 15 skills with one-line
purposes. Record the artifact paths: Superpowers writes specs to
`docs/superpowers/specs/YYYY-MM-DD-<topic>-design.md` and plans to
`docs/superpowers/plans/YYYY-MM-DD-<feature-name>.md`. Localpowers SDD uses
`docs/specs/`, `docs/plans/`, and `docs/research/`. Record that this difference
needs a compatibility decision in LP.7. Record the workflow sequence from the
skills: brainstorming, approaches, design, writing-plans, execution choice,
executing-plans or subagent-driven-development, review, and
finishing-a-development-branch. Record the Pi extension and bootstrap behavior
that `superpowers-unbootstrap.ts` counters.

Write the port map. Map the workflow and skills to LP.7. Map the review and
branch skills to the Localpowers cycle process. Map the artifact formats to
LP.7. Map the bootstrap behavior to LP.4 and the learning material to LP.8.

- [x] **Step 3: Add both pages to nav and run the site build**

Add both pages to the `Research` section in `zensical.toml`.
Run: `uv run --frozen zensical build --strict --clean`
Expected: exit code 0.

- [x] **Step 4: Commit**

```bash
git add docs/research/2026-12-25-agentclinic-harvest.md docs/research/2026-12-25-superpowers-harvest.md zensical.toml
git commit -m "docs(research): harvest AgentClinic and Superpowers"
```

---

### Task 5: Write the Pydantic and ACP and Tinypowers harvest notes

**Files:**
- Create: `docs/research/2026-12-25-pydantic-acp-harvest.md`
- Create: `docs/research/2026-12-25-tinypowers-harvest.md`
- Modify: `zensical.toml`

**Interfaces:**
- Consumes: `../../PycharmProjects/pydantic-ai` at
  `971331e62e91fa75b4111652b5042691df94ca00` (branch `main`, MIT, subpackages
  `pydantic_ai_harness` and `pydantic_ai_pax` with MIT licenses),
  `../../PycharmProjects/pydantic-deepagents` at
  `5c19bf2b5ca7c0679e3f78ed2cc5443e03b5ffb4` (version `0.2.21`, MIT), and
  `../../PycharmProjects/python-acp-sdk` at
  `8cd8391e4e5031d734044d8120a89f988a62b54b` (version `0.10.1`, Apache 2.0).
  Consumes the GitHub issues `satyrn-ai/satyrn-agent` #41, #42, #43, #44, #45,
  #54, and #101.
- Produces: the Pydantic and ACP source record, the Tinypowers ticket record,
  and their port maps.

- [x] **Step 1: Write the Pydantic and ACP harvest note**

Record the three paths, commits, versions, and licenses. Record the relevant
parts of `pydantic_ai_harness`. They include capabilities, `Coder`, workspaces
and sandboxes, file and shell tools, and repo context. They also include
sub-agents, compaction, `ClearToolResults`, `ToolOutputLimits`, skills,
guardrails, dynamic workflow, memory, sessions, and step persistence. Record
the Pax parts: the TUI, plugin
system, sessions, `--agent`, sandboxes, code mode, rewind, and fork. Record the
Deep Agents parts: middleware hooks, processors, toolsets, bundled skills, plan
mode, subagents, and human-in-the-loop. Record the ACP SDK parts: agent and
client roles, connection, router, stdio, transports, schema, task, and
telemetry.

Write the port map. Map the agent-level candidates in `satyrn-agent#44` to
LP.5. Map Pax to LP.5 and the new Satyrn Evals Pax cycle. Map the Deep Agents
prior art to LP.5. Map the ACP path to the new Satyrn Evals Pax cycle and
`satyrn-agent#54`.

- [x] **Step 2: Write the Tinypowers ticket harvest note**

Record the issue numbers, titles, states, and URLs. For #41, record the setup
and the 11 failure patterns with their counts and known fixes in a compact
table. Record the caveats. Record the 61-run findings table for #42. Record the
two observations: facts work and rules of conduct do not, and per-step
reliability does not multiply. Record the 11 requirements and the caveats. For
#43, #44, and #45,
record the opportunity tables, verdicts, first candidates, open questions, and
what counts against each. Record the #54 five in-process capabilities, the Pax
risks, the spike list, and the unverified items. Record the #101 contract
scope. Do not copy the issue bodies or the secret gist.

Write the port map from each pattern and requirement to LP.3 to LP.6 and the
Satyrn Evals gaps. Record that the tickets measured Mellum 2.1 and Qwen3.8-27B,
not the Localpowers target Ternary Bonsai 2 9B. Record the open question from
#45: the first experiment is a larger phase on the current setup.

- [x] **Step 3: Add both pages to nav and run the site build**

Add both pages to the `Research` section in `zensical.toml`.
Run: `uv run --frozen zensical build --strict --clean`
Expected: exit code 0.

- [x] **Step 4: Commit**

```bash
git add docs/research/2026-12-25-pydantic-acp-harvest.md docs/research/2026-12-25-tinypowers-harvest.md zensical.toml
git commit -m "docs(research): harvest Pydantic, ACP, and Tinypowers"
```

---

### Task 6: Write the Satyrn Evals gap harvest note

**Files:**
- Create: `docs/research/2026-12-25-satyrn-evals-gap-harvest.md`
- Modify: `zensical.toml`

**Interfaces:**
- Consumes: `satyrn-evals` main checkout (branch `docs/reconcile-local-records`
  at `414ed8f01613d3bdf4c03010648cebc4da515748`), the integration worktree
  `satyrn-evals/.worktrees/integration-agentclinic` at `67c9442` on
  `integration/agentclinic-bonsai9b`, the prototype worktree at `30d7436`, the
  spike worktree at `fc89980`, the `satyrn-agent` integration worktree at
  `c24c392`, and the `ds4-py` integration worktree at `fb813a8`. Consumes the
  GitHub issues `satyrn-ai/satyrn-evals` #29, #33, #47, #59, #60, #61, #62,
  #63, #64, #65, #69 and pull request #68.
- Produces: the Satyrn Evals gap record and port map.

- [x] **Step 1: Record the repository state and licenses**

Record the checkout and worktree commits. Record that `satyrn-evals` and
`satyrn-agent` are MIT, and that `ds4-py` has no license file in the local
checkout. Record the issue states and note that #68 is an open pull request.
Record what the integration worktree adds. It adds model profiles, ordered
prompt sequences, and three AgentClinic workshop cases. It also adds the
imported AgentClinic medium and hard suites and the Satyrn Agent spike. The
rest are the trace metric events, the seeded agent environment, Darwin shell
grants, and Darwin cleanup. Record that the branches are local only.

- [x] **Step 2: Write the gap and port map table**

Make one table with each gap and its issue or pull request. Give the state,
the requirement in one sentence, and the Localpowers cycle. Include the new
cycles from `ROADMAP.md`: Pax agent support, and the arm matrix and decision
report. Add step success and replay, and the evidence index and retention
policy. Record the issues that the integration branch partially covers and
name the commit or issue.

- [x] **Step 3: Add the page to nav and run the site build**

Add the page to the `Research` section in `zensical.toml`.
Run: `uv run --frozen zensical build --strict --clean`
Expected: exit code 0.

- [x] **Step 4: Commit**

```bash
git add docs/research/2026-12-25-satyrn-evals-gap-harvest.md zensical.toml
git commit -m "docs(research): harvest the Satyrn Evals gap state"
```

---

### Task 7: Write the harvest inventory index and update glossary and roadmap

**Files:**
- Create: `docs/research/2026-12-25-harvest-inventory.md`
- Modify: `docs/glossary.md`
- Modify: `docs/index.md`
- Modify: `ROADMAP.md`
- Modify: `zensical.toml`

**Interfaces:**
- Consumes: Tasks 1 to 6 and the source facts in them.
- Produces: the harvest index and summary port map, the new glossary terms, the
  home-page research link, and the roadmap status update.

- [x] **Step 1: Write the harvest inventory index**

Write `docs/research/2026-12-25-harvest-inventory.md`. Include:
- the purpose, date, cycle, method, and read-only recon statement.
- the source register table with source, path, revision or hash, license or
  permission, evidence handling, and harvest note link.
- the permission notes for AI Dev Workshop, `ds4-py`, and the MIT sources.
- the raw-evidence summary and the statement that no raw evidence is in Git.
- the summary port map from source groups to LP.2 to LP.8 and the Satyrn Evals
  gaps.
- the open questions for LP.2 and LP.3. The questions cover the larger phase
  run from #45 and the model difference. They cover the AI Dev Workshop license
  and permission state. They also cover the missing Localpowers GitHub remote
  and the source names that need a port decision.

- [x] **Step 2: Update the glossary**

Add definitions for terms that the harvest records use and that the glossary
lacks: `Arm`, `Port map`, `Raw evidence`, and `Suite`. Keep each definition to
one or two sentences. Link related glossary terms.

- [x] **Step 3: Update the home page, roadmap, and nav**

Add the harvest inventory link to `docs/index.md` under project records. Set
the LP.0 status to `complete` and the LP.1 status to `current` in `ROADMAP.md`.
Add the harvest inventory page to the `Research` section in `zensical.toml`.

- [x] **Step 4: Run the quality gate and site build**

Run: `uv run --frozen prek run --all-files --show-diff-on-failure`
Expected: all hooks pass.
Run: `uv run --frozen zensical build --strict --clean`
Expected: exit code 0.

- [x] **Step 5: Commit**

```bash
git add docs/research/2026-12-25-harvest-inventory.md docs/glossary.md docs/index.md ROADMAP.md zensical.toml
git commit -m "docs(research): add the harvest inventory and port map"
```

---

### Task 8: Link check, plan archive, and review

**Files:**
- Modify: `docs/research/*` and other records for review findings.
- Move: `docs/plans/2026-12-25-lp1-harvest-inventory.md` to
  `docs/plans/archive/2026-12-25-lp1-harvest-inventory.md`
- Modify: `zensical.toml`

**Interfaces:**
- Consumes: all tasks.
- Produces: the final link and gate evidence, the closed plan with a Result
  section, and the review record.

- [x] **Step 1: Make sure that every local Markdown link and anchor resolves**

Run a one-off Python script over all Markdown files in the repository. Resolve
each relative file link and each local heading anchor. Ignore HTTP links, code
spans, and code fences.
Expected: `OK: all local Markdown links and anchors resolve`.

- [x] **Step 2: Set the plan result and archive it**

Add a `## Result` section to the plan. Give the files created and the direct
checks used. Give the evidence that the Testing Value Gate allowed no new test.
Set `- Status: closed`. Move the plan to `docs/plans/archive/`. Update the
`Plans` nav entry.

- [x] **Step 3: Run the final verification**

Run: `uv run --frozen zensical build --strict --clean`
Expected: exit code 0.
Run: `uv run --frozen prek run --all-files --show-diff-on-failure`
Expected: all hooks pass.

- [x] **Step 4: Perform the self-review**

Read the reviewer guidance in the Superpowers `requesting-code-review` skill.
Review the branch as a separate pass. Examine the Review Focus items and the
tasks. Fix Critical and Important findings and run the checks again. Record the
result in the SDD ledger. State in the final reply that no subagent tool was
available, so the review is a self-review.

- [x] **Step 5: Commit**

```bash
git add docs/plans docs/plans/archive zensical.toml docs/research docs/glossary.md docs/index.md ROADMAP.md
git commit -m "docs(research): close the LP.1 harvest inventory cycle"
```

## Result

Status: closed on 2026-12-25.

The cycle created nine records in `docs/research/`:

- `2026-12-25-harvest-inventory.md`
- `2026-12-25-ai-dev-workshop-evidence-index.md`
- `2026-12-25-ai-dev-workshop-harvest.md`
- `2026-12-25-mellum-worker-harvest.md`
- `2026-12-25-agentclinic-harvest.md`
- `2026-12-25-superpowers-harvest.md`
- `2026-12-25-pydantic-acp-harvest.md`
- `2026-12-25-tinypowers-harvest.md`
- `2026-12-25-satyrn-evals-gap-harvest.md`

It also updated `docs/glossary.md`, `docs/index.md`, `ROADMAP.md`, and
`zensical.toml`.

Direct checks:

- `uv run --frozen zensical build --strict --clean` passed with exit code 0.
- `uv run --frozen prek run --all-files --show-diff-on-failure` passed with
  exit code 0.
- The local Markdown link and anchor check resolved 123 links in 25 Markdown
  files. Output: `OK: all local Markdown links and anchors resolve`.

The local manifest `raw-evidence/ai-dev-workshop-evidence-jsonl-manifest.jsonl`
has 974 records and SHA-256
`2cf8c997e2d172b26d0226901bf0a43322c4e56074008941f97221d458f075f3`. It is not
in Git.

Testing Value Gate: The cycle adds static records only. The gate permits
direct verification for documentation text. No new automated test was added.

Review: The session had no subagent tool. The author performed a self-review
against the Review Focus list. The review found no Critical finding. The
review corrected these Important findings before commit:

- The `ds4-py` license note now names the two test fixture license files.
- The AI Dev Workshop test count is correct.
- The Mellum port map adds `docs/sdd.md` and the root notes.
- The AgentClinic port map adds `bench/`.
- The evidence index names Satyrn Evals #61 for a selected sanitized sample.
- The language pass splits long sentences.

The checks ran again after the fixes. The review pass also marked the plan task
boxes as complete. The implementation plan is closed. The local cycle change
awaits the human integration decision.
