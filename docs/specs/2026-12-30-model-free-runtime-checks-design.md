# Model-free runtime checks design

- Status: proposed
- Date: 2026-12-30
- Cycle: Model-free runtime checks
- Related records: [qualification checks](../qualification-checks.md), [reporting CLI](2026-12-29-reporting-cli-design.md).

## Purpose

The Easy CUDA baseline needs model-free evidence before the next counted
attempt. The checks must show whether the documented project command, bare
Python commands, imports, home tests, in-process request, lockfile, offline
cache, and installed runtime are ready. The checks must not start a model
request or change tracked input files.

## Scope

In scope:

- A read-only command in `scripts/model-free-runtime-checks.py`.
- Environment checks for a target project workspace.
- Runtime checks for installed Pydantic AI, Pax, Harness, ds4-py, and Satyrn
  Agent packages.
- Model-free probes for exposed tool names, minimal Pax plugins, and the
  request-limit wrap-up path.
- JSON output for private evidence and a non-zero exit code when a required
  check fails.

Out of scope:

- Model inference, sampling tests, and paid trials.
- Changes to an application workspace, PATH, environment aliases, or project
  files.
- Repairs for a failed check.
- Public publication of paths, process IDs, or raw command output.

## Environment checks

The script accepts a workspace path. It records the interpreter executable,
prefix, working directory, version, and module origins for the documented
command, bare `python` when present, and bare `python3` when present. The
documented command defaults to `uv run --frozen python`. The script records
whether `uv run --frozen --offline` works when the documented command uses
`uv run`.

The script runs the original home test when the test file exists. It records an
in-process request result when a request path is supplied. It hashes the
lockfile, if present, before and after the checks. It records generated files
outside known cache and environment directories. The workspace must remain
unchanged except for generated cache and environment files.

## Runtime checks

The runtime checks record installed package versions and source paths. They
hash selected ds4-py files, including `pax_launcher.py`, `pax_plugin.py`,
`agent.py`, and `pax_entrypoint.py`. When `--ds4py-source` names a local
worktree, the script compares those hashes and records the worktree commit.

The script checks that the minimal Pax plugin set excludes `detect_loops` and
that the installed Pax Coder source sets `detect_loops=False`. It records the
default Coder wrap-up setting.

Two scripted Pydantic AI probes run without a model:

- A Coder probe records the exposed tool names with the four-tool base
  allowlist and with the base allowlist plus `list_files` and `grep`. It also
  checks that unavailable aliases are absent.
- A wrap-up probe runs a two-request tool exchange with a request limit of two.
  It checks that the last request carries the wrap-up instruction and that
  `wrapped_up_by` reports `request_limit`.

## Output and limits

The script writes one JSON document with `schema_version`. The document includes
raw paths for private operator evidence. Do not commit it or publish it without
redaction. The script exits 0 when each ran check is ready and 1 when a required
check fails.

The checks do not prove model behavior, tool success, history retention, GPU
performance, or the final billing state.
