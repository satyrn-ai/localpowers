# LP.8a Learning center skeleton design

- Status: implemented
- Date: 2026-12-27
- Cycle: LP.8a Learning center skeleton
- Source: `mellum-worker/learn/` at commit
  `7d4576ec814335d333ce7acd38f1b10caf7726cb` (Small AI Learning Center,
  MIT) and the Localpowers roadmap.

## Purpose

Start recreating the Small AI Learning Center site for Localpowers with
Satyrn Agent as the working agent. The first cycle creates the site structure
and the first Satyrn Agent getting-started page. It does not copy the full
Mellum learning center or claim a measured comparison.

## Scope

- Add a Learning center section to the existing Localpowers Zensical site.
- Start with these pages:
  - Introduction: small models, harnesses, and Satyrn Agent.
  - Getting started: Satyrn Agent `0.1.0` with Ternary Bonsai 2 9B on macOS.
  - Glossary: reuse the Localpowers glossary and add missing terms.
  - Pathologies: link the Localpowers research records.
  - Lessons: index only until evidence-backed lessons exist.
  - Scoreboard: index only until the first report is summarized.
  - Challenge: reserved for LP.8c.
- Keep the site in the existing `docs/` tree and Satyrn theme.
- Use the Satyrn Evals integration worktree for the commands and the prepared
  Satyrn Agent workshop screen as the first evidence source.
- Keep raw telemetry, full prompts, and large trial output outside Git.

## Non-goals

- Copying the full Mellum learning center.
- Publishing comparative claims or a challenge before LP.8b and LP.8c.
- Changing Satyrn Agent, Satyrn Evals, or the Pi extension work.
- Adding private paths, credentials, or raw trial output.

## Acceptance

- The strict Zensical build passes with the new page in `nav`.
- The Learning center page links the introduction, getting started, glossary,
  pathologies, lessons, scoreboard, and challenge status.
- The getting-started page uses the Satyrn Agent and Bonsai 2 9B commands and
  names the digest, agent version, and evidence records without host paths.
- The user documentation draft is written between this spec and the plan.
