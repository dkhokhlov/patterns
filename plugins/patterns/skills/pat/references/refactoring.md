# Refactoring

Behavior-preserving change. The contract is: the tests pass before and after,
and no public behavior changes unless the change is explicitly requested.

## Stable baseline first

- Run the existing tests before refactoring. A red baseline means fix the
  failure first, not refactor on top of it.
- If the behavior is untested, write characterization tests that pin the
  current observable behavior before changing structure (Feathers). These tests
  are not a specification; they record what currently happens.
- If you cannot test the behavior, identify a seam: a place where you can
  substitute a dependency without editing the call site. Introduce a seam to
  make the behavior testable, then refactor.

## Incremental, behavior-preserving steps

- One step at a time: extract a function, run tests; move a method, run tests;
  rename, run tests. Each step is small and reversible.
- Prefer extraction over rewriting. Rewriting a module in place silently
  changes behavior and loses the baseline.
- Move behavior to the owner that has the data it uses. This reduces coupling
  and feature envy together.

## Seams and dependency changes

- Introduce an interface at a seam to substitute a dependency for testing or
  for a new implementation. One adapter at a seam is hypothetical; two makes
  it real.
- Change a dependency direction by inverting it through a port when a cycle or
  a framework coupling must go. Do this in a separate step from behavior
  changes.

## Migration of callers

- When a public interface changes, migrate callers incrementally. Keep the
  old path working alongside the new until callers move, then remove the old
  path in a final step.
- Do not strand callers on a removed path. A breaking change without a
  migration path is a silent defect for downstream.

## No stealth rewrites

- A refactor that also changes behavior is not a refactor. Split it: refactor
  to the same behavior, then change behavior in a separate, reviewable step.
- Do not rename, reformat, and restructure adjacent code that the task did not
  touch. Surgical changes only.

## Verification

- The project's tests are the primary check. Run them before and after every
  step.
- Where tests do not cover the changed behavior, add a targeted test. A
  refactor that cannot be verified is a guess.

## Anti-patterns

- Big-bang rewrites dressed as refactors.
- Changing public contracts without a migration path.
- Refactoring on a red baseline.
- "Improving" adjacent code while refactoring.

## References

- Refactoring (Fowler): https://martinfowler.com/books/refactoring.html
- Working Effectively with Legacy Code (Feathers): seams, characterization.
- `references/code-smells.md` for what to refactor.
- `references/testing.md` for the baseline.
