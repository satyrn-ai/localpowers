# Model-free runtime checks

The runtime check command collects private evidence before a CUDA run. It does
not start a model. Run it in the target environment.

## Run the checks

Use the Python environment that holds Satyrn Agent, Satyrn Evals, ds4-py, Pax,
and Pydantic AI:

```bash
uv run --frozen python scripts/model-free-runtime-checks.py \
  --workspace /path/to/workspace \
  --request-path /
```

The default documented command is `uv run --frozen python`. Set
`--documented-command` to change it. Set `--imports` to a comma-separated list
of modules to import. The default imports are `app,fastapi,httpx,uvicorn`. Set
`--test-file` to the home test path. The default is `tests/test_home.py`.

Use `--skip-runtime` to check only a workspace, or `--skip-environment` to check
only the installed runtime. Use `--no-request` to omit the in-process request
check. Use `--ds4py-source PATH` to compare the installed ds4-py files with a
local ds4-py worktree.

The command writes JSON to standard output. Keep the output in private
evidence. It includes raw paths. Do not commit it or publish it without
redaction.

## Environment checks

The command records the interpreter and package origins for the documented
command, bare `python`, and bare `python3` when present. It records the result
of the offline `uv` check, the home test, and the in-process request. It hashes
the lockfile before and after the checks and reports generated files outside
known cache and environment directories.

Bare Python results are observations. They are not a pass or failure by
themselves. A failing documented command, import, home test, or request is a
failed check.

## Runtime checks

The runtime checks record installed package versions and source paths, selected
ds4-py hashes, the minimal Pax plugin set, the Coder loop-detector setting, the
default wrap-up setting, exposed tools for the four-tool and six-tool
allowlists, and the request-limit wrap-up probe result.

The command exits 0 when the ran checks are ready. It exits 1 when a required
check fails.

## Limits

These checks do not run inference. They do not prove model behavior, history
retention, GPU performance, or billing. Use model-free `satyrn-evals qualify`
and the trial runner identity checks for their separate purposes.
