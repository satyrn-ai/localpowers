# Phase 2 case and remediation deep review

- Date: 2026-12-27
- Reviewer: Kimi K3.2 Flash, read-only child thread
- Scope: Phase 2 case choice, Mellum Worker comparison, case holes, starting
  line, preregistration, n=2/n=6 planning, and unreported Satyrn Evals and
  Satyrn Agent issues
- Source record:
  [Deep review: Phase 2 case and minimum remediation decisions](t3-thread://v2/d3e83b68-de87-4342-b0d9-b4e8fabc13e6/thread:delegated-task:command%3Amcp%3A164744fd-b0ef-42e0-8455-ef45ae6ee0b1%3Adelegate-task%3A4d44c7a4-6188-4d9e-8ecc-e30157f70687)

## Verdict

Use AgentClinic Phase 2 as the near-term Learning Center anchor, but label it
as an AgentClinic Phase 2 case, not as the Mellum Worker easy rung. It has the
only nonzero Satyrn Agent pass count and a useful mix of early stopping,
completeness failures, and budget spread.

Phase 2 diverges from Mellum easy: longer prompt, prebuilt Phase 1, and 13
hidden checks against 4 HTTP checks. The A0/A1 starting line matched on case
hash, workspace, prompt, model profile, weights, and library, but A0 was a
known convenience baseline from an earlier campaign. A0 ran at `584a722` and
A1 at `68adc68`. A0 outcomes were published before A1 preregistration.

## Main findings

- **Blocker:** Localpowers scorecard merges arms, case hashes, and agent
  versions into one summary row. Do not export A1 entries until the entry
  schema and grouping include the arm (issue `#98`).
- **Blocker:** n=2 must be a fresh, preregistered exploratory block of four
  trials, not a slice of the existing n=6 A0 records. Fix the case and
  preregister a fresh higher-n run for both arms at the new case hash.
- **Major:** Timeout `125` with cleanup error became `sandbox_failed` with
  `error: null`; model parser errors and request-limit exits are counted as
  mechanical `invalid`.
- **Major:** `satyrn-evals report` uses valid-only pass rate and one run root,
  so it does not implement the preregistered decision rule across arms.
- **Major:** `agent-config.json` command digests are identical across arms
  because wrapper flags and case inputs were not hashed; the public agent
  block is identical too.
- **Major:** guard refusals and timeout replacements do not reach public trace
  metrics.
- **Major:** Phase 2 grader checks AST spelling for seeds, dataclass decorators,
  `field`, `kw_only`, and date text. Runtime checks would accept valid
  alternatives.
- **Note:** the A0/A1 medians, check counts, prompt delivery, host profile
  differences, and zero guard refusals checked out against raw records.

## Phase 2 case holes to repair

- Keyword-argument seeds and list appends fail AST checks.
- Module-qualified `dataclasses.field` and `@dataclasses.dataclass` fail AST
  checks.
- Positional construction is checked by field order, not by constructing
  `Complaint("a", "b")`; `kw_only=True` passes.
- Timezone check uses source substrings; a naive helper passes or a valid
  helper fails.
- Date regex rejects ISO timestamps with `T` and accepts two-digit years.
- Extra Bootstrap `.card` elements fail the card count; nested cards too.
- Project test command tests only the home page and is not graded, which gives
  a false completion signal.
- Future phase specs and a test-writer note encourage scope drift.
- Missing `## Layout` and `AGENTS.md` pointer while the prompt says layout is
  in the spec folder.
- `/complaints` follows redirects; a 302 to a 200 page can pass the status
  check.
- `.pydantic-ai-harness/**` spill files appear in `layout.out_of_layout`.

## Recommended next steps

1. Fix the scorecard arm and case-hash grouping before exporting any n=2 or
   A1 entries.
2. For the Learning Center preview, preregister a fresh n=2 exploratory block
   with interleaved A0/A1 trials on one agent commit; declare no winner.
3. Repair the Phase 2 case and add targeted grader tests, then rerun `qualify`
   and record the new case hash.
4. Preregister a fresh higher-n comparison for both arms at the fixed case
   hash, with explicit arm labels and timeout/guard telemetry.
5. Record the unreported issues in the local backlog record before filing any
   GitHub issue.
