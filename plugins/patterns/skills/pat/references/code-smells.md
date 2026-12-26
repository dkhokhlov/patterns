# Code smells

Diagnostic signs, not rules. A smell is a reason to look, not an automatic
command to change. Use evidence: cite the lines, explain the consequence,
propose a proportionate change.

## Duplication

- Duplicated knowledge: the same decision, constant, or formula in two places
  that must change together. This is a real defect.
- Coincidental similarity: similar lines that change independently. Extracting
  them prematurely couples unrelated code. Three independent callers are the
  trigger to extract, not two similar lines.

## Coupling

- A module that changes for many unrelated reasons (low cohesion, high
  coupling).
- A change that ripples through many modules. Track the rippling path; the
  boundary that leaks is the one to fix.
- Circular dependencies between modules: usually a missing abstraction or a
  misplaced responsibility.

## God object or module

- One unit owns many unrelated responsibilities. It grows on every change and
  is hard to test. Split by ownership and rate of change, not by an arbitrary
  size.

## Feature envy

- A method that reads another module's data more than its own. The behavior
  likely belongs with the data it envies. Move it.

## Long parameter lists

- A function with many parameters usually signals a missing concept. Group
  related parameters into a small type, or move the function to the object
  that has the data.

## Dead code

- Unreachable code, commented-out blocks, unused imports and variables. Remove
  what your change orphaned. Mention pre-existing dead code; do not delete it
  unless asked.

## Shallow forwarding layers

- Modules or layers that only delegate and hide nothing. A deletion test asks
  whether removing them would concentrate complexity in a better place or
  merely move it. If it only moves, the smell is elsewhere.

## Hidden side effects

- A function named for a query that also writes, logs, or sends. Side effects
  in a query break callers and tests. Make them visible in the name or split
  the function.

## Swallowed errors

- Empty catch/except blocks, ignored return codes, dropped errors. Either
  handle, wrap with context, or propagate. A swallowed error becomes a
  mystery bug later.

## Weak contracts

- Public functions with undocumented preconditions, unvalidated inputs, or
  return types that allow invalid states. Tighten the contract or document it.

## Evidence over limits

- No arbitrary method length, file length, or argument count is a smell by
  itself. A 400-line module with one clear owner is healthier than four
  100-line modules that forward to each other.
- Cite the consequence: "this change ripples to three modules because X owns
  both," not "this function is long."

## References

- Refactoring (Fowler): https://martinfowler.com/books/refactoring.html
- `references/design.md` for module depth and the deletion test.
- `references/refactoring.md` for behavior-preserving fixes.
