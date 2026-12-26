# Design (modules and interfaces)

Module-level design: cohesion, coupling, information hiding, dependencies,
and public interfaces. Universal principles live in `SKILL.md`.

## Cohesion and coupling

- High cohesion: a module's parts serve one purpose. Low cohesion shows as a
  module that must change for unrelated reasons.
- Low coupling: a module's changes affect few others. High coupling shows as
  changes that ripple. Distinguish coupling of stable interfaces (healthy)
  from coupling of implementation details (unhealthy).
- Group by ownership and rate of change, not by kind. Two types that change
  together belong together; two similar types that change separately may stay
  separate.

## Deep modules and information hiding

- A deep module has a simple interface that hides substantial implementation.
  A shallow module has an interface as complex as its implementation, adding
  indirection without hiding anything (Ousterhout).
- The interface is the test surface: a small interface is easy to test and
  substitute; a wide interface forces every caller to know everything.
- Hide what changes behind what is stable. Keep design decisions inside the
  owning module; expose only what callers need.

## Seams and adapters

- A seam is a place where behavior can be varied without editing the call site
  (Feathers). One adapter is a hypothetical seam; two adapters that share an
  interface make a real seam. Do not extract an interface for a single
  implementation unless a second is expected or testing needs it.
- Use a deletion test for a suspected shallow module: would removing it
  concentrate complexity in a better place, or merely move it? If it only
  moves, the module is not the problem.

## Designing an interface

- Design an interface more than once when the shape is uncertain: sketch two or
  three sharply different shapes (minimal, caller-optimized, ports-and-adapters)
  and compare their consequences before choosing. This is cheaper than
  rewriting after a wrong first guess.
- Make the interface the smallest thing that satisfies the caller. Every extra
  parameter or method is a future constraint.
- Prefer immutability and return values over mutation through references,
  unless performance or the language idiom dictates.

## Dependencies and extension points

- Depend on stable abstractions (interfaces, protocols) over concrete
  implementations. Invert the dependency direction where it removes a cycle or a
  framework coupling.
- Add an extension point only when a second implementation is real or genuinely
  expected. Speculative interfaces are cost without benefit (YAGNI).
- Composition over inheritance where it gives simpler, flexible contracts.

## Side effects and domain modeling

- Track side effects explicitly where the language or ecosystem provides it
  (effect types, `IO`, `async`). Where it does not, document them.
- Model the domain in types where the domain is genuinely complex. Do not
  impose a domain model on a CRUD service that does not need one.

## Anti-patterns

- Shallow forwarding modules that only delegate and hide nothing.
- Interfaces extracted for a single implementation.
- God modules that own unrelated responsibilities.
- Hidden side effects in functions named for queries.

## References

- A Philosophy of Software Design (Ousterhout): deep modules.
- Working Effectively with Legacy Code (Feathers): seams.
- `references/architecture.md` for system-level structure.
- `references/code-smells.md` for diagnostic signs.
- <https://martinfowler.com/articles/injection.html> — dependency injection and inversion of control.
- <https://wiki.c2.com/?SoftwareDesign> — software design principles and heuristics.
