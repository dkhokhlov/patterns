# Design

This document records the conceptual architecture of Patterns, the
progressive-disclosure model, instruction precedence, non-goals, and the
rationale for key decisions.

## Progressive disclosure

An AI coding agent has a limited context budget. Loading a full software
engineering handbook into every session wastes that budget and dilutes the
relevant guidance. Patterns uses three levels:

1. **Metadata** (name and description, roughly 50-100 tokens) tells the host
   when the skill is relevant. Only this loads by default.
2. **SKILL.md** (target 600-1000 tokens, under 1200; under 500 lines) holds
   the core principles, the context-detection workflow, and compact routing
   tables. It loads only when the skill activates.
3. **References** (300-1000 tokens each) hold the detailed guidance. The
   skill opens only the files a task needs, one hop from the routing tables.

A typical task loads 1500-3000 tokens of selected skill content. A complex
task may legitimately exceed this; the budget is a target, not a ceiling.

## Routing

SKILL.md carries three routing tables: languages, application types, and
engineering scopes. Each row gives detection criteria and an exact relative
path. Every loadable reference appears directly in a table (one hop). The
agent resolves scopes independently and loads only what a task touches;
application-type and language selection are additive, not mutually exclusive.

Routing is scope-based, not a fixed matrix that reads all references in a
category. There is no deterministic routing script in v0.1.0; the agent
assesses relevance from the task and the codebase, and the evaluation cases in
`tests/cases/` record the expected routing.

## Instruction precedence

1. Platform/host permissions and authoritative instructions.
2. The explicit current user task and applicable project instructions or
   decisions govern scope.
3. Existing code and build conventions and documented constraints govern
   implementation.
4. Relevant framework/language guidance and common recommendations supply
   defaults.

A conflict or serious defect in higher-priority local guidance is surfaced,
not silently overridden. Language idioms refine general defaults but do not
violate requirements.

## Scope-selection examples

| Task | Loaded | Not loaded |
| --- | --- | --- |
| Fix a Python parsing defect | `languages/python.md`, `testing.md` or `api.md` as needed | Java, distributed systems, full architecture |
| New Rust CLI | `languages/rust.md`, `applications/cli.md`, `project-structure.md` | Web, data, Java |
| Go service with REST API | `languages/go.md`, `applications/web-service.md`, `api.md` | C++, frontend |
| Fix a C++ race | `languages/cpp.md`, `concurrency.md`, `testing.md` | Enterprise patterns |
| Explain DRY without a project | SKILL.md; `design.md` only if needed | Reading nonexistent files |

## Non-goals

- Not a project manager, code generator, lint engine, architecture enforcer,
  or autonomous refactoring system.
- No runtime scripts, MCP server, hooks, database, tracking directory, setup
  phase, npm/pip package, telemetry, remote lookup, or modification of target
  project instructions.
- No generated project-structure maps. Existing repository tools suffice.

## One canonical skill

Both marketplaces (Claude Code `.claude-plugin/` and Codex
`.agents/plugins/`) point at the same plugin directory, `./plugins/patterns`.
The plugin contains one skill, `pat`, with one set of reference files. There
is no copied knowledge base and no separate Claude or Codex implementation.
`agents/openai.yaml` carries Codex UI metadata only; it does not alter the
portable skill's behavior.

## Versioning

Semantic versioning starts at 0.1.0. While the major version is 0,
incompatible changes may occur in minor releases. Increments reflect changes
to guidance or routing as well as packaging. Git tags (`v0.1.0`) and commit
SHAs provide immutable provenance; the marketplace metadata carries no
separate version field unless a host requires it, in which case all declared
versions match.

## Context-footnote estimates

Token counts in this document and in `docs/evaluation.md` are estimates
unless measured with a specified tokenizer. The estimates follow the
progressive-disclosure targets above. The line count of `SKILL.md` is
mechanically enforced by the offline tests (under 500 lines).

## Rationale references

- Progressive disclosure and the metadata -> SKILL.md -> references model
  follow the Agent Skills specification.
- Deep modules, seams, and the deletion test are restated from Ousterhout and
  Feathers (see `SOURCES.md`); the restatements are original.
