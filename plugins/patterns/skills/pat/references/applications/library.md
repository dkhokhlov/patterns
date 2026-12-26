# Library

Guidance for libraries (packages consumed by other code). The public API is
the product; everything else is implementation.

## Public API and boundaries

- Keep the public surface small and documented. A library with a few clear
  functions is easier to maintain and adopt than one that exposes every
  internal type.
- Separate public from private: exported modules or headers vs internal
  (`_`-prefixed, package-private, `internal/`, detail namespaces). Do not
  export implementation types through the public API.
- Write the public API for callers who do not know your internals. Document
  preconditions, invariants, errors, and ownership of any returned resource.

## Version and ABI compatibility

- Follow semantic versioning. A breaking change to the public API requires a
  major bump; internal changes do not.
- For compiled libraries with a stable ABI, isolate unstable layouts behind
  opaque handles or PIMPL. Track ABI breaks explicitly.
- Document the supported language/runtime version range. Do not drop a version
  without a deprecation cycle where downstream depends on it.

## Dependency footprint

- Minimize runtime dependencies. Every dependency is a maintenance, security,
  and compatibility cost the caller inherits. Justify each one.
- Avoid optional dependencies that change behavior silently; feature-flag them
  explicitly.

## Tests and examples

- Unit-test the public API against its documented contract. Integration-test
  with realistic caller patterns.
- Provide runnable examples for non-trivial APIs. Examples double as
  documentation and as a smoke test that the public surface compiles.
- Do not include an application/service layer the library does not need.

## Failure modes

- Leaking implementation types into the public API, then being unable to
  change them.
- Breaking semantics or ABI in a patch release.
- A dependency tree that dwarfs the library itself.

## References

- `references/api.md` for contracts, versioning, and compatibility.
- `references/design.md` for information hiding and public interfaces.
- `references/languages/*` for language-specific packaging conventions.
- <https://semver.org/> — semantic versioning for public compatibility.
- <https://rust-lang.github.io/api-guidelines/> — library API design guidelines (Rust, broadly applicable).
- <https://abseil.io/tips> — API and ABI design tips.
