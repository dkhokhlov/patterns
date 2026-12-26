# Rust

Guidance for Rust. Prefer the language's ownership and type system over
imported patterns from other languages.

## Detection and versions

- Files: `.rs`. Markers: `Cargo.toml`, `Cargo.lock`, workspace `Cargo.toml`
  with `[workspace]` members.
- Track the edition (`[package].edition` or `[workspace].edition`): 2021 or
  2024. Do not use features beyond the configured edition without reason.
- Track the MSRV (minimum supported Rust version) where the project declares it.

## Crate, module, workspace boundaries

- A crate is the compilation unit; modules partition a crate. Workspaces group
  related crates that share a lockfile.
- Conventional layout: `src/lib.rs` (library root), `src/main.rs` (binary root),
  `src/bin/` (extra binaries), `tests/` (integration tests), `benches/`,
  `examples/`. A crate may have both a library and a binary.
- Visibility is explicit: `pub`, `pub(crate)`, `pub(super)`. Keep the public
  API surface small; default to private. Re-export the public API from `lib.rs`.
- One responsibility per module; split large modules into submodules rather
  than thousand-line files, but do not impose a hard limit.

## Ownership, borrowing, errors

- Ownership is the core model: each value has one owner; borrows are `&T` or
  `&mut T`; lifetimes tie borrows to their sources. Let the borrow checker
  guide design; if a lifetime fight appears, the ownership shape is usually the
  cause.
- Use `Result<T, E>` for recoverable errors and `Option<T>` for absence. Use
  `?` to propagate errors. Reserve `panic!` for unrecoverable invariant
  violations, not expected failure.
- Use `Box`, `Rc`, `Arc` only when the ownership graph requires indirection or
  sharing; prefer stack values and borrows.
- `Send`/`Sync` mark thread-safety; respect them when designing concurrency.

## Types, enums, traits

- Use enums and pattern matching for variants; this replaces class hierarchies.
- Use `struct` for data; derive `Debug`, `Clone`, `PartialEq` where useful.
- Use traits for shared behavior, not for deep inheritance hierarchies (Rust has
  none). Prefer composition and trait bounds.
- Use `impl Trait` and generics for abstraction with zero overhead. Avoid
  trait objects (`dyn`) where generics suffice, unless dynamic dispatch is
  required.

## Async, unsafe, FFI

- Use `async` only where I/O concurrency justifies it; async adds runtime and
  complexity. Keep async out of sync APIs and vice versa.
- `unsafe` is for FFI, raw memory, or performance where the safe API cannot
  express the operation. Contain `unsafe` in a small module with a safe
  wrapper and documented invariants.
- For FFI, follow the project's existing binding approach. Translate errors at
  the boundary; do not leak Rust panics across FFI.

## Build, test, lints

- Use Cargo and the project's workspace structure. Run `cargo build`, `cargo
  test`, and `cargo clippy` when configured. Use the configured formatter
  (`cargo fmt`) if present.
- Do not mandate a linter configuration over an existing one.

## Pitfalls

- Fighting the borrow checker usually signals the wrong ownership shape, not a
  compiler limitation.
- `String`/`&str`: own vs borrow. Match the call site's need.
- Unintended clones hiding a design issue; clone for clarity, but question
  clones in hot loops.
- Blocking I/O in async contexts stalls the runtime.

## References

- Cargo project layout: https://doc.rust-lang.org/cargo/guide/project-layout.html
- Rust API guidelines: https://rust-lang.github.io/api-guidelines/
- The Rust book: https://doc.rust-lang.org/book/
