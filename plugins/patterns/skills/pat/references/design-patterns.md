# Design patterns

A compact catalog of established patterns. Each entry gives intent, when to
use, a simpler alternative, trade-offs, and a language-native form. Patterns
are tools, not requirements. Do not apply one without an observable need.

## How to read an entry

- Intent: the actual problem the pattern addresses.
- Use when: observable criteria, not "it is well-known".
- Prefer instead: the simpler or built-in mechanism when the full pattern is
  not justified.
- Trade-offs and avoid when.
- Language-native form where relevant; no forced object-oriented shape.

## Creational

### Factory
- Intent: construct objects without exposing the construction logic to the
  caller.
- Use when: construction varies by input or needs validation, and the caller
  should not know the concrete type.
- Prefer instead: a direct constructor when there is one type and one path.
- Language-native: a function that returns an interface/trait/protocol; a
  `build()` method; in Rust a function returning `impl Trait`.

### Builder
- Intent: construct a complex object step by step.
- Use when: an object has many optional parts and a telescoping constructor
  would be unreadable.
- Prefer instead: named/keyword arguments, default parameters, or a config
  struct when the language supports them.
- Trade-off: a builder for two fields is noise.

### Dependency Injection
- Intent: supply a dependency from outside so it can be substituted.
- Use when: a component needs to substitute a dependency for testing or for
  alternate deployments.
- Prefer instead: construct the dependency at the call site when substitution
  is never needed.
- Language-native: pass a trait/interface/protocol/function value as a
  parameter; wire at the composition root.

## Structural

### Adapter
- Intent: make an existing interface fit a target interface the caller expects.
- Use when: you cannot change the source interface but must meet a target
  contract.
- Prefer instead: change the source interface when you own it.
- Note: one adapter is a hypothetical seam; two adapters sharing an interface
  make a real seam.

### Facade
- Intent: a narrow interface over a broader subsystem.
- Use when: a subsystem has many entry points and callers want one.
- Prefer instead: use the subsystem directly when callers need only one of its
  parts.

### Decorator
- Intent: wrap a component to add behavior without changing its interface.
- Use when: behavior (logging, caching, retry) is orthogonal to the core
  logic.
- Prefer instead: a function wrapper or middleware where the language idiom
  provides it.

### Composite
- Intent: treat a group and a single item uniformly.
- Use when: a tree structure has uniform operations on leaves and branches.
- Prefer instead: a list of items when nested composition is not real.

### Proxy
- Intent: control access to a component (lazy load, access control, remote).
- Use when: access control or deferred construction is required.
- Prefer instead: the direct reference when no access control is needed.

## Behavioral

### Strategy
- Intent: select an algorithm at runtime.
- Use when: algorithms are genuinely interchangeable.
- Prefer instead: a direct conditional when there is no real variability.
- Language-native: a function pointer (C), a callable/template (C++), a
  callable (Python), a trait/closure (Rust), a function type (TS), an
  interface/function value (Go), a functional interface (Java), a function or
  trait (Scala).

### Observer / publish-subscribe
- Intent: notify dependents of state changes.
- Use when: multiple consumers must react to one source and direct coupling
  is undesirable.
- Prefer instead: a direct call when there is one consumer.
- Distinguish: Observer is synchronous and usually in-process;
  publish-subscribe routes through a broker and decouples timing.

### Command
- Intent: encapsulate a request as an object/value.
- Use when: requests must be queued, logged, undone, or replayed.
- Prefer instead: a function value when undo and replay are not needed.

### State
- Intent: change behavior as internal state changes.
- Use when: an object has state-specific behavior that does not fit a switch.
- Prefer instead: an enum and a switch when states are few and stable.

### Iterator
- Intent: traverse a collection without exposing its representation.
- Use when: a custom collection needs uniform traversal.
- Prefer instead: the language's iterator/iterable protocol where it exists.

### Chain of Responsibility
- Intent: pass a request along a chain until a handler acts.
- Use when: a set of handlers may or may not handle a request, and the caller
  should not know which.
- Prefer instead: a direct dispatch when the handler is known.

## Application and data

- Transaction Script, Domain Model, Repository, Data Mapper, Unit of Work,
  Service Layer: see `references/data.md` and `references/applications/web-service.md`.
  Apply these when persistence or transaction consistency genuinely demands
  them; do not layer them onto a service that does simple CRUD.

## Architectural

- Modular monolith, layering, ports and adapters: see `references/architecture.md`.

## Distributed

- Retry, idempotent operation, circuit breaker, backpressure, outbox: see
  `references/distributed-systems.md`. Use only where a real delivery or
  consistency problem exists.

## Conditional and risky patterns

- Singleton: mainly a conditional pattern. Risks: global mutable state, hidden
  dependencies, lifecycle and testability problems. Prefer dependency
  injection and explicit ownership.
- Abstract Factory, CQRS, event sourcing, microservices: do not apply
  speculatively. Add only when a concrete task demands them and the
  trade-off is recorded.

## References

- Design Patterns (Gamma, Helm, Johnson, Vlissides): cited for intent and
  naming; not copied.
- Patterns of Enterprise Application Architecture (Fowler): https://martinfowler.com/eaaCatalog/
- `references/design.md` for when a pattern is justified.
