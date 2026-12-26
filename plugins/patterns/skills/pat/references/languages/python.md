# Python

Guidance for Python 3. Do not force a package manager migration; use what the
project already uses.

## Detection and versions

- Files: `.py`, `.pyi`. Note `.pyi` stubs separately (type-only).
- Markers: `pyproject.toml`, `setup.py`, `setup.cfg`, `requirements*.txt`,
  `Pipfile`, `poetry.lock`, `uv.lock`, `environment.yml`.
- Track the Python version (`requires-python` in `pyproject.toml`, tox, CI
  matrix). Do not use syntax or libraries beyond the supported minimum.

## Packaging and layout

- Prefer `pyproject.toml` as the build configuration; respect the project's
  existing build backend (setuptools, hatchling, flit, etc.).
- Prefer the `src/` layout for installable packages: `src/<package>/...`. It
  catches import-shadowing bugs that the flat layout hides. Use the flat layout
  only where the project already does.
- One module or package per responsibility. Keep `__init__.py` minimal: re-export
  the public API, do not run heavy logic at import.
- Separate scripts from importable packages. A CLI entry point
  (`[project.scripts]`) is cleaner than a bare script for distributable code.

## Imports, types, errors

- Use absolute imports. Keep the public API explicit (`__all__` or a clear
  re-export surface); keep internals under `_`-prefixed modules.
- Add type annotations where they aid correctness and readability. Use
  `from __future__ import annotations` for forward references on older versions.
  Do not annotate trivial locals if it adds noise.
- Use `typing` primitives (`Iterable`, `Protocol`) over concrete types in
  signatures where a narrower protocol suffices.
- Prefer exceptions for control flow that is genuinely exceptional. Use
  context managers (`with`) for resources and `try/finally` or `contextlib`
  for cleanup. Avoid bare `except:`; catch specific exceptions.

## Sync and async

- Keep sync and async code separate; do not mix them in one function. Async
  functions must be awaited; calling an async function without awaiting silently
  does nothing.
- Use `asyncio` only where I/O concurrency justifies it. Sync code is simpler
  and often faster for CPU-bound or trivial work.

## Idiomatic patterns (language-native)

- Use functions and modules for grouping; classes only when state or
  polymorphism is real. A `@dataclass` (or `attrs`) for data bundles beats a
  hand-written class.
- Use comprehensions and `itertools` over manual loops where readable.
- Prefer the standard library and existing approved dependencies over new
  additions. Justify any new dependency.
- Use `pathlib` over `os.path` string concatenation in new code.

## Testing, tools

- Use the project's test runner (pytest, unittest). Do not introduce a new
  framework. Tests should be deterministic; mock external I/O, not internal logic.
- Use the configured formatter/linter (ruff, black, mypy, pyright) if present.
  Do not mandate a different one over an existing one.
- A script run inline is fine for one-off work; package code that is reused.

## Pitfalls

- Mutable default arguments: `def f(x=[])` shares one list across calls.
- Import-time side effects: network calls, file writes at import break tests.
- Bare `except` hides real errors including `KeyboardInterrupt`.
- `is` vs `==` for value comparisons; `is` is identity, not equality.

## References

- Packaging: src vs flat layout: https://packaging.python.org/en/latest/discussions/src-layout-vs-flat-layout/
- PEP 8: https://peps.python.org/pep-0008/
- Python docs: https://docs.python.org/3/
