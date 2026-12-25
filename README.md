# Localpowers

Localpowers is a workflow harness for small local models. It keeps the
Superpowers artifact formats and workflow while moving deterministic work into
code.

The project is at bootstrap stage. The repository holds the kickoff brief, local
setup assumptions, development records, and a proposed roadmap. The runtime and
harvest work follow in reviewed cycles.

## Project records

- [Kickoff brief](KICKOFF.md)
- [Paths and local setup assumptions](PATHS.md)
- [Roadmap](ROADMAP.md)
- [Development process](docs/sdd.md)
- [Glossary](docs/glossary.md)
- [Contributing](CONTRIBUTING.md)
- [Agent instructions](AGENTS.md)
- [Architecture decision records](docs/adr/README.md)
- [Open-weight model policy](docs/adr/0001-use-open-weight-models.md)

## Development

Install [devenv](https://devenv.sh/getting-started/). Enter the shell before
you run a project command:

```bash
devenv shell
uv sync --frozen
uv run --frozen prek install
```

Build the documentation site:

```bash
uv run --frozen zensical build --strict --clean
```

Run the quality gate:

```bash
uv run --frozen prek run --all-files --show-diff-on-failure
```

Run the unit tests:

```bash
uv run --frozen pytest
```

## Status

Localpowers is an early project. It does not yet provide a package or a
supported workflow. The public documentation site is built from `docs/`.

## License

MIT License. See [LICENSE](LICENSE).
