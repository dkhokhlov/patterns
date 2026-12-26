# Changelog

All notable changes to Patterns are recorded here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project
adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html) from
the first stable release. While the major version is `0`, incompatible
changes may occur in minor releases.

## [0.1.0] - 2026-12-26

### Added

- Initial public release of the `pat` skill (version 0.1.0).
- One canonical portable skill packaged for Claude Code and Codex.
- Eight language reference guides: C, C++, Python, Rust, TypeScript/Node.js,
  Go, Java, Scala.
- Seven application-type guides: CLI, library, web service, daemon, frontend,
  systems software, scientific computing.
- Twelve engineering-scope guides: code, design, project structure,
  architecture, design patterns, code smells, refactoring, testing, API,
  concurrency, data, distributed systems.
- Dual marketplace configuration: Claude Code (`.claude-plugin/`) and Codex
  (`.agents/plugins/`), both pointing at the same plugin directory.
- Standalone installation documentation for user and project scopes on both
  hosts.
- Offline structural test suite and a machine-readable evaluation case
  catalog.
- GitHub Actions workflow that runs the offline tests.

### Notes

- No release date is recorded here until the release is actually published.
- Git tag `v0.1.0` and the commit SHA provide immutable provenance; the
  marketplace metadata itself carries no separate version field unless a
  host requires it.
