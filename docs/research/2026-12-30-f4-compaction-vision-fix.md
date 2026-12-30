# F4 compaction-vision false positive fix

- Date: 2026-12-30
- Status: repaired at ds4-py `4f89b08`; regression tests and local gates
  passed. The post-fix M-03 control F4 record stays invalid; no rerun is
  claimed.
- Related: [M-03 presence-repaired control results](2026-12-30-m03-presence-repaired-control-results.md)
  and [Bonsai 2 9B presence-window repair](2026-12-30-bonsai-presence-window-repair.md).

## Observation

The post-fix M-03 control F4 ended with `status: agent_failed`, exit code 1,
no outcome reason, and invalid mechanical status after 5/18 checks. Its session
events show a `CompactionEndEvent` with `handler: clear_tool_results`,
`part_kind: compaction`, and `kind: truncation` at 18:28:53.949 UTC, then
`run_end` with `status: error` and error text
`image input requires M5 vision support` at 18:28:54.146 UTC. The trial was not
replaced or retried.

## Root cause

Pydantic AI renders a request-side `CompactionPart` into a text-only
`UserPromptPart` content sequence (`_RenderedCapabilityBody` with `TextContent`
items) plus an application note. ds4-py validation checked only whether
`UserPromptPart.content` was a string and rejected every sequence as image
input. Canonical history also carries `CompactionPart` in a `ModelRequest`,
which the binder validation rejected as an unsupported request part.

The check was too broad: text-only sequences are safe for a model without M5
vision support. Real image content must still fail with `VisionUnsupported`.

## Repair and verification

ds4-py `4f89b08` adds `user_prompt_text` in
`src/ds4py/message_rendering.py`. It returns a string for a string prompt,
flattens text-only `str` and `TextContent` items, and raises
`VisionUnsupported("image input requires M5 vision support")` for other items.
The binding validator, request renderer, and save-message validator use it.
Canonical `ModelRequest` validation accepts `CompactionPart`.

The regression tests cover:

- a text-only content sequence binding and passing save validation;
- a prepared compaction request (using Pydantic AI message preparation)
  binding, adopting canonical history, and passing save validation;
- an image inside a content sequence still failing in both binding and save
  validation before transcript mutation.

Verification: full ds4-py suite 3,361 passed and 23 skipped; `prek run
--all-files` passed with Ruff, ty, and ShellCheck. The F4 result remains an
invalid record in the post-fix M-03 block; this fix is not a retroactive
change to that block.

The new deployment archive for the next stack is `presence2-code-clean.tgz`,
SHA-256
`919d48e29d3bb8502f4fcc0d692703f60501f6084a217dd9b7c007fe1c6815fa`,
1,805 files. Its tree manifest SHA-256 is
`e479595ba707981a0cdaebef31cbb66149fe2a577bb65154f66f4fac86c1956a`.
It combines Satyrn Evals `4b25636`, Satyrn Agent `3a7a775`, and ds4-py
`4f89b08`. The native library and ABI manifest are unchanged from the
presence-window repair: `libds4.so` SHA-256
`6451555ddf64adf1aa9ba38ee310d4e6bb6026a929bc37e78484b192176c972d` and
ABI manifest SHA-256
`d9af52db69a15712231d1fce8fbb6c622196f5934718ecccbcf048d5f25b79ce`.

The next paid batch needs a fresh preregistration naming this stack and must
keep the earlier post-fix control separate.
