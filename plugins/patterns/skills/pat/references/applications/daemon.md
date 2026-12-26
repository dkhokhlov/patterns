# Daemon

Guidance for long-running services: schedulers, agents, workers, system
daemons. Correctness under time and failure matters more than peak throughput.

## Lifecycle

- Separate lifecycle from work. Start: load config, open resources, register
  handlers. Run: do bounded work. Stop: drain in-flight work, release resources.
- Make startup idempotent where the daemon may be restarted by a supervisor.
  Detect and recover from a prior unclean shutdown (stale locks, partial state).
- Keep the supervised entry point thin; the real lifecycle lives in testable
  functions.

## Configuration

- Load config from a documented source with a clear precedence. Validate at
  startup; fail fast with a precise message on bad config.
- Support reload without restart where it adds value, but keep it simple; a
  restart is often cheaper than a half-applied reload.

## Graceful shutdown

- Handle `SIGTERM`/`SIGINT` (or the platform equivalent). Start cancellation,
  stop accepting new work, let in-flight work finish within a deadline, then
  exit. Force-exit only when the deadline passes.
- Propagate cancellation through `context`/`CancellationToken`/task abort
  primitives the runtime provides.
- Release resources in the reverse order of acquisition where dependencies
  matter.

## Bounded resources and observability

- Bound concurrency, queue depth, and memory. Backpressure is better than
  unbounded growth.
- Emit structured logs with a stable schema. Expose health and readiness
  endpoints. Metrics should cover queue depth, error rate, and latency.
- A daemon that cannot be observed cannot be operated.

## Restart semantics

- Design for restart: a crash must not corrupt persistent state. Use atomic
  writes or transactions for durable updates.
- A supervisor restarts the daemon; make restart cheap and safe.

## Failure modes

- Goroutine/thread leak on shutdown.
- Work that cannot be cancelled, blocking exit until the timeout.
- Silent state corruption across restarts.

## References

- `references/concurrency.md` for cancellation and shutdown.
- `references/distributed-systems.md` for backpressure and queue semantics.
- `references/data.md` for atomic durable updates.
- <https://systemd.io/> — service lifecycle and supervision.
- <https://www.gnu.org/software/libc/manual/html_node/Signal-Handling.html> — signal handling for graceful shutdown.
