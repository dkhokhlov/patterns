# Distributed systems

Guidance for systems where failure, latency, and partial failure are
inherent. Load this reference only when distributed concerns actually exist;
a single-process program does not need it.

## Failure modes

- A remote call can fail by returning an error, returning late, or never
  returning. Design for all three.
- Distinguish a failed call from a slow one. A timeout converts "never
  returns" into a failure you can act on.
- Partial failure: one operation succeeds and a related one fails. Design
  operations to be idempotent so a retry is safe.

## Timeout budgets

- Set a timeout on every outbound call. An unbounded call blocks a worker and
  can cascade into an outage.
- Use a timeout budget for a request: the sum of downstream calls must fit
  the caller's deadline. Reserve time for the last hop.

## Retry with backoff and jitter

- Retry only when the failure is transient and the operation is idempotent (or
  can be made so with a key).
- Use exponential backoff with jitter. Synchronized retries without jitter
  cause thundering herds.
- Bound the retry count and the total time. A retry loop that never gives up
  turns a transient failure into a persistent one.

## Idempotency

- Make mutating operations idempotent where the caller may retry. Use an
  idempotency key or a natural key.
- Document the idempotency contract: same key -> same result, no duplicate
  side effect.

## Bounded concurrency and backpressure

- Bound concurrent calls to a downstream service. Unbounded fan-out exhausts
  its resources or your memory.
- Apply backpressure: a full queue slows the producer. Reject overload early
  with a clear error rather than queuing without limit.

## Circuit breakers

- Use a circuit breaker when a downstream is failing repeatedly and retries
  make it worse. Open the circuit to fail fast, then probe with half-open
  before closing.
- A circuit breaker is a last resort after timeouts, retries, and backpressure.
  Do not add one where a simple timeout suffices.

## Queue semantics and the outbox

- Choose queue semantics deliberately: at-least-once requires consumers to be
  idempotent; exactly-once usually means transactional outbox plus idempotent
  consumer.
- Use an outbox when a message must be delivered if and only if a database
  transaction commits. Do not use an outbox where best-effort delivery is
  acceptable.

## Service boundaries and observability

- Split along a real boundary: team ownership or change rate, not an arbitrary
  entity. See `references/architecture.md`.
- Observe: structured logs, metrics for latency and error rate, traces across
  services. A distributed system that cannot be observed cannot be operated.

## When not to use this

- A single-process program with one database client does not need circuit
  breakers, outbox, or distributed retry. A timeout and a transaction suffice.

## References

- Fowler, architecture: https://martinfowler.com/architecture/
- `references/concurrency.md` for in-process concurrency.
- `references/architecture.md` for service boundaries.
- `references/data.md` for transactions and the outbox.
