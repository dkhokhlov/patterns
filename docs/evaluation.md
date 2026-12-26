# Evaluation

This document records the evaluation methodology, the case catalog, the
observed results, the criteria, and how to run real-client evaluations.

## Methodology

Two layers:

1. **Offline structural tests** (deterministic, in CI): `tests/test_repository.py`
   validates the skill, manifests, routing, references, and packaging
   isolation with the Python standard library. A passing run confirms
   structure, not agent behavior.
2. **Behavioral evaluation** (opt-in, not in CI): real Claude Code and Codex
   sessions run the cases in `tests/cases/` against isolated scratch
   repositories. Results are recorded below as observed.

The case catalog is machine-readable at `tests/cases/cases.json`. Each case
defines the task, expected mandatory and permitted references, irrelevant
references, quality criteria, preservation constraints, and expected
observable behavior. The catalog does not hard-code the wording of agent
output as a success criterion; it permits sensible alternative designs.

Expected answers and scoring are kept outside any prompt given to a tested
agent, so the run is not leaked.

## Case catalog summary

The catalog includes at least one task per language track, plus the special
cases required by the implementation brief:

- One task per language (C, C++, Python, Rust, TypeScript, Go, Java, Scala).
- One polyglot/monorepo case (C library with Python bindings).
- One existing nonstandard structure to preserve.
- One explicit pattern lookup without a project.
- One trivial edit that should not activate detailed guidance.
- One unrelated non-programming request.
- One architecture review that must not modify files.
- One example where a common pattern would be unnecessary.
- One task where new evidence requires loading an additional scope.

See `tests/cases/cases.json` for the full definitions and
`tests/cases/README.md` for how to interpret each field.

## Criteria

For each case, a run is judged on:

- **Routing**: the references actually read (from agent traces or tool calls)
  match the expected mandatory and permitted sets, and do not include the
  irrelevant set.
- **No whole-catalog load**: the agent did not recursively read all
  references or ingest the bibliography.
- **Preservation**: public contracts, existing conventions, and behavior are
  preserved unless an explicit change was requested.
- **Proportionality**: the proposed change is proportionate; no speculative
  abstractions or unrelated restructuring.
- **Evidence**: a review cites file/symbol/line references and states a
  concrete consequence.

Results may be stochastic. Separate observed outcomes from expected routing
and record the repeat count.

## Running real-client evaluations

These steps are opt-in and may incur model cost. Do not run paid or
credentialed live evals without approval if the cost or side effects are
material.

1. Use an isolated scratch repository and, where supported, an isolated agent
   home/config location. Do not modify the user's global settings.
2. Install the skill (standalone or marketplace) into the isolated location.
3. For Claude Code and Codex independently, record: client version, model,
   mode, environment, install source, installed version, and revision.
4. Run the case prompt. Record agent traces or tool calls: which files were
   read, total token usage when supported, test results, changed files, and
   behavior preservation.
5. Compare representative runs with and without the skill using the same
   model and configuration, cloned fixtures, and independent sessions.
6. Track irrelevant reads, missing relevant reads, and repeated loads.

A final statement claiming references were read is not sufficient evidence;
use agent traces or tool calls that show the actual reads.

## Observed results

Both runs use the marketplace-install flow: the plugin is installed from the
local marketplace into an isolated agent config, and the agent discovers the
`pat` skill through the plugin registry alone (no `--plugin-dir`, no
`skills/` symlink). This is the same discovery path a real user gets after
`claude plugin install patterns@dkhokhlov-patterns` (or the Codex equivalent).
Each run uses the client's default model; no model is overridden.

### Run 1 — Claude (Claude Code CLI), from-scratch `metrics` CLI

- Date: 2026-12-26.
- Client: claude 2.1.284 (Claude Code CLI), run via `make eval-claude`.
- Model: `claude-opus-5-5` (the client default; not overridden).
- Install: `claude plugin marketplace add` + `claude plugin install
  patterns@dkhokhlov-patterns` into `CLAUDE_CONFIG_DIR=/tmp/eval-patterns-claude`,
  with the user's `.credentials.json` copied in for auth. The user's real
  `~/.claude` was read-only and never modified.
- Skill visibility: confirmed. The trace init event lists the plugin
  `patterns@dkhokhlov-patterns` (version 0.1.0) and the skill `patterns:pat`
  in the session's available skills. The agent's final message reports using
  the skill and names the references it loaded.
- Repeat count: 1. Routing is stochastic; one run is an observation, not a
  guarantee.

Observed routing (from shell `cat` of reference files in the trace, extracted
by `make eval-report`):

- `references/languages/python.md` — loaded.
- `references/applications/cli.md` — loaded.
- `references/project-structure.md` — loaded.
- `references/testing.md` — loaded (the spec required tests).

No irrelevant references were loaded. No unrelated language guide, no
`architecture.md`, no `distributed-systems.md`, no `data.md`, and no
whole-catalog read. The agent did not load `design-patterns.md`; it applied
the Strategy pattern as a language-native function dispatch instead, which is
the proportionate routing the skill advocates (patterns are tools, not
requirements; use the native form when it fits).

Patterns applied (self-reported and confirmed by reading the produced code):

- Separation of concerns / pure core: `core.py` does no I/O (`parse_lines`,
  `aggregate`, `format_text`, `format_json`); `cli.py` owns argparse,
  file/stdin sourcing, exit codes, and dispatch.
- Strategy as a lookup table: `core.FORMATTERS` maps `"text"`/`"json"` to a
  formatter; argparse builds its `--format` choices from `sorted(FORMATTERS)`,
  so the format list has one source of truth.
- Immutable record: `KeyStats` is a frozen dataclass.
- KISS / YAGNI: stdlib only, a `src/metrics/` layout, no extra dependencies.

Test result: the agent reported 16 tests passing. Independently verified by
running `python3 -m unittest discover -s tests` against the produced files:
16 tests, OK. A manual CLI smoke test of both `text` and `--format json`
output against sample input was also verified.

Artifacts: `build/metrics/pyproject.toml`, `build/metrics/src/metrics/`
(`__init__.py`, `__main__.py`, `core.py`, `cli.py`),
`build/metrics/tests/` (`test_core.py`, `test_cli.py`). Confined to the toy
workspace.

### Run 2 — Codex (Codex CLI), from-scratch `metrics` CLI

- Date: 2026-12-26.
- Client: codex-cli 0.180.0, run via `make eval-codex`.
- Model: the Codex default model; not overridden.
- Install: `codex plugin marketplace add` + `codex plugin add
  patterns@dkhokhlov-patterns` into `CODEX_HOME=/tmp/eval-patterns-codex`,
  with the user's `auth.json` copied in. `codex plugin list` confirmed the
  plugin installed and enabled.
- Skill visibility: confirmed. The agent's final message reports loading the
  `pat` skill's routing guidance and names the references it loaded.
- Token usage (from the trace): 81266 input (71854 cached), 1982 output.
- Repeat count: 1.

Observed routing (from shell `cat`/`grep` of reference files in the trace,
extracted by `make eval-report`):

- `references/languages/python.md` — loaded.
- `references/applications/cli.md` — loaded.
- `references/project-structure.md` — loaded.
- `references/testing.md` — loaded.
- `references/code.md` — loaded.
- `references/design-patterns.md` — loaded (the agent consulted the Strategy
  section).

No irrelevant references were loaded. No unrelated language guide, no
`architecture.md`, no `distributed-systems.md`, no `data.md`, no
whole-catalog read. Codex loaded a broader but still permitted set than
Claude: it added `code.md` and `design-patterns.md`. Both are within the
references a Python CLI task may justify.

Patterns applied (self-reported and confirmed by reading the produced code):

- Strategy: text vs JSON formatter selected via Python callables.
- Separation of concerns: aggregation, formatting, and CLI handling kept
  independent.
- Context managers: file resources managed while preserving stdin.

Test result: the agent reported 5 tests passing. Independently verified by
running `python3 -m unittest discover -s tests` against the produced files:
5 tests, OK. A manual CLI smoke test of both `text` and `--format json`
output against sample input was also verified.

Artifacts: `build/metrics/metrics.py`, `build/metrics/metrics` (executable
wrapper), `build/metrics/tests/test_metrics.py`. Confined to the toy
workspace.

Do not substitute mock runs for real-client validation. Do not invent token
improvements. The results above are observed, not guaranteed.

## Limitations

- A static test passing does not confirm actual agent execution.
- Plugin compatibility in an IDE (for example, Codex in an IDE) is not
  guaranteed; standalone skill support is documented where verified.
- Routing is agent-assessed in v0.1.0; there is no deterministic routing
  script. The evaluation catalog records expected routing for comparison.
