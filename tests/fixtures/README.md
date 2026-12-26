# Test fixtures

Small representative projects used as targets for opt-in real-client
evaluation (see [docs/evaluation.md](../../docs/evaluation.md)). The offline
test suite does not execute or import these fixtures.

- `python-service/`: a Python package with a mixed-responsibility service
  module, for refactor and placement cases.
- `go-service/`: a Go service with a goroutine leak, for concurrency cases.
- `c-python-bindings/`: a C library with a CPython binding, for the polyglot
  FFI ownership case.
- `rust-cli/`: a Cargo skeleton, for the Rust CLI design case.
- `nonstandard-flat/`: a nonstandard flat layout to preserve, for the
  structure-preservation case.

Each fixture is intentionally minimal: enough structure to ground a task,
not enough to obscure the routing decision under test.
