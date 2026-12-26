# Testing

Test observable behavior at the scope the change affects. Use the project's
existing framework and stable baseline; do not introduce a new framework.

## Scope and kinds

- Unit: test one unit of logic in isolation. Fast, deterministic, no external
  dependencies.
- Integration: test the wiring of several units, often with a real database or
  a close equivalent. Slower; run in a separate suite.
- Contract: test that a provider and consumer agree on an interface. Useful at
  service or library boundaries.
- Regression: a test that reproduces a fixed bug so it cannot return.
- End-to-end: test a full user path through the real system. Slow and brittle;
  use sparingly for critical paths.

## What to test

- Test observable behavior, not implementation details. A test that breaks
  when you refactor without changing behavior is testing the wrong thing.
- Test boundary cases: empty input, single element, maximum size, off-by-one,
  null/None/absence where the contract allows it.
- Reproduce a bug where practical: a failing test that reproduces it, then the
  fix that turns it green.
- Determinism: a test that sometimes fails is worse than no test. Mock time
  and external I/O; use fixed seeds for randomness.

## What not to do

- Do not weaken a test to make it pass. If the behavior changed, update the
  test deliberately; do not delete the assertion.
- Do not write meaningless tests ("asserts the object is not null" and nothing
  else).
- Do not mock internal logic you own; mock the external world at the boundary.
- Do not test private implementation; test through the public API.

## Existing framework and baseline

- Use the project's runner (pytest, JUnit, `go test`, Mocha, Jest, cargo test,
  sbt test). Do not introduce a new one without reason.
- Keep the suite green. A failing test on the baseline is fixed before new work.
- Run the whole suite, not just the file you touched, when the change may cross
  boundaries.

## Verification of a change

- The closest meaningful check: a unit test for the changed behavior, plus the
  existing suite.
- For a refactor, the same tests pass before and after. For a bug fix, a new
  test reproduces the bug and then passes.
- For concurrency, run with the race detector or TSan where available.

## References

- `references/refactoring.md` for characterization tests and the baseline.
- `references/concurrency.md` for race testing.
- `references/code.md` for function boundaries that make testing easy.
- <https://martinfowler.com/bliki/TestPyramid.html> — test pyramid and layering.
- <https://testing.googleblog.com/> — Google testing on the toilet: test discipline.
