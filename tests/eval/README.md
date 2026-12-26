# Behavioral evaluation harness

Opt-in real-client evaluation for the Patterns skill. Unlike the offline
structural tests (`tests/test_repository.py`), these runs invoke a model and
incur token cost. They are not part of `make ci`.

## Layout

- `metrics/SPEC.md`: the toy project task spec. A from-scratch build of a
  small Python CLI (`metrics`) that naturally pulls in high-frequency
  patterns from the catalog (Strategy for output formats, Factory for
  formatter-by-name, Dependency Injection for testability, Facade for the
  entry point, Decorator for cross-cutting wrappers).
- `prompt.txt`: the prompt given to the agent under test.
- `summarize_trace.py`: extracts routing evidence from a trace. Handles both
  Claude stream-json (`tool_use` blocks) and Codex JSONL
  (`item.completed` / `command_execution` events, where references are read
  via shell `cat`).

## How it works

The harness installs the Patterns plugin from the local marketplace into an
isolated agent config, then runs a real non-interactive agent (plain `claude`
or `codex`, default model) with the `pat` skill discovered through the plugin
registry alone. No `--plugin-dir` and no `skills/` symlink are used: the run
exercises the same discovery path a real user gets after
`claude plugin install patterns@dkhokhlov-patterns` (or the Codex equivalent).

`make eval` (Claude track) does, in order:

1. `eval-install-claude` — create an isolated Claude config at
   `$(EVAL_CLAUDE_CONFIG)` (default `/tmp/eval-patterns-claude`), add the
   local marketplace, install `patterns@dkhokhlov-patterns`, and copy the
   user's `~/.claude/.credentials.json` into it for authentication. The
   user's real `~/.claude` is read-only here and never modified.
2. `eval-setup` — `eval-clean` wipes `build/`, then `tests/eval/metrics/` is
   copied into `build/metrics/`.
3. Run plain `claude --print --output-format stream-json` from
   `build/metrics/` with the isolated config and `--permission-mode
   bypassPermissions`, capturing the trace to
   `build/metrics/.eval-claude.jsonl`.

`make eval-codex` runs the Codex track: `eval-install-codex` creates
`$(EVAL_CODEX_CONFIG)` (default `/tmp/eval-patterns-codex`), adds the
marketplace, installs the plugin, and copies `~/.codex/auth.json`; then
`codex exec --json --sandbox workspace-write --approvals-reviewer auto_review`
runs from `build/metrics/`, capturing the trace to
`build/metrics/.eval-codex.jsonl`.

The trace is the evidence of routing: `make eval-report` extracts the
references the agent actually loaded (Read tool calls for Claude, shell `cat`
of `references/...` for Codex) versus the self-report in the agent's final
message. Per `docs/evaluation.md`, the trace is authoritative; the
self-report is not.

## Prerequisites

- `claude` (Claude Code CLI) on PATH; `$(CLAUDE_BIN)` (default `claude`).
- `codex` (Codex CLI) on PATH; `$(CODEX_BIN)` (default `codex`).
- The user is logged in to both (`~/.claude/.credentials.json` and
  `~/.codex/auth.json` exist). The install step copies these into the
  isolated configs; the real configs are never written to.
- The Claude run uses `bypassPermissions` and the Codex run uses a
  `workspace-write` sandbox so each can write files and run tests
  autonomously. Confirm confinement with `git status` afterward.
- Note: when `CODEX_HOME` is under `/tmp`, Codex prints a benign warning
  that it cannot create PATH helper aliases. It proceeds and the plugin is
  discovered; the warning does not affect the run. Set
  `EVAL_CODEX_CONFIG` to a directory outside `/tmp` to silence it.

## Variables

- `EVAL_CLAUDE_CONFIG`, `EVAL_CODEX_CONFIG` — isolated agent config dirs.
- `EVAL_PROJ` — toy project path (default `$(PATTERNS_HOME)/build/metrics`).
- `EVAL_TRACE` — trace path for `eval-report` (default the Claude trace;
  override with `make eval-report TRACE=build/metrics/.eval-codex.jsonl`).
- `CLAUDE_BIN`, `CODEX_BIN` — agent binaries.
- `MARKETPLACE`, `MKT_SOURCE` — marketplace name and local source path.

## Recording results

After a run, record observed routing, patterns applied, test result, client
version, model, and repeat count in `docs/evaluation.md` under
"Observed results". Do not invent results.
