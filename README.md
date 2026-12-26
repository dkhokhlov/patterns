# Patterns

> Scope-aware software engineering guidance for AI coding agents.

Patterns is an open, portable Agent Skill for Claude Code and Codex. It
applies established software engineering principles, design patterns, language
idioms, and application structure conventions without loading an entire
handbook into the agent's context.

Patterns detects the language, application type, and engineering scope
relevant to a task, then loads only the references needed for that work. It
preserves existing repository conventions and avoids speculative abstractions
or unrequested restructuring.

## Highlights

- DRY, KISS, YAGNI, SOLID, information hiding, and behavior-preserving
  refactoring.
- C, C++, Python, Rust, TypeScript/Node.js, Go, Java, and Scala.
- Project organization for CLI tools, libraries, services, daemons, frontend,
  systems software, and scientific computing.
- Guidance for APIs, concurrency, testing, persistence, and distributed
  systems.
- One skill, local Markdown references, progressive disclosure.
- No MCP server, runtime dependencies, project initialization, telemetry, or
  modification of target project instructions.

## Quick start

Patterns ships as a plugin for both Claude Code and Codex. The two
marketplaces point at the same plugin; there is one canonical skill. Do not
install duplicate copies for the same host (for example, both the marketplace
plugin and a standalone copy). Pick one installation method per host.

### Claude Code

```bash
# Add the marketplace and install the plugin
claude plugin marketplace add dkhokhlov/patterns
claude plugin install patterns@dkhokhlov-patterns
```

Invoke the skill in a session:

```text
/patterns:pat review this module for duplicated knowledge and coupling
```

Standalone installation (user or project scope) gives the unqualified command
`/pat`. See [docs/installation.md](docs/installation.md).

### Codex

```bash
# Add the marketplace and install the plugin
codex plugin marketplace add dkhokhlov/patterns
codex plugin add patterns@dkhokhlov-patterns
```

Invoke the skill by selecting it from the skill menu, or on standalone:

```text
$pat
```

The exact identifier in a Codex plugin install may be qualified by the host;
verify the displayed skill identifier in the installed client.

## Examples

A few tasks that activate the skill, with the Claude Code invocation shown:

```text
/patterns:pat review this module for duplicated knowledge and coupling
/patterns:pat design an idiomatic Rust CLI
/patterns:pat fix this Go concurrency bug without changing public contracts
/patterns:pat where should the new Python package live?
/patterns:pat review a C++ library's ownership boundaries
/patterns:pat refactor a TypeScript service without changing its behavior
```

On Codex, use `$pat` (standalone) or the skill menu, then provide the same
task text. Invoking the skill without a task does not scan or modify a whole
repository; the skill guides the task you describe.

## How it works

Patterns uses a three-level load model:

1. **Metadata** - the skill name and description tell the host when the skill
   is relevant. This is all that loads by default.
2. **SKILL.md** - when activated, the host loads the skill body: the core
   principles, the context-detection workflow, and the routing tables.
3. **References** - the skill opens only the local reference files the task
   needs, one hop from the routing tables.

For example, given the task "fix this Go concurrency bug without changing
public contracts," the skill loads `references/languages/go.md` and
`references/concurrency.md` (and `references/testing.md` if a test is
designed). It does not load `references/languages/java.md`,
`references/applications/frontend.md`, or `references/distributed-systems.md`
because the task does not touch them.

See [docs/design.md](docs/design.md) for the conceptual architecture,
instruction precedence, and scope-selection rationale.

## Scope and philosophy

Patterns guides decisions. It does not impose a universal architecture. It
uses language-native mechanisms rather than imported class-heavy designs. It
respects repository-specific constraints, build tools, package managers,
formatters, and test runners. It may defer to the project's existing tools
rather than mandating replacements.

Patterns is not a substitute for compiler checks, tests, or human code
review. It is not a project tracker, code generator, lint engine, or
architecture enforcement service.

## Development

Run the offline structural tests:

```bash
python3 -m unittest discover -s tests -v
```

Optionally validate the Claude Code packaging with the installed CLI:

```bash
claude plugin validate ./plugins/patterns --strict
claude plugin validate . --strict
```

For adding a reference, changing routing, updating sources, and the release
checklist, see [CONTRIBUTING.md](CONTRIBUTING.md) and
[docs/development.md](docs/development.md). Evaluation methodology and
recorded results are in [docs/evaluation.md](docs/evaluation.md). Changes are
recorded in [CHANGELOG.md](CHANGELOG.md). Provenance is in
[SOURCES.md](SOURCES.md).

## License

Patterns is released under the [MIT License](LICENSE). The guidance is
original to this project; sources that informed it are attributed in
[SOURCES.md](SOURCES.md). Prior-art skill collections are acknowledged there
where they were characterized.
