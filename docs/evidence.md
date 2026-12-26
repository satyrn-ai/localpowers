# Raw evidence

Raw transcripts, full prompts, trial output, and copied workspaces can contain
private data or host paths. They also take too much space for Git. Keep raw
evidence in a local evidence location outside the repository.

## Index the evidence

Write one JSON Lines manifest for a raw evidence root. Each line describes one
regular file:

```json
{"path": "nested/file.txt", "sha256": "<64 lowercase hex digits>", "size": 12}
```

The manifest lists regular files only and sorts them by relative POSIX path.
Symbolic links are not included. The Satyrn Evals harness writes this manifest
with `satyrn-evals evidence-index --root <dir> --output <manifest.jsonl>`. Keep
the manifest beside the raw root or record its path and SHA-256 in the research
record. Local manifests stay outside Git.

## Retention

1. Keep the raw evidence root while its research record is open and can still
   need the evidence.
2. Record the retention location and the manifest path or hash in the research
   record.
3. When the record is published or superseded, keep the research record and
   its selected sanitized excerpts. Remove any raw root that no other record
   names.
4. Delete raw evidence as a deliberate operator step. No tool deletes raw
   evidence automatically.
5. A committed excerpt removes home paths, email addresses, credentials, and
   other private data. It states its hash and source note.

The rule is [ADR 0003](adr/0003-raw-evidence-outside-git.md). Local path
assumptions are in [PATHS.md](https://github.com/satyrn-ai/localpowers/blob/main/PATHS.md).
