# Project structure

Determine the existing structure first. A working structure is not wrong
because it differs from a textbook layout. Change structure only to solve a
concrete problem the team reports.

## Determine existing structure first

- Read the build files, the package manifests, and the top-level directories
  before proposing any change.
- Follow the conventions already in place: import paths, module names, test
  location, config location. New code fits the existing shape; it does not
  introduce a competing one.
- If the project has no structure (greenfield), choose an idiomatic layout for
  the language and application type. See the language and application
  references.

## Ownership boundaries

- One module or package per responsibility. A package that owns a feature owns
  its code, tests, and config together where the toolchain allows.
- Separate source from tests from build artifacts from resources from docs.
  Keep generated artifacts out of version control.
- In a monorepo, scope a change to the affected package. Do not reorganize
  sibling packages that the task did not touch.

## Build artifacts and dependencies

- Build output goes to an ignored directory (`build/`, `dist/`, `target/`,
  `__pycache__/`). Do not commit it.
- Keep dependency declarations in the project's manifest, not in ad hoc install
  scripts. Pin or range per the project policy.

## Minimal idiomatic new-project layout

- CLI: `cmd/<name>/main.go`, `src/<package>/__init__.py`, or the language's
  convention. See `references/applications/cli.md`.
- Library: `src/lib.rs` or `src/<package>/`, a small public surface, tests
  beside source. See `references/applications/library.md`.
- Service: a modular monolith with edges, domain, and adapters in separate
  modules. See `references/applications/web-service.md`.

Distinguish illustrative layouts from mandatory templates. Most ecosystems
have several valid conventions; pick the one the project or the ecosystem
already favors.

## Monorepo boundaries

- Use a monorepo when packages share a release cycle, tooling, or tight
  dependencies. Use separate repositories when release cycles diverge.
- In a monorepo, keep per-package boundaries explicit: each package builds and
  tests independently where the toolchain supports it. Do not let one package
  reach into another's internals.

## Anti-patterns

- Scaffolding empty placeholder directories.
- A `utils` package that collects unrelated code with no owner.
- Mixing generated artifacts into source.

## References

- `references/languages/*` for language-specific layouts.
- `references/applications/*` for application-type layouts.
- `references/architecture.md` for system-level boundaries.
- <https://12factor.net/> — separation of config, code, and build artifacts.
- <https://matklad.github.io/2021/02/06/ARCHITECTURE.md.html> — recording project structure and conventions.
- <https://google.github.io/eng-practices/> — engineering practices for layout and conventions.
