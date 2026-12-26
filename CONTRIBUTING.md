# Contributing to Patterns

Patterns welcomes contributions that improve the accuracy, concision, and
portability of its engineering guidance. This file describes how to add or
modify references, change routing, record provenance, add evaluation cases,
and release.

## Before you start

- Read `AGENTS.md` for the repository invariants.
- Read `docs/design.md` for the progressive-disclosure model and instruction
  precedence.
- Run the offline tests so you start from a stable baseline:
  `python3 -m unittest discover -s tests -v`.

## Authoring a reference

A reference is a Markdown file under
`plugins/patterns/skills/pat/references/`. Three groups exist:

- `languages/` — one file per language track.
- `applications/` — one file per application type.
- scope files at `references/` root — one file per engineering scope.

Each reference must:

1. Open with a short intent statement.
2. Use concise headings for selection criteria, guidance, anti-patterns,
   verification, and references.
3. Avoid duplicating the universal principles already in `SKILL.md`.
4. Focus on decisions an agent needs to make, not tutorials a capable model
   already knows.
5. Include source links at or within the file.
6. Stay within the context budget targets in `docs/design.md`. Flag and
   justify larger references; split only when selective loading improves.

Author original summaries. Cite original authorities. Do not copy book
chapters, entire third-party skill files, or example implementations. If you
adapt external text or code, check its license and retain required notices.

## Adding a language or application guide

- Add the file under the correct group directory.
- Add the file to the relevant routing table in `SKILL.md` with its exact
  relative path.
- Add an evaluation case under `tests/cases/` that covers the new track or
  application type.
- Record the primary sources in `SOURCES.md`.

## Changing routing

- Every loadable reference must appear directly in a routing table in
  `SKILL.md` (one reference hop).
- Use scope-based load rules, not a fixed matrix that reads all references in
  a category.
- Keep table paths exact and relative to `SKILL.md`.
- Update the affected evaluation cases so expected references match.

## Evaluation cases

Cases live under `tests/cases/` as a machine-readable catalog
(`cases.json`) plus per-case fixture references. Each case defines:

- the task prompt,
- expected mandatory and permitted references,
- irrelevant references,
- relevant quality criteria,
- preservation constraints,
- expected observable test behavior.

Do not hard-code the wording of agent output as a success criterion. Tests
must permit sensible alternative designs. Keep expected answers and scoring
outside any prompt given to a tested agent.

## Versioning

- Follow semantic versioning. While the major version is `0`, incompatible
  changes may occur in minor releases.
- Increment the version when guidance, routing, or packaging changes.
- Update `CHANGELOG.md` under `## [Unreleased]`.
- Keep the version synchronized across the portable and host plugin
  manifests that declare a version.

## Running tests

```bash
python3 -m unittest discover -s tests -v
```

Optionally validate the Claude Code packaging with the installed CLI:

```bash
claude plugin validate ./plugins/patterns --strict
```

## Release checklist

See `docs/development.md` for the full release checklist. Do not publish,
push, create a remote release, or install into a real agent configuration
without explicit owner authorization.
