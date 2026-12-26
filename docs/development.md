# Development

This document lists validation commands and the release checklist. The
runtime artifact is the plugin/skill directory under `plugins/patterns/`;
everything else is dev tooling or documentation.

## Prerequisites

- Python 3.11+ (the Makefile provisions it via `uv`).
- `uv` for the dev tooling lockfile. Install from https://docs.astral.sh/uv/.
- Optional, for manifest validation: the Claude Code CLI (`claude`).
- Optional, for shell linting: `shellcheck`.

## Validation commands

All commands go through the Makefile.

```bash
make help          # list targets
make venv          # provision .venv (Python 3.11) and sync dev deps from uv.lock
make test          # run the offline structural test suite (unittest)
make test-pytest   # same suite through pytest
make lint          # pyright + ruff + shellcheck
make lint-pyright  # type-check tests/ only
make lint-ruff     # ruff HARD-error check on tests/ only
make lint-shellcheck # shellcheck on any *.sh
make validate      # claude plugin validate --strict (needs claude CLI)
make ci            # deps + lint + test (the CI gate)
make clean         # remove caches and build artifacts
```

The documented one-command test invocation, usable without the Makefile:

```bash
python3 -m unittest discover -s tests -v
```

The offline tests use only the Python standard library. They validate
structure and packaging; a passing run does not confirm actual agent
execution. Behavioral evaluation is documented in
[docs/evaluation.md](evaluation.md) and is opt-in.

## Adding or modifying a reference

1. Edit or add a file under
   `plugins/patterns/skills/pat/references/`.
2. Add the file to the relevant routing table in
   `plugins/patterns/skills/pat/SKILL.md` with its exact relative path.
3. Record the primary sources in `SOURCES.md`.
4. Add or update an evaluation case under `tests/cases/`.
5. Run `make ci`.

## Versioning

- Semantic versioning starts at 0.1.0. While the major version is 0,
  incompatible changes may occur in minor releases.
- Increment the version in `plugins/patterns/.claude-plugin/plugin.json`,
  `plugins/patterns/plugin.json`, and `plugins/patterns/.codex-plugin/plugin.json`
  together when guidance, routing, or packaging changes. They must match.
- Add a `CHANGELOG.md` entry under `## [Unreleased]`.
- Keep `pyproject.toml` tooling version in sync if it carries a version.

## Release checklist

Do not publish, push, create a remote release, or install into a real agent
configuration without explicit owner authorization.

1. Run `make ci` from a clean checkout. Fix every failure.
2. Run `make validate` if the `claude` CLI is available.
3. Review `git status` and `git diff`. Confirm no credentials, generated
   junk, or files beyond the agreed scope. Confirm the license is still
   approved by the owner.
4. Confirm all manifest versions match and the marketplace entry name matches
   the plugin `name`.
6. Commit. Record the commit SHA after committing (it cannot be embedded in
   the commit itself).
7. Tag the release: `git tag v0.1.0`.
8. Prepare release notes from `CHANGELOG.md`.
9. Stop. Await owner authorization before publishing or pushing.

The Git tag and commit SHA provide immutable provenance. The marketplace
metadata carries no separate version field unless a host requires one.
