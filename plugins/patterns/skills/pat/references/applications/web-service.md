# Web service

Guidance for HTTP or RPC services. Prefer a modular monolith by default;
choose layering or microservices only under concrete constraints.

## Boundaries

- Request boundary: parse, validate, and authenticate at the edge. Translate
  transport types into domain types immediately; do not let framework request
  objects leak into domain logic.
- Domain/application behavior: the core logic, framework-free and unit-testable.
- Persistence and external dependencies: behind interfaces the domain can call,
  with real adapters wired at the composition root.
- Keep one direction of dependency: edges -> domain -> ports; adapters implement
  ports. Do not let the domain import the framework or the database driver.

## Validation, auth, errors

- Validate at the boundary; fail fast with a clear error contract. Distinguish
  client errors (4xx) from server errors (5xx).
- Authenticate and authorize at the edge where the framework supports it.
  Document the model. Do not roll custom crypto; use established primitives.
- Return errors in a stable, documented shape. Keep error messages free of
  sensitive internals.

## Timeouts, idempotency, limits

- Set timeouts on every outbound call and on request handling. An unbounded
  call blocks a worker and can cascade.
- Make mutating endpoints idempotent where the caller may retry. Document the
  contract.
- Bound request size, concurrency, and queue depth. Reject overload early
  rather than slowing to a halt.

## Testing

- Unit-test domain logic without the framework or database. Integration-test
  the wiring with the real database or a close equivalent. Contract-test
  public endpoints.
- Test the error paths: bad input, auth failure, dependency failure, timeout.

## Proportionality

- A simple CRUD service does not need DDD, Clean Architecture, or a microservice
  split. Add structure when complexity, team size, or deployment constraints
  demand it, and document why.

## Failure modes

- Domain logic coupled to the framework, untestable without HTTP.
- Missing timeouts cascading into outages.
- Unvalidated input reaching the database.

## References

- `references/architecture.md` for modular monolith and ports/adapters.
- `references/api.md` for HTTP/RPC contracts.
- `references/data.md` for persistence boundaries.
- `references/distributed-systems.md` when the service is part of a larger system.
- <https://12factor.net/> — service configuration and deployment factors.
- <https://martinfowler.com/articles/microservices.html> — service boundaries and modular monolith context.
