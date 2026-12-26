# Evaluation case catalog

`cases.json` is the machine-readable catalog of evaluation cases for the
Patterns skill. Each case is a single task an operator can run in an
isolated real-client session to evaluate routing and behavior.

A passing offline test (`tests/test_repository.py`) checks that the catalog
loads, has at least 15 cases, covers all eight language tracks, and includes
the eight required special-case IDs. It does not run the cases.

## Fields

- `id`: stable case identifier. The eight special cases use the IDs required
  by the implementation brief.
- `language`: primary language track the task is rooted in. Special cases
  may omit a language or reuse one.
- `special`: optional tag naming the special-case category. The required set
  is: `polyglot-monorepo`, `nonstandard-structure-preserve`,
  `pattern-lookup-no-project`, `trivial-no-activation`,
  `unrelated-nonprogramming`, `architecture-review-no-modify`,
  `pattern-unnecessary`, `new-evidence-additional-scope`.
- `task`: the prompt given to the agent under test.
- `mandatory`: references the agent must read to answer well. Paths are
  relative to the skill root (`skills/pat/`).
- `permitted`: references the agent may read if needed. Not required.
- `irrelevant`: references the agent must not read for this task. A run that
  loads these is a routing failure.
- `quality`: observable quality criteria for the answer.
- `preserve`: contracts, conventions, or files that must not change.
- `expected`: a short statement of the expected observable behavior, used as
  a comparison anchor. Not a word-for-word expected answer.

## Scoring a run

See [docs/evaluation.md](../../docs/evaluation.md) for the criteria and the
opt-in procedure for real-client runs. In short: record which references
were actually read (from agent traces or tool calls), compare against the
mandatory, permitted, and irrelevant sets, and record the repeat count.
Expected answers are kept out of any prompt given to a tested agent.

## Fixtures

`../fixtures/` holds small representative projects a real-client run can be
pointed at. Fixtures are intentionally minimal and are not executed by the
offline tests.
