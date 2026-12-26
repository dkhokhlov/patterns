# Implementation brief: Patterns

Implement the complete, initial public release of **Patterns**, a portable software-engineering guidance skill for AI coding agents, in the current empty directory. The intended upstream GitHub repository is https://github.com/dkhokhlov/patterns.

This is a greenfield implementation brief, not instructions to install a personal ChatGPT skill. Build a distributable Git repository. Read this document in full before editing. Inspect the current directory and applicable AGENTS.md first. Present a short implementation plan and obtain approval to apply changes if the active project's instructions require it. Then implement all approved phases, validate the result, and report evidence. Do not publish, push, create the remote repository, create a GitHub release, or install into the user's real agent configuration without explicit authorization.

## 1. Identity and objectives

| Item | Value |
| --- | --- |
| GitHub repository | dkhokhlov/patterns |
| Project title | Patterns |
| Plugin name | patterns |
| Marketplace name | dkhokhlov-patterns |
| Canonical skill name and directory | pat |
| Initial version | 0.1.0 |
| Proposed license | MIT; confirm with owner before public release |
| Primary clients | Claude Code and Codex |
| Distribution | Git-based custom marketplaces and standalone Agent Skills installation |
| Runtime dependencies | None |
| Supported language tracks | C, C++, Python, Rust, TypeScript/JavaScript on Node.js, Go, Java, Scala |

Patterns provides concise, established programming principles, design patterns, architecture and project-structure conventions, and modern idiomatic language guidance.

It is a reusable engineering knowledge layer, not a project manager, code generator, linting engine, architecture enforcement service or autonomous refactoring system.

The primary goal is **progressive disclosure**: make relevant guidance available without loading a large coding handbook into every coding session. One canonical skill resolves scope from the user's task and the existing project before opening only the relevant local references.

Prefer well-established practices and language-native solutions. Do not equate modern programming with the newest framework, hard-coded compiler versions, or popular architectural buzzwords. Optimize for correctness, simplicity, maintainability, testability, freedom to evolve, and idiomatic implementation. Consider performance and resource efficiency when the task requires them.

## 2. Invocation and host compatibility

Keep repository, plugin and skill names deliberately distinct. The short skill name is `pat`.

- Claude Code, installed via marketplace: `/patterns:pat`.
- Claude Code, standalone personal or project skill: `/pat`.
- Codex, standalone: `$pat` or select the skill through the host's skill UI.
- Codex, plugin installed: use the actual displayed skill identifier from the host, which may be qualified; verify the invocation in the installed client rather than assuming an unqualified alias.
- Both clients: relevant natural-language software engineering requests should be able to activate the skill automatically.

Claude Code plugin skills are namespaced. Do not promise that marketplace installation gives an unqualified /pat command. Preserve the short command with a documented standalone installation option. Do not install a command alias using hooks, global prompt injection, mods, private APIs, or a second copy of the skill. Users should normally choose either marketplace installation or standalone installation per host to avoid duplicate discovery.

Current documentation to verify before implementation and again when testing:

- Agent Skills specification: https://agentskills.io/specification
- Claude Code skills: https://code.claude.com/docs/en/skills
- Claude Code plugin creation/management: https://code.claude.com/docs/en/plugins
- Claude Code marketplace: https://code.claude.com/docs/en/plugin-marketplaces
- Claude Code plugin installation: https://code.claude.com/docs/en/plugins/install
- Codex plugin packaging: https://developers.openai.com/plugins/build/plugins
- Codex CLI commands: https://learn.chatgpt.com/docs/cli/reference
- Codex skills: https://developers.openai.com/codex/skills
- Skill evals: https://developers.openai.com/blog/eval-skills

Check the actual CLI version and help output. Do not invent support for clients or commands that are not installed or tested. Do not require the most recent release if the implemented packaging can support older releases.

## 3. Repository and packaging architecture

Use a monorepo-style custom marketplace with one plugin directory. Both marketplace configurations point to the same plugin. Both plugin formats share the same canonical skill files. No copied knowledge bases or separate Claude/Codex implementations.

Proposed structure:

```text
patterns/
├── README.md
├── LICENSE
├── CHANGELOG.md
├── CONTRIBUTING.md
├── SOURCES.md
├── AGENTS.md
├── .gitignore
├── .editorconfig
├── .claude-plugin/
│   └── marketplace.json
├── .agents/
│   └── plugins/
│       └── marketplace.json
├── plugins/
│   └── patterns/
│       ├── plugin.json
│       ├── .claude-plugin/
│       │   └── plugin.json
│       ├── .codex-plugin/
│       │   └── plugin.json
│       └── skills/
│           └── pat/
│               ├── SKILL.md
│               ├── agents/
│               │   └── openai.yaml
│               └── references/
│                   ├── languages/
│                   │   ├── c.md
│                   │   ├── cpp.md
│                   │   ├── python.md
│                   │   ├── rust.md
│                   │   ├── typescript.md
│                   │   ├── go.md
│                   │   ├── java.md
│                   │   └── scala.md
│                   ├── applications/
│                   │   ├── cli.md
│                   │   ├── library.md
│                   │   ├── web-service.md
│                   │   ├── daemon.md
│                   │   ├── frontend.md
│                   │   ├── systems.md
│                   │   └── scientific-computing.md
│                   ├── code.md
│                   ├── design.md
│                   ├── project-structure.md
│                   ├── architecture.md
│                   ├── design-patterns.md
│                   ├── code-smells.md
│                   ├── refactoring.md
│                   ├── testing.md
│                   ├── api.md
│                   ├── concurrency.md
│                   ├── data.md
│                   └── distributed-systems.md
├── tests/
│   ├── fixtures/
│   ├── cases/
│   └── test_repository.py
├── docs/
│   ├── design.md
│   ├── installation.md
│   ├── development.md
│   └── evaluation.md
└── .github/
    └── workflows/
        └── ci.yml
```

The only required runtime artifact is the plugin/skill directory. Reference paths resolve relative to SKILL.md, not the user's repository. Every loadable reference must appear directly in the compact routing tables in SKILL.md (one reference hop even with nested physical folders). Human-facing files belong at repository root or docs/, not inside the skill.

No runtime scripts unless a demonstrably nontrivial reliability problem requires one in a later release. In particular: no hooks, MCP server, database, tracking directory, setup phase, npm/pip package, autonomous subagents, telemetry, remote lookup dependency, global system prompt manipulation, or insertion of instructions into target AGENTS.md/CLAUDE.md. No generated project structure maps. Existing repository tools are sufficient.

Development and CI may use a lightweight Python 3.11+ standard-library test and validation workflow. An optional pinned development dependency may be introduced only if needed for exact YAML/schema validation; document why, lock it, and keep it out of the runtime package. Do not introduce a Node build or package manager merely to validate Markdown and manifests. If JavaScript/TypeScript test tooling is later added, use Mocha.

### 3.1 Claude Code marketplace and plugin

Create root .claude-plugin/marketplace.json with:

- name: dkhokhlov-patterns
- owner name: dkhokhlov
- concise description
- exactly one plugin entry, named patterns
- source: ./plugins/patterns

Create plugins/patterns/.claude-plugin/plugin.json with name, description, version, author, repository/homepage, and license using the official schema. The manifest should discover the default skills/ directory. Do not register a second slash command for the same skill.

Use the native marketplace workflow:

```text
claude plugin marketplace add dkhokhlov/patterns
claude plugin install patterns@dkhokhlov-patterns
```

In-session equivalents:

```text
/plugin marketplace add dkhokhlov/patterns
/plugin install patterns@dkhokhlov-patterns
/patterns:pat review this module for unnecessary coupling
```

Document marketplace update, plugin update, reload if needed, list and uninstall using released CLI's actual supported commands. Expected commands include:

```text
claude plugin marketplace update dkhokhlov-patterns
claude plugin update patterns@dkhokhlov-patterns
claude plugin list
claude plugin uninstall patterns@dkhokhlov-patterns
```

Validate command spellings against the installed CLI. For a local checkout use `claude plugin validate .`, validate the plugin directory as supported, and test with a local marketplace or `claude --plugin-dir ./plugins/patterns` as supported.

### 3.2 Codex marketplace and plugin

Create root .agents/plugins/marketplace.json with marketplace identity dkhokhlov-patterns, human-facing display name and one entry for patterns:

- local source object with source = local and path = ./plugins/patterns
- policy.installation = AVAILABLE
- policy.authentication = ON_INSTALL (marketplace policy field; no credentials are required by Patterns)
- category: choose the current supported development/productivity category
- no additional plugin dependencies

The source path is relative to the marketplace root, not .agents/plugins/.

Create the root portable plugin.json inside plugins/patterns using the current OpenAI Agent Plugins manifest schema. Include only the required and useful metadata. Also retain .codex-plugin/plugin.json if necessary to support the intended Codex CLI compatibility range. Use the official Codex compatibility schema, including name, version, author and any required interface metadata. Do not invent two independent definitions: portable components live only at plugin root; the overlay contains metadata, not different skills. Verify how the portable manifest and Codex overlay interact, including OpenAI's extension precedence. If current verified clients require only one of these formats, document the compatibility decision and avoid redundant unsupported fields. Do not add an MCP/app/hook configuration. No API key or service connection is needed.

Canonical native installation workflow (verify with actual CLI):

```text
codex plugin marketplace add dkhokhlov/patterns
codex plugin add patterns@dkhokhlov-patterns
codex plugin list
```

Marketplace refresh:

```text
codex plugin marketplace upgrade dkhokhlov-patterns
```

Do not assume refreshing the marketplace also replaces an already installed cached plugin. Verify installed version/content and document the supported upgrade/reinstall procedure, including removal/re-add if needed:

```text
codex plugin remove patterns@dkhokhlov-patterns
codex plugin add patterns@dkhokhlov-patterns
```

Test discoverability, invocation, cache behavior, version reporting, reference paths and update flow. If an interface only offers a plugin browser, document that as an alternative. If a Codex build lacks plugin support, standalone installation remains available. Plugin compatibility in the IDE is not guaranteed: document standalone skill support where verified and avoid claims about untested surfaces.

### 3.3 Standalone installation

Provide this as a first-class alternative, especially for /pat in Claude Code.

Copy the entire plugins/patterns/skills/pat directory, including references and agents metadata, to:

| Scope | Claude Code | Codex |
| --- | --- | --- |
| User | ~/.claude/skills/pat | ~/.agents/skills/pat |
| Project | .claude/skills/pat | .agents/skills/pat |

Document Git clone and file-copy commands from the repository. Before copying, check that a target does not already exist; never overwrite an unrelated skill silently. For development, document optional symlinks to the canonical directory when supported by that host/platform, so git updates do not require copying. Offer standard copy as the portable Windows fallback, not an untested OS-specific installer. Optional gh skill/skills CLI usage may be documented only after verifying nested skill discovery and exact syntax. They must not be installation requirements.

For copy-based updates: fetch the desired Git ref, inspect it, then replace only a previously installed Patterns skill. For symlink updates: advance the intended checkout safely. For reproducibility, support tags and Git SHAs. Uninstall only the specific installed skill directory or symlink. Do not delete the referenced checkout when removing a symlink.

### 3.4 Versions and releases

Use semantic version 0.1.0 initially, synchronized across the portable and host plugin manifests when those formats require it. Use Git tags v0.1.0 etc. and actual Git commit SHAs for immutable provenance. Avoid relying solely on an implicit Git-based cache version. Keep marketplace metadata version-free unless the host requires a version; if present, validate that all declared versions match. The Git SHA must be measured after committing, not embedded as an impossible self-referential commit hash.

Do not implement automatic mutating update hooks. Use host-native marketplace updates. Document how to inspect installed version and pin a known revision (Claude marketplace #ref and Codex --ref, where supported). Version increments should reflect changes to guidance or routing as well as packaging changes. Record changes in CHANGELOG.md. No automatic publication as part of CI.

## 4. Skill activation and routing contract

SKILL.md uses portable YAML frontmatter. Set name to pat; use a compact description covering both the purpose and activation criteria. Suggested initial description:

> Apply established software engineering principles, idiomatic language patterns, and project structure guidance. Use for nontrivial implementation, refactoring, code review, architecture and module design, project scaffolding, and changes to APIs, tests, concurrency, or dependencies in C, C++, Python, Rust, TypeScript/JavaScript, Go, Java, and Scala. Load only references relevant to the task and existing codebase; avoid speculative abstractions and unrelated restructuring.

The skill is both model- and user-invocable. Do not disable automatic activation. Avoid vendor-specific frontmatter for routing, allowed tools, argument injection or execution. Keep the same body valid in both hosts. Optional agents/openai.yaml provides appropriate UI metadata (display name Patterns, short description, and default prompt), using the current documented schema; it must not alter the portable skill's behavior.

SKILL.md should contain only:

1. Purpose and limits.
2. Core general principles (Section 5).
3. Context detection and priority of instructions.
4. Direct reference routing tables for languages, application type, and work scope.
5. Concise implementation/review completion rules.

The agent executes the following workflow:

1. Identify the user's goal, authorized scope, mode and expected behavior. If a conflict materially changes implementation, ask rather than guess. A review or planning task does not authorize edits. A trivial typo or non-code task does not require reference loading.
2. Read applicable project instructions and relevant design decisions. Inspect only nearby files and relevant tests. Existing codebase conventions, runtime/compiler versions, framework, build tools, and package manager matter. Do not change them silently.
3. Resolve languages from files actually affected, nearby manifests/build files, and repository evidence. In a monorepo or mixed-language repo scope detection to the affected component; do not load all languages present somewhere in the repository. Resolve ambiguous .h files from surrounding compilation targets rather than assuming C++.
4. Resolve application type from actual project boundaries and requested output. It is not necessary to classify app type for a routine local edit.
5. Resolve task scopes independently: code, design, project structure, architecture, patterns, smells, refactoring, testing, API, concurrency, data, distributed systems. Load only relevant direct references. Application type and language selection are additive, not mutually exclusive.
6. Use the skill's actual on-disk directory as the base for references. No runtime web research just to read the skill. Never recursively cat the reference tree, read all files, or ingest the source bibliography into context. The host may search installed docs for current API signatures separately if needed.
7. For a normal implementation request, plan narrowly, trace the real dependency/ownership boundary, search for existing mechanisms and reuse them when appropriate, edit only the authorized change, verify using the closest meaningful checks, and report results. Do not force a verbose engineering report on every small task.
8. If new evidence makes another scope relevant (race, API change, migration, ABI break, cross-language boundary), load that reference before making affected decisions. Reuse already-loaded knowledge; no repeated reads merely because another file in that scope is edited.
9. When reviewing, cite evidence with file/symbol/line references. Explain concrete consequence, proposed change, and why it is proportionate. Do not automatically apply changes unless requested.
10. Report relevant assumptions, deviations, tests not run and remaining uncertainty. Record project decisions only through the project's existing mechanism if authorized.

Explicit instruction precedence: platform/host permissions and authoritative instructions first; explicit current user task and applicable project instructions/decisions govern scope; existing code/build conventions and documented constraints then govern implementation; relevant framework/language guidance and common recommendations supply defaults. A conflict or apparent serious defect in higher-priority local guidance should be surfaced rather than silently overridden. Language-specific idioms can refine general design defaults, but not violate requirements. Preserve user-specified build and testing interface, public contracts and semantics unless change is explicitly requested.

### Routing examples (expected behavior, not hard-coded input strings)

| Task | References to load | Explicitly avoid |
| --- | --- | --- |
| Simple typo in Python docstring | None or main skill only | All language and architecture packs |
| Fix Python parsing defect | languages/python.md; relevant testing or API/code reference as needed | Java, distributed systems, full architecture |
| New Rust command-line tool | languages/rust.md, applications/cli.md, project-structure.md; testing if tests designed | Web, data, Java |
| Go service with REST API | languages/go.md, applications/web-service.md, architecture.md or project-structure.md as needed, api.md | C++, frontend |
| Existing TypeScript module refactor | languages/typescript.md, refactoring.md, code-smells.md or design.md as needed | Unrelated app-wide architecture |
| Fix C++ race condition | languages/cpp.md, concurrency.md, testing.md | Enterprise patterns |
| Scala persistence adapter | languages/scala.md, data.md, architecture.md as relevant | Node.js |
| C library with Python bindings | languages/c.md, languages/python.md, applications/library.md and relevant ABI/API/resource guidance | All other languages |
| Java service retry changes | languages/java.md, distributed-systems.md, testing.md as relevant | All patterns indiscriminately |
| Explain DRY without project | Main skill; design.md only if needed | Reading nonexistent project files |

Use scope-based load rules rather than a fixed matrix that reads all references in a category. Keep the tables concise, exact relative paths, and directly link every reference. Allow selective heading reads for large files; organize such files with headings and optionally a short contents list. Do not implement a deterministic routing script in v0.1.0; assess whether agent routing is sufficient through evals.

## 5. Core principles and judgment

The universal core belongs in SKILL.md, not duplicated in every guide:

- DRY: eliminate duplication of authoritative knowledge, not just similar syntax. Extract together only things that should change together.
- KISS: use the simplest adequate design. Choose straightforward constructs before abstractions or infrastructure.
- YAGNI: avoid speculative functionality and extension points.
- SOLID: apply responsibility separation, substitutability, appropriate interfaces, extension and dependency direction when relevant, not mechanically.
- Separation of concerns, high cohesion and low coupling.
- Information hiding: keep design decisions inside the module that owns them; minimize public interface complexity.
- Composition where it provides simpler, more flexible contracts than inheritance.
- Single source of truth: assign ownership of authoritative data, invariants and decisions.
- Principle of least astonishment: predictable naming, interfaces and behavior.
- Incremental, behavior-preserving refactoring verified against existing tests and contracts.
- Correctness first; explicit invariants, ownership, resource lifetimes and failure paths.
- Preserve existing behavior and scope; avoid unrelated cleanup or architecture churn.
- Prefer language/platform mechanisms, standard library and already-approved dependencies where adequate. Justify added dependencies and abstraction boundaries.

The skill must actively handle trade-offs: two similar snippets may need to remain separate; small duplication may be preferable to premature coupling; SOLID does not require an interface for every class; decomposition by ownership is better than hard LOC limits; performance-sensitive code may require intentional mutation or specialized layouts; not every service needs DDD, Clean Architecture or a microservice split.

No mandatory arbitrary method/file length, class count, directory depth, coverage percentage, maximum arguments, or 100% immutability. Do not import one author's architecture preferences as universal commandments. Distinguish a broadly applicable principle from a conditional pattern and from project-specific style. Apply established, idiomatic practices; avoid dogma.

## 6. Language reference requirements

Every language reference must be accurate, concise, and actionable. Include:
- Evidence for detecting the language, supported versions and pertinent build/manifest markers.
- File/module/package organization and public/private boundaries.
- Conventional app and library layouts or link to app-specific guides when appropriate.
- Type discipline, errors, ownership/lifetimes, resource cleanup, state and idioms.
- Language-native implementations of common patterns instead of imported class-heavy designs.
- Testing, formatter/linter and build integration conventions; do not mandate specific tools over existing ones.
- Common pitfalls and conditional exceptions.
- Direct links to primary/current authorities relevant to that reference.

Do not claim one layout is mandatory where the ecosystem has multiple valid conventions. C and C++ are separate tracks; Java and Scala are separate tracks. TypeScript covers Node.js and associated JavaScript practices; frontend-specific choices belong in the frontend application reference.

| Track | Required subjects |
| --- | --- |
| C | Translation units; public/internal headers; opaque structs and functions; explicit ownership and error returns; cleanup; ABI and bounds; Make/CMake or existing build targets; tests; no C++ constructs |
| C++ | Standard-version awareness; RAII; value semantics and ownership; templates/concepts where supported; STL, namespaces, public/private headers, linkage, ABI and exception policy; targets; sanitizers and tests when applicable |
| Python | Version, pyproject.toml and packaging; src vs flat layout; imports and CLI entry points; type annotations; exceptions/context managers; sync/async distinction; tests; script vs package; no forced migration to a new package manager |
| Rust | Cargo crate/module/workspace boundaries; src/lib.rs, main.rs, bin, tests; visibility; ownership/borrowing, Result/Option; enums and traits; async/unsafe/FFI; compile/test/clippy when configured |
| TS/Node.js | package.json, tsconfig, project references and workspaces when useful; ESM/CJS and package exports; interfaces/types/unions, strict typing where configured; async errors and event loop; feature vs layer boundaries; runtime/package compatibility; existing test runner, including Mocha |
| Go | go.mod; package boundaries; internal and optional cmd; narrow interfaces near consumers; explicit error handling; context cancellation; goroutine lifecycle; table tests, race detector when pertinent; no Java-style layers by default |
| Java | Maven/Gradle structure; package and module boundaries; runtime version; records/sealed types where supported; interfaces/composition; exceptions/resource scopes; concurrency; test/build conventions; framework boundaries |
| Scala | sbt or existing toolchain; src/main/scala and src/test/scala; Scala 2/3 compatibility; ADTs, pattern matching, immutable data and function composition where appropriate; explicit effects/errors; framework conventions; do not force a functional effect ecosystem |

For mixed-language interfaces, describe ABI/FFI, serialization, ownership, error translation, and contract tests only when relevant. Avoid assuming a single implementation language.

## 7. Application-type reference requirements

Each file describes the typical ownership boundaries, entry point, project layout choices, relevant failure modes, and testing strategy for its application type. Keep architectural choices proportional to complexity and language conventions.

- CLI: argument parsing, command dispatch, core behavior, exit codes, stdout/stderr, config, output compatibility, shell integration; separate parsing and behavior if useful.
- Library: small documented public API, private implementation, version/ABI compatibility, dependency footprint, unit/integration tests and examples; no unused application/service layer.
- Web service: request boundary, domain/application behavior, persistence/external dependencies, validation, authentication/authorization where relevant, timeouts and testing; simple modular monolith by default, not mandatory layering or microservices.
- Daemon: service lifecycle, configuration, graceful shutdown, cancellation, bounded resources, observability and restart semantics.
- Frontend: components, state ownership, data fetching, API contracts, accessibility, routing, build/runtime conventions; respect existing UI framework.
- Systems software: resource ownership, error propagation, interfaces and ABI, concurrency, performance, portability, measurable behavior, integration and stress tests; no business-domain boilerplate.
- Scientific computing: separate computational kernels, scientific model, input/output and orchestration when justified; units, numerical tolerances, reproducibility, configuration, data provenance, reference/analytical validation, performance measurement; separate reusable library from experiment scripts only when there is a concrete need.

Include small directory-layout examples only where they help answer placement questions; clearly distinguish illustrative conventional layouts from mandatory templates. Do not scaffold empty placeholder directories.

## 8. Engineering scope reference requirements

Each scope file should use concise headings for intent, selection criteria, guidance, anti-patterns, verification and references. Avoid duplicated universal principles. Focus on decisions an agent needs to perform, not tutorials or definitions a capable model already knows.

| Reference | Content |
| --- | --- |
| code.md | Function boundaries, meaningful names, types, error contracts, invariants, comments, explicit resource ownership, readability and local correctness |
| design.md | Cohesion/coupling, information hiding and deep modules, dependencies, public interfaces, extension points, ownership, side effects and domain modeling where justified |
| project-structure.md | Determine existing structure first; choose app/package/module ownership, build artifacts, source/tests/resources, docs, config; establish minimal idiomatic new-project layout; monorepo boundaries only when needed |
| architecture.md | Modular monolith, layering, ports/adapters where justified, module/API/dependency direction, adapters/wiring, trade-offs; DDD for genuinely complex domains, microservices only under concrete deployment/scaling/team constraints |
| design-patterns.md | Curated common patterns, selection evidence and language-native implementations; see Section 9 |
| code-smells.md | Duplicated knowledge, excessive coupling, God object/module, feature envy, long parameter lists indicating missing concepts, dead code, circular dependencies, shallow forwarding layers, hidden side effects, swallowed errors, weak contracts; evidence rather than arbitrary limits |
| refactoring.md | Characterization tests, behavior preservation, incremental extraction/moves/renames, seams, dependency changes, stable baseline, migration of callers, no stealth rewrites |
| testing.md | Unit, integration, contract, regression, end-to-end tests according to scope; deterministic assertions, test observable behavior, boundary cases; reproduce bugs where practical; avoid weakening tests or meaningless tests; existing test framework and stable baseline |
| api.md | Contracts, types and invariants, boundary validation, compatibility, versioning, errors, pagination, idempotency when needed, serialization, public API and ABI concerns |
| concurrency.md | Ownership, synchronization, cancellation, shutdown, bounded work, shared state, race/deadlock avoidance, backpressure, exception/error propagation, appropriate tests; language-specific implementation |
| data.md | Transactions, consistency, invariants, schema/migration, SQL/ORM boundaries, persistence mapping, repository when justified, caching invalidation, compatibility |
| distributed-systems.md | Failure modes, timeout budgets, retry with backoff/jitter, idempotency, bounded concurrency, backpressure, circuit breakers, observability, queue semantics, service boundaries; choose only when distributed concerns actually exist |

Every reference must include source links that are available within or at the foot of that file. Root SOURCES.md records provenance for maintainers; the runtime skill must not need access to the repository root.

## 9. Curated initial design-pattern catalog

Cover a compact set of established, broadly encountered patterns; exclude exhaustive GoF/PoEAA catalogs. Include patterns below when their applicability is explained. Do not treat them as required implementation steps.

- Creational: Factory (simple factory and factory method distinction), Builder, Dependency Injection where dependency substitution/wiring is needed.
- Structural: Adapter, Facade, Decorator, Composite, Proxy where applicable.
- Behavioral: Strategy, Observer/publish-subscribe distinction, Command, State, Iterator, Chain of Responsibility where applicable.
- Application/data: Transaction Script, domain model, Repository, Data Mapper, Unit of Work, Service Layer where applicable.
- Architectural: modular monolith, layering, ports and adapters; more specialized options only if requirements justify them.
- Distributed: retry, idempotent operation, circuit breaker, backpressure, outbox where a real delivery/transaction consistency problem exists. Keep detailed discussion in distributed-systems.md instead of duplicating it.

Exclude speculative patterns unless a concrete task demands them. Mention Singleton mainly as a conditional pattern and explain risks of global mutable state, hidden dependencies and lifecycle/testability problems. Avoid gratuitous Abstract Factory, CQRS, event sourcing, microservices, or generic interfaces solely because they are well-known concepts. Such techniques can be added in future targeted references only with clear applicability.

For every pattern use compact entries:
- Intent and actual problem.
- Use when (observable criteria).
- Prefer instead (simpler or built-in mechanism).
- Trade-offs and avoid when.
- Language-native form, if relevant; no forced object-oriented representation.
- Verification and source.

Example: Strategy fits genuinely interchangeable algorithms. In C a function pointer may suffice; C++ can use a callable/template; Python a callable; Rust a trait or closure; TS a function type; Go an interface or function value; Java a functional interface; Scala a function or trait. A direct conditional is often simpler when no real variability exists.

Define patterns from multiple credible sources in original concise language. Do not copy book chapters, entire third-party skill files, or example implementations. Cite where rules came from. Broad adoption applies to practices, not to the popularity of a repository that packages them.

## 10. Source research and provenance

Before authoring final references, examine the source repositories and actual SKILL.md/routing files, not just README claims. Use the following as starting points, not automatic dependencies:

| Existing collection | Evaluate for |
| --- | --- |
| https://github.com/btseee/clean-code-skills | language/framework coverage, role-based placement, routing |
| https://github.com/monishwar007/clean-code | task-specific reference selection, scope discipline, testing |
| https://github.com/code-yeongyu/oh-my-openagent/tree/dev/packages/shared-skills/skills/programming | idioms and language gates; reject rigid restrictions without justification |
| https://github.com/luckys/agent-skills | pattern catalog, Fowler/GoF, refactoring |
| https://github.com/affaan-m/ECC | language-specific standards, framework skills |
| https://github.com/mattpocock/skills | deep modules, seams, testability |
| https://github.com/sirius-zuo/design-pattern-skill | pattern applicability and trade-off review |
| https://github.com/wshobson/agents | architecture and language-specific gaps |
| https://github.com/janestreet/agent_skills | prior art for skill packaging; public collection was tutoring-focused when researched, not an authoritative programming guide |

Primary content sources:
- Hunt and Thomas: The Pragmatic Programmer (DRY, orthogonality, pragmatic design): https://pragprog.com/titles/tpp20/the-pragmatic-programmer-20th-anniversary-edition/
- Fowler: https://martinfowler.com/books/refactoring.html ; https://martinfowler.com/eaaCatalog/ ; https://martinfowler.com/architecture/ ; https://martinfowler.com/bliki/Yagni.html
- Gamma, Helm, Johnson and Vlissides: Design Patterns (Addison-Wesley, 1994).
- Ousterhout: A Philosophy of Software Design; use the author's official material where available.
- Kent Beck: Implementation Patterns; Michael Feathers: Working Effectively with Legacy Code.
- Google style guides: https://google.github.io/styleguide/ (company conventions, not universally mandatory).
- C/C++: https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines ; https://cmake.org/cmake/help/latest/guide/tutorial/index.html ; find authoritative C-specific resources separately (do not use C++ guidelines as C rules).
- Python: https://packaging.python.org/en/latest/discussions/src-layout-vs-flat-layout/ ; https://peps.python.org/pep-0008/ ; https://docs.python.org/3/
- Rust: https://doc.rust-lang.org/cargo/guide/project-layout.html ; https://rust-lang.github.io/api-guidelines/
- Go: https://go.dev/doc/modules/layout ; https://go.dev/doc/effective_go ; current module and standard library documentation for modern features.
- TS/Node: https://www.typescriptlang.org/docs/handbook/project-references.html ; https://nodejs.org/api/ ; https://github.com/goldbergyoni/nodebestpractices (community advice, distinguish from official behavior).
- Java: https://maven.apache.org/guides/introduction/introduction-to-the-standard-directory-layout.html ; official Java/Gradle documentation for relevant versions.
- Scala: https://docs.scala-lang.org/style/files.html ; https://www.scala-sbt.org/1.x/docs/Directories.html ; current Scala documentation.

Maintain SOURCES.md with source title, author/maintainer, URL, date accessed, relevant sections, version/commit SHA for reused repository material when retrievable, license and how it informed the skill. Mark references that could not be verified; do not claim to have read sources that were inaccessible. Use citations to original authorities rather than relying exclusively on third-party generated skills. Prefer independent original summaries. If external text/code is actually copied or adapted, check its license and retain required notices and attribution; do not import incompatible material. No Git submodules or network dependency on these sources at runtime.

## 11. Context footprint requirements

Targets, not previously measured performance claims:

| Component | Target |
| --- | --- |
| Discovery name + description | 50-100 tokens |
| Main SKILL.md body | 600-1,000 tokens, aim below 1,200 |
| Individual language guide | 500-1,000 tokens |
| Application guide | 300-700 tokens |
| Individual scope guide | 300-1,000 tokens |
| Typical task, total selected skill content | 1,500-3,000 tokens |

Keep main SKILL.md under 500 lines and far below the specification's recommended maximum context size. Never compromise essential routing or correctness to satisfy a numeric target. Flag and justify larger references; split only when it improves selective loading. Token counts must be identified as estimates unless measured using a specified tokenizer. Report actual counts or clearly labeled estimates; do not claim context savings without measurements. Scope expansion in complex tasks may legitimately exceed the typical budget.

## 12. README.md: draft content and requirements

Create a clear root README in this structure, preserving the substance of the following draft. Expand only useful installation details and verified commands. Do not claim support or test results until established.

# Patterns

> Scope-aware software engineering guidance for AI coding agents.

Patterns is an open, portable Agent Skill for Claude Code and Codex. It applies established software engineering principles, design patterns, language idioms, and application structure conventions without loading an entire handbook into the agent's context.

Patterns detects the language, application type and engineering scope relevant to a task, then loads only the references needed for that work. It preserves existing repository conventions and avoids speculative abstractions or unrequested restructuring.

### Highlights
- DRY, KISS, YAGNI, SOLID, information hiding and behavior-preserving refactoring.
- C, C++, Python, Rust, TypeScript/Node.js, Go, Java and Scala.
- Project organization for CLI tools, libraries, services, daemons, frontend, systems and scientific software.
- Guidance for APIs, concurrency, testing, persistence and distributed systems.
- One skill, local Markdown references, progressive disclosure.
- No MCP server, runtime dependencies, project initialization, telemetry or modification of target project instructions.

### Quick start

Present native Claude Code and Codex plugin installation in separate shell examples, using the exact marketplace and plugin names from Section 3. Explain that Claude Code plugin invocation is /patterns:pat and standalone invocation is /pat. Give confirmed Codex invocation (select from skill menu or $pat on standalone). Point to docs/installation.md for standalone user/project installs, update, removal, pinning and troubleshooting. Explicitly state that users should not install duplicate copies for the same host.

### Examples

- Review this module for duplicated knowledge and coupling.
- Design an idiomatic Rust CLI.
- Fix this Go concurrency bug without changing public contracts.
- Where should the new Python package live?
- Review a C++ library's ownership boundaries.
- Refactor a TypeScript service without changing its behavior.

Show several explicit invocations for both verified hosts. Do not imply that invoking the skill without text automatically scans or modifies a whole repository.

### How it works

Describe the three-level load model: metadata -> SKILL.md -> matching local references. Explain task, app type and language detection, using an example that names the references selected and those not selected. Link to the canonical skill and docs/design.md.

### Scope and philosophy

State that Patterns guides decisions, does not impose a universal architecture, uses language-native mechanisms, respects repository-specific constraints and tools, and may use existing formatters/test runners. It is not a substitute for testing, compiler checks or code review. It is not a project tracker.

### Development

Describe running the offline structural tests, adding/modifying a reference, updating routing, updating sources and releasing. Link to CONTRIBUTING.md, SOURCES.md, docs/evaluation.md and CHANGELOG.md.

### License

State the actual approved license. Attribute the original sources and acknowledge prior-art skill collections where appropriate.

Use no promotional badges with unverified claims. Optional badges may link to actual CI workflow, valid license and real version/tag after they exist. Use normal Markdown links. No image assets or branding requirements.

## 13. Authoring and development docs

- AGENTS.md: instructions for maintaining this repository only, including no duplicate skill implementations, source provenance, no new runtime dependencies, preserve manifest consistency, use deterministic tests and context budgets. It is not shipped into projects using Patterns.
- CONTRIBUTING.md: adding language/application/scope guides, evidence requirements, reference format, routing changes, eval cases, versioning, and tests.
- docs/design.md: conceptual architecture, progressive disclosure, instruction precedence, non-goals, scoped selection examples, versioning and design rationale.
- docs/installation.md: tested installation, short command option, marketplace update/cache behavior, uninstall, pinning and troubleshooting; include tested client versions and OS scope.
- docs/development.md: validation commands and release checklist.
- docs/evaluation.md: methodology, cases, observed results, limitations, criteria and how to run real-client evals.
- CHANGELOG.md: initial 0.1.0 entries; do not claim releases or dates that are not actual.
- .editorconfig: spaces and consistent UTF-8/newline conventions. Use plain ASCII in source code. Markdown may use standard prose but avoid unnecessary non-ASCII glyphs.
- LICENSE: proposed MIT; obtain owner approval before publication. Keep third-party notices where required.

## 14. Testing and evaluation

Create deterministic offline tests with Python unittest. Run through one documented command such as python3 -m unittest discover -s tests -v. Test a real stable baseline; avoid meaningless assertions or tests that assert only existence of the test itself.

Structural and packaging gates:
- Exactly one canonical SKILL.md, frontmatter name matches directory, valid YAML and Agent Skills constraints, description length and trigger terms appropriate.
- All JSON manifests parse, satisfy verified required schemas, consistent plugin identities/versions and valid marketplace paths; path resolution stays inside repo.
- Reference routing table paths exist, no orphan loadable references, no broken internal links, no references outside skill root needed at runtime.
- No duplicate skill trees, external symlink dependencies, generated artifacts, secret files, runtime dependency declarations, hooks or MCP integrations.
- Required eight language tracks, seven application types, and scope files are present with useful headings and source links.
- Context budgets checked as estimated or measured appropriately. Warning on targets and mechanically enforce only clear design bounds, such as SKILL.md max lines.
- Test packaging using a copied/extracted plugin directory in a temporary isolated location, not knowledge files accessible elsewhere in the repo.
- Validate against official skills-ref or an equivalent exact validator where available; run host-specific validators as available. Do not claim a static test confirms actual agent execution.

Create representative task fixtures and a machine-readable case catalog. Use small realistic projects, varied tasks and both positive and negative activation cases. Include at least one task per language, plus:
- One polyglot/monorepo case.
- One existing nonstandard structure to preserve.
- One explicit pattern lookup without a project.
- One trivial edit that should not activate detailed guidance.
- One unrelated nonprogramming request.
- One architecture review that must not modify files.
- One example where a common pattern would be unnecessary.
- One task where new evidence requires loading an additional scope.

For each case define expected mandatory and permitted references, irrelevant references, relevant quality criteria, preservation constraints, and expected observable output/test behavior. Do not hard-code wording of outputs as success criteria. Tests should permit sensible alternative designs.

Real-client forward tests:
- Use isolated scratch repositories and, where supported, isolated agent home/config locations; do not modify the user's global settings. If an isolated install or authentication is not possible, report the blocker and keep tests opt-in.
- For Claude Code and Codex independently, record version, model, mode, environment, skill install source, installed version and revision.
- Test standalone and marketplace installation, explicit and automatic activation, loading of references from installation location, use outside source checkout, and uninstall/update behavior where feasible.
- Use agent traces/tool calls, if available, to record actual files read. A final statement claiming references were read is not sufficient evidence. Track irrelevant reads, missing relevant reads, repeated loads, total token usage when supported, test results, changed files and behavior preservation.
- Compare representative runs with/without skill using the same model/configuration, cloned fixtures and independent sessions. Results may be stochastic; separate actual observed outcomes from expected routing and record repeat count.
- Keep expected answers/scoring outside the tested agent's prompt. Do not leak intended fixes, model reasoning or target rubric into the run.
- Do not run paid or credentialed live evals without approval if the cost or side effects are material.
- Record real results, failures and skipped cases in docs/evaluation.md. Do not substitute mock runs for real-client validation or invent token improvements.

CI should run offline structural tests on relevant GitHub push and pull_request events, with least-required permissions and no secrets or model calls. Pin or constrain development dependencies and CI actions according to current policies. Test on Linux; add Windows validation if meaningful and supported. Live Claude/Codex evaluation is opt-in, not mandatory for ordinary CI. Add no external publishing workflow.

## 15. Implementation phases and acceptance

Phase 1 - Research and package design: inspect source references and current official docs; resolve manifest schemas and tested client availability. Establish repository skeleton and design notes.

Phase 2 - Author core skill: implement concise SKILL.md, exact direct routing paths, portable metadata, scope/precedence rules. Write original content for all required reference files. Verify against sources and de-duplicate.

Phase 3 - Package and document: implement both marketplaces and plugin manifests, standalone installation docs, version metadata, README, maintainer docs, source inventory and license draft.

Phase 4 - Static validation: implement and run offline tests, validate manifest and skill formats, check size estimates and packaging isolation. Fix failures.

Phase 5 - Behavioral evaluation: establish realistic fixtures and eval rubrics. Test installed clients when available and authorized; record verified versus unverified flows. Fix routing and content defects identified by evidence.

Phase 6 - Release readiness: review git diff, ensure no code/credentials or generated junk beyond agreed scope, confirm license with owner, report version and checks. Prepare but do not publish until authorized.

Acceptance criteria:
- One canonical portable pat skill, both host plugin marketplace packages, no runtime dependencies.
- All eight language guides, seven application guides, and twelve engineering-scope guides complete and compact.
- Relevant references directly reachable, no whole-catalog load instruction.
- Stable baseline and offline tests passing, verified manifest syntax/path/identity consistency.
- README contains accurate commands, explicit namespace limitation and standalone alternatives.
- No agent/project tracking state, unrelated refactors, install hooks, MCP servers or changes to user's installed tools.
- Adequate provenance for every major reference. No unexplained arbitrary restrictions.
- Document actual installation/invocation results and any unavailable clients. No unverified compatibility claim.
- Final report lists created files, key design decisions, test commands/results, actual or estimated context footprint, remaining compatibility limitations, Git status and next release steps.

This brief authorizes implementation in the requested directory only after any applicable approval. The intended future public repository is dkhokhlov/patterns; do not modify unrelated repositories or use personal skill synchronization to deliver this open-source project.
