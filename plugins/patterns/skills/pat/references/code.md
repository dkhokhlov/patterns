# Code-level construction

Decisions an agent makes while writing or reviewing individual functions and
small units. Universal principles live in `SKILL.md`; this file covers
code-level specifics.

## Function boundaries

- One responsibility per function. A function that does X and Y and Z is harder
  to test and name than three functions.
- Keep functions short enough to hold in your head. No hard limit; a function
  that needs a comment to explain its layers is a candidate to split by
  ownership, not by line count.
- Separate pure logic from I/O. A function that computes a result and a
  function that prints it are independently testable.

## Names and types

- Names describe what, not how. `eligible_orders` beats `processed`.
- Use the type system to make invalid states unrepresentable where the language
  allows: enums for variants, newtypes for IDs, options for absence.
- Prefer specific types over strings and ints carrying implicit meaning. A
  `UserId` is clearer than a `string` and cannot be confused with a `ProductId`.

## Error contracts

- Document what a function may throw or return as an error and what it may not.
- Handle errors at the layer that can act on them. Lower layers report; higher
  layers decide.
- Do not swallow errors with empty handlers. Either handle, wrap with context,
  or propagate.
- Fail fast on violated preconditions; a clear assertion near the source beats a
  mysterious crash far away.

## Invariants and comments

- State invariants explicitly where they are non-obvious: ownership, lifetimes,
  thread-safety, nullability.
- Comments explain why, not what. Remove a comment that restates the code. Keep
  a comment that records a constraint, a workaround, or a surprising invariant.
- Keep comments current with the code. A stale comment is worse than none.

## Resource ownership

- Make ownership explicit: who opens, who closes, what lifetime a reference has.
- Use RAII, `with`, `defer`, or `using` to tie cleanup to scope where the
  language provides it.
- Avoid returning raw resources that the caller must remember to free; wrap them
  in a type that cleans up.

## Readability and local correctness

- Order code to read top-down: the caller above the callee, the happy path
  before the edge cases.
- Reduce mutation where it hides state. Prefer returning a new value over
  mutating an argument unless performance forbids.
- Make side effects visible: a function named `get_x` should not write to disk.

## Verification

- The closest meaningful check: type check, compile, the project's tests, or a
  targeted new test for the changed behavior.
- A change with no test and no verification is a claim, not a result.

## References

- Implementation Patterns (Beck): cited for naming and small-scale decisions.
- `references/code-smells.md` for diagnostic signs.
- `references/testing.md` for test discipline.
- <https://refactoring.com/> — code smells and refactoring catalog (Fowler).
- <https://google.github.io/eng-practices/> — Google engineering practices: code construction and review.
