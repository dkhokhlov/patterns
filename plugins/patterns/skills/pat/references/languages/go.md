# Go

Guidance for Go. Prefer the standard library and small interfaces near
consumers over Java-style layered packages.

## Detection and versions

- Files: `.go`. Markers: `go.mod`, `go.sum`, `go.work` (workspaces).
- Track the Go version (`go.mod` declares `go 1.x`). Do not use generics or
  stdlib features beyond the declared version.

## Package and module boundaries

- A package is the import unit; modules group packages for versioning. Keep
  packages small and focused on one responsibility.
- Use the `internal/` directory to restrict visibility to the parent module.
  Use `cmd/` for binary entry points, one subdirectory per binary.
- Conventional layout: `cmd/<name>/main.go`, `pkg/` or domain packages for
  public libraries, `internal/` for private implementation. Do not impose a
  layout where the project has a working one.
- Keep `package main` minimal: parse flags, wire dependencies, run.

## Interfaces and errors

- Define interfaces near the consumer, not the implementer. A small interface
  with one or two methods is idiomatic; large interfaces violate the
  separation of concerns.
- Accept interfaces, return concrete types. This keeps the API flexible
  without forcing implementers to satisfy broad interfaces.
- Errors are values. Return `error` as the last value; check it immediately.
  Wrap with context: `fmt.Errorf("do X: %w", err)`. Use `errors.Is`/`errors.As`
  for inspection.
- Sentinel errors (`var ErrX = errors.New(...)`) for stable conditions;
  error types when the caller needs structured detail.

## Concurrency

- Goroutines are cheap; channels and `sync` primitives coordinate them. Always
  know when a goroutine stops. Leaked goroutines block garbage collection.
- Use `context.Context` for cancellation and deadlines; pass it as the first
  argument through I/O layers. Respect cancellation.
- Prefer `sync.Mutex` for simple shared state, channels for ownership transfer
  and fan-out/fan-in. Avoid sharing memory by accident.
- Bound concurrency with semaphores or worker pools when downstream resources
  are limited.

## Idiomatic patterns (language-native)

- Function values for strategy and callbacks; small interfaces for polymorphism.
- Table-driven tests are idiomatic.
- Struct embedding for composition; Go has no inheritance.
- `defer` for cleanup; runs in LIFO order. Mind defer in loops.

## Testing and tools

- Use `go test` and table-driven tests. Run `go vet` and `go test -race` where
  concurrency is involved. Use `gofmt`/`goimports` (the configured formatter).
- Do not mandate a linter (golangci-lint) configuration over an existing one.

## Pitfalls

- Unhandled errors silently discarded; `errcheck` catches these.
- Goroutine leaks: a goroutine blocked on a channel no one sends to.
- Closing a channel from the receiver, or closing it twice, panics.
- Iterating over a map copy or mutating a slice during range.

## References

- Organizing a Go module: https://go.dev/doc/modules/layout
- Effective Go: https://go.dev/doc/effective_go
- Go by example: https://gobyexample.com/
