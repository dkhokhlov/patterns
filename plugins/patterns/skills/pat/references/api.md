# API

Contracts between a provider and its callers, whether library, HTTP/RPC
service, or binary/ABI boundary. Universal principles live in `SKILL.md`.

## Contracts, types, invariants

- Define the contract in types where the language allows. A type that makes
  an invalid state unrepresentable replaces a paragraph of documentation.
- Document preconditions, postconditions, and invariants a type cannot
  express. Document ownership and lifetimes where they matter (C/C++, Rust
  borrows, resource handles).
- Keep the contract stable across versions; changing it is a breaking change.

## Boundary validation

- Validate at the boundary; fail fast with a clear error. Internal code
  trusts its own invariants and does not re-validate.
- Translate external input into domain types immediately; do not let raw
  request or wire types flow into domain logic.

## Compatibility and versioning

- Follow semantic versioning for libraries. For services, version the public
  contract explicitly (URL path, header, or schema version).
- Make breaking changes deliberate and documented. Prefer additive changes
  (new optional fields, new endpoints) over breaking ones.
- Deprecate before removing where downstream depends on the surface. A
  deprecation cycle is part of the contract.

## Errors

- Return errors in a stable, documented shape. Distinguish client errors from
  server errors; do not leak internal stack traces to callers.
- Use error codes or typed errors that callers can branch on, not free-form
  strings.
- Document which errors a caller should expect and which are unexpected.

## Pagination, idempotency, serialization

- Paginate list endpoints with a stable, documented token (cursor preferred
  over offset where the underlying set changes). Document the ordering
  guarantee.
- Make mutating endpoints idempotent where the caller may retry. Use an
  idempotency key or a natural key. Document the contract.
- Choose a stable serialization format. Avoid leaking language-specific types
  (e.g. Python `datetime`, Java `BigDecimal`) directly into a cross-language
  wire format.

## Public API and ABI

- For a library, the public API is the exported surface. For a compiled
  library, the ABI is the binary contract: struct layouts, calling
  conventions, symbol visibility.
- Isolate ABI behind opaque handles or a C-style boundary where stability
  matters. See `references/applications/library.md`.

## Anti-patterns

- A wide public interface that forces callers to know internals.
- Breaking changes in a patch release.
- Untyped wire data flowing into domain logic.
- Error responses that reveal sensitive internals.

## References

- `references/applications/library.md` and `references/applications/web-service.md`.
- `references/data.md` for persistence contract concerns.
- `references/design.md` for interface design.
- <https://www.hyrumslaw.com/> — Hyrum's law: observable behavior becomes interface.
- <https://martinfowler.com/articles/richardsonMaturityModel.html> — REST maturity and contract granularity.
- <https://swagger.io/specification/> — OpenAPI contract specification.
