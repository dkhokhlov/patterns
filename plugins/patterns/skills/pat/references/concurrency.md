# Concurrency

Correctness under concurrent access. Language-specific implementation
matters; this file covers decisions common across languages.

## Ownership and shared state

- Identify what state is shared and what is not. Prefer no sharing: pass data
  by message, keep per-worker state local.
- Where sharing is necessary, make the shared state obvious and small. A large
  shared mutable graph is the hardest code to get right.
- Prefer immutability for shared data; copy-on-write where mutation is rare.

## Synchronization

- Use the smallest primitive that fits: a mutex for shared state, a channel for
  ownership transfer, an atomic for a single counter. Do not use a lock where
  an atomic suffices; do not use an atomic where a mutex is needed for compound
  operations.
- Hold locks for the shortest scope. Do not call unknown code (callbacks,
  virtual methods) while holding a lock; that is a deadlock waiting to happen.
- Prefer the language's scoped lock guard (`lock_guard`, `with lock:`,
  `Mutex<T>`) over manual acquire/release.

## Cancellation and shutdown

- Know when every unit of concurrent work stops. A goroutine, thread, or task
  with no termination path leaks and blocks resources.
- Propagate cancellation through the language's primitive (`context.Context`,
  `CancellationToken`, `Future::cancel`, task abort).
- Shutdown drains in-flight work within a deadline, then forces. See
  `references/applications/daemon.md`.

## Bounded work and backpressure

- Bound concurrency and queue depth. Unbounded fan-out exhausts memory or a
  downstream service.
- Apply backpressure: a full queue should slow the producer, not drop silently
  or grow without limit.
- Reject overload early with a clear error rather than degrading to a halt.

## Race and deadlock avoidance

- Data race: unsynchronized access to shared mutable state. The race detector
  or TSan catches these; run them where available.
- Deadlock: inconsistent lock ordering. Establish and document a lock order,
  or use a single coarse lock where contention is low.
- Avoid holding multiple locks when one suffices.

## Error and exception propagation

- Decide how errors cross thread/task boundaries: result channels, joined
  futures, or a supervised error. Do not let an exception die silently in a
  worker thread.
- A panic in one task should not corrupt shared state; isolate the failure.

## Testing

- Run with the race detector / TSan where available. These find most data races
  before production.
- Stress tests with many workers and random scheduling expose ordering bugs a
  single run misses.
- Test cancellation and shutdown explicitly, not just the happy path.

## References

- `references/applications/daemon.md` for lifecycle and shutdown.
- `references/distributed-systems.md` for backpressure and bounded concurrency
  across services.
- `references/languages/*` for language-specific primitives.
- <https://go.dev/ref/mem> — Go memory model: happens-before and synchronization.
- <https://docs.oracle.com/javase/8/docs/api/java/util/concurrent/package-summary.html> — Java concurrency primitives.
- <https://en.cppreference.com/w/cpp/thread> — C++ thread and synchronization reference.
