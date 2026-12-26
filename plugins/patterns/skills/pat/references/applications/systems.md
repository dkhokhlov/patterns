# Systems software

Guidance for low-level software: kernels, drivers, runtimes, databases,
compilers, network stacks, embedded control. Resource ownership and
measurable behavior dominate; business-domain boilerplate does not apply.

## Resource ownership and error propagation

- Make every resource's owner explicit: who allocates, who frees, what lifetime
  a borrow has. Prefer RAII, ownership types, or explicit handle tables over
  informal conventions.
- Propagate errors to the layer that can act on them. A system that silently
  drops an error corrupts state or hangs. Use the language's error channel
  (`Result`, `errno`, status codes) consistently.
- Distinguish fatal invariant violations from recoverable errors. A fatal
  violation stops the component cleanly; a recoverable error is reported and
  handled.

## Interfaces and ABI

- Define stable interfaces at module and binary boundaries. Document layout,
  alignment, endianness, and version fields where they matter.
- Minimize the ABI surface: opaque handles, versioned structs, stable enums.
  Changing a public struct layout is a breaking change.
- Test the boundary against consumers and against older versions where
  compatibility is a contract.

## Concurrency and performance

- Identify the actual bottleneck with a profiler before optimizing. Guessing
  produces slower, more complex code.
- Use cache-friendly layouts (contiguous data, field ordering) where measurement
  justifies the readability cost.
- Concurrency: know when every unit of work stops. Avoid unbounded fan-out.
  Use the platform's primitives (epoll, io_uring, completion ports, async
  runtime) deliberately.

## Portability

- Isolate platform-specific code behind a portable interface. Do not scatter
  `#ifdef` through core logic; keep it in platform modules.
- Track word size, endianness, and alignment assumptions explicitly. A
  pointer-width assumption breaks on the next platform.

## Testing

- Integration and stress tests matter more than unit tests for systems code.
  Test under load, under cancellation, and across restarts.
- Measure: latency, memory, throughput, error rate. A behavior claim without a
  measurement is an assertion, not a fact.

## Failure modes

- Use-after-free, double-free, data races, deadlocks. Sanitizers and the race
  detector catch most before production.
- Silent error drop leading to corruption.
- Unportable assumptions hidden in core logic.

## References

- `references/languages/c.md` and `references/languages/cpp.md`.
- `references/concurrency.md` for synchronization and shutdown.
- `references/api.md` for ABI boundaries.
- <https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines> — systems programming guidelines.
- <https://en.cppreference.com/w/c> — C language and standard library reference.
