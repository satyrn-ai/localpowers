# 2026-12-25 - Store raw evidence outside Git with a hash index

## Decision

Raw evidence stays in a local evidence location outside Git. Index a raw root
with a JSON Lines manifest that lists each regular file's relative path, size,
and SHA-256. Keep the raw root while the linked research record is open. When
that record is published or superseded, keep the record and selected sanitized
hashed excerpts, and remove any raw root that no other record names.

Localpowers and Satyrn Evals use this same rule.

## Context and rationale

Raw transcripts, full prompts, trial output, and copied workspaces can contain
private data or host paths, and they are too large for Git. The project needs
one index format and one retention rule so evidence is findable and is not
committed by accident. Localpowers already keeps the AI Dev Workshop manifest
under `raw-evidence/`, which is ignored by Git, with the same `path`, `size`,
and `sha256` fields.

The Satyrn Evals decision is
[ADR 0008](https://github.com/satyrn-ai/satyrn-evals/blob/main/docs/adr/0008-store-raw-evidence-outside-git-with-a-hash-index.md)
and its
[raw evidence index design](https://github.com/satyrn-ai/satyrn-evals/blob/main/docs/specs/2026-12-25-raw-evidence-index-design.md).
The Localpowers user rule is [the evidence page](../evidence.md).

### Options considered

- Commit manifests to Git: rejected because a manifest can expose private file
  names and is useful only with the local raw root.
- Delete raw evidence on a fixed timer: rejected because retention depends on
  whether a research record still needs the evidence.

## Impact and next steps

- Raw evidence and local manifests stay below ignored paths such as
  `raw-evidence/` or an external evidence directory.
- The research record names the retention location and the manifest path or
  hash.
- A committed excerpt is sanitized and carries a hash and a source note.
- A later change to this rule needs a new ADR that supersedes this one.
