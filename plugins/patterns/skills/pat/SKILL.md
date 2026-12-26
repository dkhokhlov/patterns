---
name: pat
description: Apply established software engineering principles, idiomatic language patterns, and project structure guidance. Use for nontrivial implementation, refactoring, code review, architecture and module design, project scaffolding, and changes to APIs, tests, concurrency, or dependencies in C, C++, Python, Rust, TypeScript/JavaScript, Go, Java, and Scala. Load only references relevant to the task and existing codebase; avoid speculative abstractions and unrelated restructuring.
---

# Patterns

A portable engineering guidance skill. Apply established principles, design
patterns, language idioms, and project structure conventions to nontrivial
software work. Guide decisions; do not impose a universal architecture, do
not modify target project instructions, and do not run runtime scripts.

## Purpose and limits

- Guide implementation, review, refactoring, and design decisions.
- Preserve existing repository conventions, build tools, package managers,
  public contracts, and semantics unless an explicit change is requested.
- Not a project tracker, code generator, lint engine, architecture enforcer,
  or autonomous refactoring system.
- Not a substitute for compiler checks, tests, or human review.
- A trivial typo or non-code task needs no reference loading.

## Core principles

- DRY: eliminate duplication of authoritative knowledge, not just similar
  syntax. Extract only things that change together.
- KISS: simplest adequate design; straightforward constructs before
  abstractions or infrastructure.
- YAGNI: no speculative features or extension points.
- SOLID: responsibility separation, substitutability, focused interfaces,
  extension and dependency direction — when relevant, not mechanically.
- Separation of concerns; high cohesion; low coupling.
- Information hiding: keep design decisions inside the owning module; minimize
  public surface.
- Composition over inheritance where it gives simpler, flexible contracts.
- Single source of truth for authoritative data, invariants, and decisions.
- Least astonishment: predictable naming, interfaces, behavior.
- Behavior-preserving, incremental refactoring verified against existing tests.
- Correctness first: explicit invariants, ownership, resource lifetimes, failure paths.
- Prefer language/stdlib and already-approved dependencies; justify additions.

Trade-offs: small duplication may beat premature coupling; not every class
needs an interface; decomposition by ownership beats hard LOC limits;
performance-sensitive code may need intentional mutation. No arbitrary
method/file length, class count, depth, coverage, or argument limits. Distinguish
universal principles, conditional patterns, and project-specific style. Avoid dogma.

## Context detection and instruction priority

1. Identify the user goal, authorized scope, mode, and expected behavior. A
   review or planning task does not authorize edits. If a conflict materially
   changes implementation, ask rather than guess.
2. Read applicable project instructions and relevant design decisions. Inspect
   only nearby files and relevant tests. Existing conventions, runtime/compiler
   versions, frameworks, build tools, and package managers matter; do not change
   them silently.
3. Resolve languages from files actually affected, nearby manifests/build files,
   and repository evidence. Scope a monorepo or mixed-language repo to the
   affected component. Resolve ambiguous `.h` from surrounding compilation
   targets, not by assuming C++.
4. Resolve application type from actual project boundaries and requested output.
   Classifying app type is unnecessary for a routine local edit.
5. Resolve task scopes independently (code, design, project structure,
   architecture, patterns, smells, refactoring, testing, API, concurrency, data,
   distributed systems). Load only relevant direct references. Application type
   and language selection are additive, not exclusive.
6. Use this skill's on-disk directory as the base for reference paths. No runtime
   web research to read the skill. Never recursively cat the reference tree, read
   all files, or ingest the bibliography.
7. For implementation: plan narrowly, trace the real dependency/ownership
   boundary, reuse existing mechanisms, edit only the authorized change, verify
   with the closest meaningful checks, and report. Do not force a verbose report
   on every small task.
8. If new evidence makes another scope relevant (race, API change, migration, ABI
   break, cross-language boundary), load that reference before affected decisions.
   Reuse already-loaded knowledge; no repeated reads.
9. When reviewing, cite evidence with file/symbol/line references. State concrete
   consequence, proposed change, and why it is proportionate. Do not apply changes
   unless requested.
10. Report assumptions, deviations, tests not run, and remaining uncertainty.

Instruction precedence: platform/host permissions and authoritative instructions
first; explicit current user task and project instructions govern scope; existing
code/build conventions and documented constraints govern implementation; relevant
framework/language guidance supplies defaults. Surface a conflict or serious defect
in higher-priority local guidance rather than silently overriding it. Language idioms
refine general defaults but do not violate requirements.

## Reference routing

Load only the references a task needs. Paths are relative to this `SKILL.md`.
Large files are organized by heading; selective heading reads are acceptable.

### Languages

| Track | Detection | Reference |
| --- | --- | --- |
| C | `.c`/`.h` compiled as C, `Makefile`/`CMakeLists.txt` C targets | `references/languages/c.md` |
| C++ | `.cpp`/`.cc`/`.cxx`/`.hpp`, CMake CXX targets, `std::` usage | `references/languages/cpp.md` |
| Python | `.py`, `pyproject.toml`/`setup.py`/`requirements*.txt` | `references/languages/python.md` |
| Rust | `Cargo.toml`, `.rs` | `references/languages/rust.md` |
| TypeScript/JavaScript (Node.js) | `package.json`/`tsconfig.json`, `.ts`/`.tsx`/`.js`/`.mjs` | `references/languages/typescript.md` |
| Go | `go.mod`, `.go` | `references/languages/go.md` |
| Java | `pom.xml`/`build.gradle`, `.java`, JDK module info | `references/languages/java.md` |
| Scala | `build.sbt`/`build.sc`, `.scala`/`.sc` | `references/languages/scala.md` |

### Application type

Load only when the task actually involves that application boundary.

| Type | When relevant | Reference |
| --- | --- | --- |
| CLI | Command-line tool, argument parsing, exit codes, shell integration | `references/applications/cli.md` |
| Library | Public API package, version/ABI compatibility, small documented surface | `references/applications/library.md` |
| Web service | HTTP/RPC request boundary, domain + persistence, validation, auth | `references/applications/web-service.md` |
| Daemon | Long-running service, lifecycle, graceful shutdown, restart | `references/applications/daemon.md` |
| Frontend | UI components, state, data fetching, routing, accessibility | `references/applications/frontend.md` |
| Systems software | Resource ownership, ABI, portability, performance, stress tests | `references/applications/systems.md` |
| Scientific computing | Kernels, model, I/O, tolerances, reproducibility, provenance | `references/applications/scientific-computing.md` |

### Engineering scope

Load each scope independently only when the task touches it.

| Scope | When relevant | Reference |
| --- | --- | --- |
| Code-level construction | Function boundaries, names, types, errors, invariants, comments | `references/code.md` |
| Module/design | Cohesion/coupling, deep modules, dependencies, public interfaces | `references/design.md` |
| Project structure | Layout, source/tests/resources, monorepo boundaries | `references/project-structure.md` |
| Architecture | Layering, ports/adapters, modular monolith, service boundaries | `references/architecture.md` |
| Design patterns | Pattern selection, applicability, language-native forms | `references/design-patterns.md` |
| Code smells | Duplicated knowledge, coupling, god object, dead code, weak contracts | `references/code-smells.md` |
| Refactoring | Characterization tests, extraction, moves, seams, stable baseline | `references/refactoring.md` |
| Testing | Unit/integration/contract/regression/e2e, deterministic assertions | `references/testing.md` |
| API | Contracts, types, versioning, errors, idempotency, serialization, ABI | `references/api.md` |
| Concurrency | Ownership, synchronization, cancellation, races, backpressure | `references/concurrency.md` |
| Data | Transactions, consistency, schema/migration, SQL/ORM, caching | `references/data.md` |
| Distributed systems | Timeouts, retry, idempotency, circuit breakers, queues, boundaries | `references/distributed-systems.md` |

### Routing examples

| Task | Load | Avoid |
| --- | --- | --- |
| Typo in a Python docstring | None or this skill | Language and architecture packs |
| Fix Python parsing defect | `languages/python.md`; `testing.md`/`api.md` as needed | Java, distributed systems |
| New Rust CLI | `languages/rust.md`, `applications/cli.md`, `project-structure.md` | Web, data, Java |
| Go service with REST API | `languages/go.md`, `applications/web-service.md`, `api.md` | C++, frontend |
| Refactor a TypeScript module | `languages/typescript.md`, `refactoring.md`, `code-smells.md` | App-wide architecture |
| Fix C++ race condition | `languages/cpp.md`, `concurrency.md`, `testing.md` | Enterprise patterns |
| Scala persistence adapter | `languages/scala.md`, `data.md`, `architecture.md` | Node.js |
| C library with Python bindings | `languages/c.md`, `languages/python.md`, `applications/library.md` | All other languages |
| Java service retry changes | `languages/java.md`, `distributed-systems.md`, `testing.md` | All patterns indiscriminately |
| Explain DRY without a project | This skill; `design.md` only if needed | Reading nonexistent files |

## Completion rules

- Implementation: edit only the authorized change; verify with the closest
  meaningful check (compile, type check, the project's tests, or a targeted
  new test). Report what was done, what was verified, and what was not.
- Review: cite evidence, state consequence, propose a proportionate change,
  and stop unless edits are requested. Do not auto-apply.
- Preserve behavior and public contracts unless an explicit change is
  requested. Surface assumptions and remaining uncertainty.
- Record project decisions only through the project's existing mechanism and
  only if authorized.
