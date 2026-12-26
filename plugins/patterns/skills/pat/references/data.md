# Data and persistence

Persistence, consistency, schema, and the boundary between domain logic and
storage. Apply repository and data mapper only when they earn their
complexity.

## Transactions and consistency

- Use transactions for multi-step mutations that must be atomic. Choose the
  isolation level deliberately; document the consistency guarantee.
- Keep transactions short. A long transaction holds locks and serializes
  throughput.
- Define invariants the persisted state must satisfy. Enforce them with
  constraints (unique, not null, check, foreign key) where the database can;
  this catches bugs the application logic would miss.

## Schema and migrations

- Version the schema. Run migrations forward only in production; a reversible
  migration is a convenience for development, not a production path.
- Make migrations small and reviewable. A migration that changes data must
  plan a backfill for large tables.
- Never apply a destructive migration without a backup and a rollback plan.

## SQL and ORM boundaries

- Keep SQL at the persistence layer; do not let query fragments leak into
  domain logic.
- Use an ORM where it fits simple CRUD. Drop to explicit SQL or a query builder
  where the ORM hides performance or correctness (N+1 queries, implicit
  transactions, unexpected loads).
- Map query results into domain types at the boundary; do not pass ORM entity
  types through the domain.

## Repository and data mapper

- Use a repository when it abstracts a real persistence boundary the domain
  needs to call. Do not add a repository that forwards to an ORM one-to-one;
  that is a shallow layer.
- Use data mapper when the persisted shape differs from the domain shape and
  the translation is non-trivial. Do not map identical shapes through an
  extra layer.

## Caching and invalidation

- Cache only when a measured read cost justifies it. A cache adds a
  correctness risk: stale data.
- Make the invalidation strategy explicit and documented. The hardest cache
  bug is a stale read the team did not notice.
- Prefer cache-aside over write-through where the source of truth must stay
  authoritative.

## Compatibility

- A schema change is a contract change for persisted data. Plan the migration
  before deploying the code that depends on the new schema.
- Do not break existing rows: add columns nullable with a backfill, then
  tighten.

## Anti-patterns

- ORM entities flowing through domain logic.
- A repository that delegates to an ORM without adding abstraction.
- A cache with no documented invalidation.
- A migration that drops a column still read by deployed code.

## References

- Patterns of Enterprise Application Architecture (Fowler): https://martinfowler.com/eaaCatalog/
- `references/applications/web-service.md` for the service boundary.
- `references/api.md` for contract stability.
