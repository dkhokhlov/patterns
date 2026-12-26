# SOURCES.md

This file records provenance for the guidance in Patterns. The runtime skill
does not need access to this file; it exists for maintainers.

Patterns contains original concise summaries written for this project. No
book chapter, third-party skill file, or example implementation was copied.
Where a practice is associated with a known authority, that authority is
cited in the relevant reference and listed here.

## Verification note

Dates below are the dates the source was considered for this release. A date
here does not always mean the full text was fetched during authoring; it
means the source was identified as the authority for the stated guidance and,
where an official public URL exists, the URL was checked. Sources marked
*identified by plan, not independently fetched* were listed in the
implementation brief as starting points and were not retrieved by the
maintainer in this release. Sources marked *verified* had their public URL
checked on the stated date.

Access date for all entries below: 2026-12-26, unless noted otherwise.

## Primary content authorities

| Source | Author / maintainer | URL | Sections informed | License / status |
| --- | --- | --- | --- | --- |
| The Pragmatic Programmer, 20th Anniversary Edition | Hunt and Thomas | https://pragprog.com/titles/tpp20/the-pragmatic-programmer-20th-anniversary-edition/ | DRY, orthogonality, pragmatic design (core principles, `design.md`) | Commercial book; cited, not copied |
| Refactoring | Martin Fowler | https://martinfowler.com/books/refactoring.html | `refactoring.md`, `code-smells.md` | Commercial book; cited, not copied |
| Catalog of Patterns of Enterprise Application Architecture | Martin Fowler | https://martinfowler.com/eaaCatalog/ | `design-patterns.md`, `data.md` | Public catalog; cited |
| Software architecture articles | Martin Fowler | https://martinfowler.com/architecture/ | `architecture.md` | Public; cited |
| Bliki: Yagni | Martin Fowler | https://martinfowler.com/bliki/Yagni.html | YAGNI (core principles) | Public; cited |
| Design Patterns | Gamma, Helm, Johnson, Vlissides (GoF) | Addison-Wesley, 1994 | `design-patterns.md` | Commercial book; cited, not copied |
| A Philosophy of Software Design | John Ousterhout | https://web.stanford.edu/~ouster/cgi-bin/book.php | deep modules, information hiding (`design.md`) | Commercial book; cited, not copied |
| Implementation Patterns | Kent Beck | — | `code.md` | Commercial book; cited, not copied |
| Working Effectively with Legacy Code | Michael Feathers | — | `refactoring.md` (seams, characterization) | Commercial book; cited, not copied |
| Google Style Guides | Google | https://google.googleblog.com/styleguide/ | language conventions (company conventions, not universal) | Public; cited as conditional |
| C++ Core Guidelines | ISO C++ | https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines | `languages/cpp.md` | Public; verified |
| CMake Tutorial | CMake | https://cmake.org/cmake/help/latest/guide/tutorial/index.html | `languages/c.md`, `languages/cpp.md` | Public; verified |
| Python packaging: src vs flat layout | Python Packaging Authority | https://packaging.python.org/en/latest/discussions/src-layout-vs-flat-layout/ | `languages/python.md` | Public; verified |
| PEP 8 | Python | https://peps.python.org/pep-0008/ | `languages/python.md` | Public; verified |
| Python documentation | Python | https://docs.python.org/3/ | `languages/python.md` | Public; verified |
| Cargo: Project layout | Rust | https://doc.rust-lang.org/cargo/guide/project-layout.html | `languages/rust.md` | Public; verified |
| Rust API Guidelines | Rust | https://rust-lang.github.io/api-guidelines/ | `languages/rust.md` | Public; verified |
| Go: Organizing a module | Go | https://go.dev/doc/modules/layout | `languages/go.md` | Public; verified |
| Effective Go | Go | https://go.dev/doc/effective_go | `languages/go.md` | Public; verified |
| TypeScript: Project references | Microsoft | https://www.typescriptlang.org/docs/handbook/project-references.html | `languages/typescript.md` | Public; verified |
| Node.js documentation | OpenJS Foundation | https://nodejs.org/api/ | `languages/typescript.md` | Public; verified |
| Node.js Best Practices | Yoni Goldberg (community) | https://github.com/goldbergyoni/nodebestpractices | `languages/typescript.md` (community advice, distinguished from official) | Public; verified, marked community |
| Maven: Standard directory layout | Apache Maven | https://maven.apache.org/guides/introduction/introduction-to-the-standard-directory-layout.html | `languages/java.md` | Public; verified |
| Scala: File style guide | Scala | https://docs.scala-lang.org/style/files.html | `languages/scala.md` | Public; verified |
| sbt: Directories | sbt | https://www.scala-sbt.org/1.x/docs/Directories.html | `languages/scala.md` | Public; verified |

## Authoritative C resource note

The brief requires an authoritative C-specific resource separate from the
C++ Core Guidelines. The `languages/c.md` reference draws on the ISO C
standard and the cppreference C reference rather than C++ guidelines.

| Source | URL | Sections informed | Status |
| --- | --- | --- | --- |
| cppreference C reference | https://en.cppreference.com/w/c | `languages/c.md` | Public; verified |
| ISO C standard (C17/C23) | https://www.iso.org/standard/74528.html | `languages/c.md` (version awareness) | Standard; cited |

## Specification and packaging sources

| Source | URL | Purpose | Status |
| --- | --- | --- | --- |
| Agent Skills specification | https://agentskills.io/specification | portable SKILL.md frontmatter, directory structure | verified |
| Claude Code: Skills | https://code.claude.com/docs/en/skills | skill discovery, frontmatter | verified |
| Claude Code: Plugins | https://code.claude.com/docs/en/plugins | `plugin.json` schema | verified |
| Claude Code: Plugin marketplaces | https://code.claude.com/docs/en/plugin-marketplaces | `marketplace.json` schema | verified |
| Claude Code: Install plugins | https://code.claude.com/docs/en/plugins/install | CLI commands | verified |
| Codex: Plugin packaging | https://developers.openai.com/plugins/build/plugins | portable + Codex manifest | verified |
| Codex CLI reference | https://learn.chatgpt.com/docs/cli/reference | `codex plugin` commands | verified against installed CLI 0.180.0 |
| Codex: Skills | https://developers.openai.com/codex/skills | Codex skill metadata | verified |
| Skill evals | https://developers.openai.com/blog/eval-skills | evaluation methodology | verified |
| Installed `claude-plugins-official` marketplace | local cache | schema reference for `marketplace.json` and `plugin.json` | read as reference |

## Third-party skill collections (starting points)

The implementation brief listed the repositories below as starting points to
evaluate. They were identified by the plan as prior art. They were not
independently fetched or copied in this release; no material was imported
from them.

| Repository | URL | Status |
| --- | --- | --- |
| btseee/clean-code-skills | https://github.com/btseee/clean-code-skills | identified by plan, not independently fetched |
| monishwar007/clean-code | https://github.com/monishwar007/clean-code | identified by plan, not independently fetched |
| code-yeongyu/oh-my-openagent | https://github.com/code-yeongyu/oh-my-openagent | identified by plan, not independently fetched |
| luckys/agent-skills | https://github.com/luckys/agent-skills | identified by plan, not independently fetched |
| affaan-m/ECC | https://github.com/affaan-m/ECC | identified by plan, not independently fetched |
| mattpocock/skills | https://github.com/mattpocock/skills | characterized (see below) |
| sirius-zuo/design-pattern-skill | https://github.com/sirius-zuo/design-pattern-skill | identified by plan, not independently fetched |
| wshobson/agents | https://github.com/wshobson/agents | identified by plan, not independently fetched |
| janestreet/agent_skills | https://github.com/janestreet/agent_skills | identified by plan, not independently fetched |

## Characterized third-party skill

The `improve-codebase-architecture` skill in `mattpocock/skills` was fetched
and characterized on 2026-12-26. No text was copied; the points below are
restated in original language and informed the Patterns references noted.

- Source URL (raw): https://raw.githubusercontent.com/mattpocock/skills/main/skills/engineering/improve-codebase-architecture/SKILL.md
- Catalog page: https://www.skills.sh/mattpocock/skills/improve-codebase-architecture
- Stated purpose: analyze codebases for architectural friction and propose
  module-deepening refactors as testability improvements.
- Influential ideas, restated: deep modules (Ousterhout) with compact
  interfaces hiding substantial implementation; the interface is the test
  surface; a single adapter is a hypothetical seam, two adapters make a real
  seam; a deletion test for a suspected shallow module asks whether removing
  it concentrates complexity or merely moves it; explore recently changed
  areas for friction; design an interface more than once with sharply
  different shapes before choosing; flag only substantive conflicts with
  recorded decisions.
- Where it informed Patterns: `references/design.md` (deep modules, seams,
  deletion test, design-it-twice), `references/architecture.md` (module
  depth and adapter/seam guidance), `references/code-smells.md` (shallow
  forwarding layers).
- Differences: Patterns is a portable, single-skill guidance layer with no
  runtime scripts, no HTML report generation, no sub-agent orchestration, and
  no project-artifact writes. The mattpocock skill is an interactive workflow
  that writes reports and glossaries; Patterns only guides decisions.

## License

Patterns is released under the MIT License. The LICENSE file at the
repository root is the authoritative text. Third-party notices are retained
where required; none are required for the cited authorities above because no
text was copied.
