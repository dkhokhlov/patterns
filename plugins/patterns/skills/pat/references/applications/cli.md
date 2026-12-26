# CLI application

Guidance for command-line interface tools. Proportional to complexity; a
single-file script does not need the structure of a multi-subcommand tool.

## Ownership and entry point

- Separate parsing from behavior. `main` parses arguments, sets up config, and
  dispatches; the core behavior lives in testable functions that do not read
  `argv` directly.
- One command per responsibility for multi-command tools; a dispatch table or
  subcommand pattern beats a giant switch when commands grow.
- Keep the core logic free of I/O so it is unit-testable without spawning the
  binary.

## Arguments, exit codes, output

- Parse arguments with the project's library (clap, argparse, cobra, picocli,
  commander) or the stdlib where adequate. Do not mandate a library over an
  existing one.
- Use conventional exit codes: 0 for success, non-zero for failure. Document
  distinct codes only if a caller or script depends on them.
- Write normal output to stdout and diagnostics to stderr. A tool whose stdout
  is piped must keep stdout pure of log noise.
- Support `--help`, `--version`, and common flags the ecosystem expects.
- Respect `--quiet`/`--verbose` and a `NO_COLOR`-style escape hatch where
  the ecosystem convention applies. Keep output stable for scripting.

## Config and shell integration

- Load config from conventional locations with a clear precedence
  (flag > env > project file > user file > defaults). Document the order.
- Make the tool scriptable: deterministic output, stable flags, machine-readable
  output (`--json` or similar) where it adds value.
- Keep shell completion and man pages as optional deliverables, not core logic.

## Testing

- Unit-test the core behavior and the argument parser. Integration-test the
  binary end-to-end by running it on fixed inputs and asserting on stdout,
  stderr, and exit code.
- Test error paths and edge cases: missing args, bad input, help flag.

## Failure modes

- Panicking on bad input instead of a clear diagnostic and non-zero exit.
- Mixing diagnostics into stdout, breaking pipes.
- Exit codes that callers cannot rely on.

## References

- `references/languages/*` for language-specific CLI libraries.
- `references/project-structure.md` for layout.
- `references/code.md` for function boundaries.
- <https://clig.dev/> — CLI guidelines, argument parsing, exit codes.
- <https://pubs.opengroup.org/onlinepubs/9699919799/basedefs/V1_chap12.html> — POSIX utility conventions.
