# Setup and gates

devenv plus uv is canonical on macOS and Linux, and Windows contributors run the same
commands inside WSL2. Do not install a second Python environment or a second hook runner.
`devenv.lock` pins the Nix inputs and the Python 3.14 interpreter; `uv.lock` pins the tools,
and `UV_PYTHON_DOWNLOADS=never` stops uv downloading another interpreter.

```bash
devenv shell
uv sync --frozen
uv run --frozen prek install   # once
```

| Command | What it gates | When to run it |
|---|---|---|
| `uv run --frozen prek run --all-files --show-diff-on-failure` | Ruff lint and format, ty, pyproject-fmt, yamllint, file hygiene, private-key detection, the `TypeGuard` ban | After every change |
| `uv run --frozen pytest` | The unit tests | After a Python change |
| `uv run --frozen zensical build --strict --clean` | The documentation site, strict: broken links and nav problems fail it | After any change to `docs/` or `zensical.toml` |
| `uv run --frozen zensical serve` | Local reading of the site | Before you push a page change |
| `devenv shell -- uv lock` | The locked Python dependencies | After you edit `pyproject.toml` |

Run the whole gate rather than only changed files when a change can affect formatting,
types or a document link elsewhere. A strict site build is not optional: every file under
`docs/` becomes a public page.

## Python rules

- `TypeIs`, never `TypeGuard`: the gate rejects the other name in Python files.
- Keep additions to `pyproject.toml` inside the existing package layout, and keep the
  interpreter pin intact.
- A test only when it passes the [Testing Value Gate](../SKILL.md): show it failing before
  the code that passes it.
