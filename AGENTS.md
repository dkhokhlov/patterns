# AGENTS.md

This file gives maintenance instructions for the `dkhokhlov/patterns`
repository. It applies to work on this repository only. It is not shipped
into projects that use Patterns, and it must not be inserted into any target
project's `AGENTS.md` or `CLAUDE.md`.

## Project intent

Patterns is a portable Agent Skill (`pat`) for Claude Code and Codex. It
applies established software engineering principles, design patterns,
language idioms, and application structure conventions through progressive
disclosure: the skill loads only the local references relevant to a task.

## Invariants

- One canonical skill implementation. Do not duplicate the skill tree for
  different hosts. Both marketplace configurations point at the same plugin
  directory (`./plugins/patterns`).
- No runtime dependencies. Do not add an MCP server, hooks, telemetry, a
  database, a setup phase, an npm or pip package, autonomous subagents, or a
  remote lookup requirement. The `pat` skill is reachable by its bare name on
  Claude Code and by name in the Codex skill menu, so no standalone-symlink or
  hook machinery is provided or needed.
- No modification of target project instructions. Do not write into a user's
  `AGENTS.md`, `CLAUDE.md`, or global system prompt.
- Reference paths resolve relative to `SKILL.md`, not the user's repository.
  Every loadable reference must appear in the routing tables in `SKILL.md`.
- The runtime artifact is the plugin/skill directory only. Human-facing files
  belong at the repository root or in `docs/`, not inside the skill.

## Content rules

- Author original, concise summaries. Do not copy book chapters, entire
  third-party skill files, or example implementations.
- Prefer established practices and language-native mechanisms over the newest
  framework or a popular architectural buzzword.
- Distinguish broadly applicable principles from conditional patterns and
  from project-specific style. Do not impose one author's preferences as
  universal commandments.
- No mandatory arbitrary limits (method length, file length, class count,
  coverage percentage, argument count, 100% immutability).
- Each reference must include source links at or within the file. Record
  provenance in `SOURCES.md`.

## Manifest consistency

- Keep plugin identity, version, and license consistent across all manifests
  that declare them.
- The marketplace entry name must match the plugin `name` in `plugin.json`.
- Validate manifests and skill format with the offline tests and with
  `claude plugin validate --strict` before committing changes to packaging.

## Versioning

- Semantic versioning starts at `0.1.0`. Increments must reflect changes to
  guidance or routing as well as packaging changes.
- Record changes in `CHANGELOG.md`. Do not record a release date until the
  release is actually published.
- Git tags (`v0.1.0`) and commit SHAs provide immutable provenance. Do not
  embed a self-referential commit hash in the committed content.

## Tests

- Run `python3 -m unittest discover -s tests -v` before committing.
- Tests are deterministic and use the Python standard library only. Do not
  add a runtime or test dependency without justification, locking, and
  isolation from the runtime package.
- A static test passing does not confirm actual agent execution. Behavioral
  evaluation is documented in `docs/evaluation.md` and is opt-in.
