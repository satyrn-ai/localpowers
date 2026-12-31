# Where each record goes

Each record has one purpose. Do not copy project state into several records; link them.
`docs/sdd.md` governs when a spec or plan disagrees.

| You are writing | Location and form |
|---|---|
| A proposed development plan row | `ROADMAP.md`, with dependency, exit evidence and status |
| A design for product behaviour or a public contract | `docs/specs/YYYY-MM-DD-<topic>-design.md` |
| A durable decision that affects several cycles | `docs/adr/NNNN-short-title.md` |
| A plan with dependent steps, real risk or an uncertain path | `docs/plans/YYYY-MM-DD-<topic>.md`, `- Status: active` |
| A closed plan | Same file, status `closed` or `superseded`, a `## Result`, moved to `docs/plans/archive/` |
| An investigation, screen, harvest note or verdict | `docs/research/YYYY-MM-DD-<topic>.md` |
| A frozen decision rule for a comparison | `docs/research/YYYY-MM-DD-<topic>-preregistration.md` |
| A public page that explains how to use Localpowers | `docs/`, added to `nav` in `zensical.toml` |
| A measured lesson for learners | `docs/lessons/`, from the template there |
| An unscheduled idea or follow-up | A research record, filed as a GitHub issue only when the user asks |

## User documentation is a cycle step, not an afterthought

Draft it from the spec and before the plan, then update it after implementation so it
matches what shipped. It is not a spec, plan, research note or ADR. When a cycle changes no
user-facing behaviour, record that fact in the spec, plan or issue instead of writing a
placeholder page. See [ADR 0002](../../../../docs/adr/0002-user-documentation-in-each-cycle.md).

## Public pages are permanent

Zensical publishes every Markdown file under `docs/` as a public page. Internal-only
material stays outside `docs_dir` or in `exclude_docs`. Review every new record for
credentials, tokens, host paths and personal data before merge: a published page cannot be
unsent.

## Upstream tickets that cite this repository

When an upstream ticket cites Localpowers or a local change, link the public Localpowers
record and the pushed upstream branch and commit. A local-only hash or branch is not a
source someone else can open.

## Terminology

Use the [glossary](../../../../docs/glossary.md). Learner text uses case, trial, Plain, Remedy
and passed; introduce control only when a comparison needs it. A public record is the
authoritative `result.json` for one trial — do not write "trial record" for it. Operator
records use planned trial, arm, control, treatment, worker, cell, pair, block, campaign,
fixture proof, host qualification, smoke trial. Keep `block_id` and `slot` for runner
compatibility. Feature replaces Phase in new case editions; do not rename old files or
historical records.
