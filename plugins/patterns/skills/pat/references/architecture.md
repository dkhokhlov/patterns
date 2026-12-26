# Architecture

System-level structure: how modules and services relate, dependency
direction, and when heavier patterns are justified. Universal principles live
in `SKILL.md`.

## Default: modular monolith

- Start with a modular monolith: one deployable unit, internal modules with
  clear boundaries and ports. This is simple to build, test, deploy, and
  reason about.
- Add structure when complexity, team size, or deployment constraints demand
  it, and document the constraint that justifies it. Do not start with
  microservices.

## Layering

- Layering separates concerns by abstraction level: edges (transport), domain
  (logic), ports (interfaces for external dependencies). Dependency points
  inward: edges depend on domain; domain depends on ports, not on adapters.
- Keep each layer replaceable. If the domain imports the framework or the
  database driver, the layering is broken.

## Ports and adapters

- A port is an interface the domain defines for an external dependency. An
  adapter implements it for a specific technology. Adapters are wired at the
  composition root, not imported by the domain.
- Use ports and adapters where the domain genuinely benefits from
  substitutable external dependencies. A script that talks to one file does
  not need a port.

## Module and dependency direction

- Depend on stable abstractions; invert dependencies that would otherwise
  couple the domain to a framework or a concrete adapter.
- Avoid circular dependencies between modules. A cycle usually means a missing
  abstraction or a misplaced responsibility.

## DDD and complex domains

- Use domain-driven design techniques (ubiquitous language, aggregates,
  bounded contexts) when the domain is genuinely complex and the team will
  invest in modeling it. Do not impose DDD on a CRUD service with simple rules.
- Model the domain in types and invariants. Keep the model framework-free.

## Microservices

- Choose microservices only under concrete deployment, scaling, or team
  boundary constraints. Each service pays a cost in network failure modes,
  operational complexity, and consistency challenges.
- When splitting, split along a real boundary: a team ownership line or a
  change-rate line, not an arbitrary entity grouping.

## Trade-offs

- Every architectural choice trades simplicity for a capability. Record the
  decision and its reason in the project's decision log where one exists. Do
  not impose a decision without recording why.

## Anti-patterns

- Microservices for a single team with no scaling constraint.
- A "clean architecture" with five layers for a service that does CRUD.
- Framework types in the domain core.
- Circular module dependencies.

## References

- Fowler, software architecture: https://martinfowler.com/architecture/
- `references/design.md` for module depth and seams.
- `references/distributed-systems.md` for cross-service concerns.
- `references/project-structure.md` for layout.
