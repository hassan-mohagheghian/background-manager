# Scalability and Performance Considerations

> Status: Draft. All numeric targets are **to be validated** by benchmarks/load tests; do not
> present as achieved performance.

## Initial assumptions (hypotheses to validate)

- MVP targets a small-to-medium self-hosted deployment with one PostgreSQL instance, one or few
  server instances, and multiple stateless workers.
- Typical executions have tens to hundreds of steps/events; traces are retrieved by execution.
- Large payloads (long documents/prompts) are an edge case requiring size limits/out-of-line
  storage strategy.

## Scaling approach

- **Horizontal app scaling:** server and worker processes are stateless aside from DB state;
  multiple instances coordinate through PostgreSQL leases/locks. Avoid in-memory scheduler state
  that prevents scaling.
- **Database efficiency:** index hot-path queries (claim eligible work, fetch trace by execution/
  sequence, idempotency lookup, status listing); cursor pagination; avoid N+1 and unbounded scans;
  connection pool sizing per process with documented limits.
- **Work claiming:** polling with bounded batch size and backoff initially; evaluate
  `LISTEN/NOTIFY`/advisory locks if latency requires, without adding new infrastructure.
- **Backpressure:** limit concurrent executions/steps per worker and eligible work per tenant;
  queue depth metrics; bounded retries with jitter.
- **Event volume:** append-only events can dominate storage; define retention/archival policy,
  payload referencing/hashing, and optional partitioning later based on measurements—not
  prematurely.
- **Replay/verification:** run asynchronously/bounded concurrency to avoid starving live execution;
  large traces processed incrementally.

## What would trigger architectural change

- Sustained DB contention/lock waits on claim path at target load → revisit claiming design
  (e.g., notification mechanism, partitioning) via ADR.
- Event/payload storage growth/cost → retention/archival/object storage ADR.
- Single-node worker constraints → evaluate external worker protocol/queue; only add new infra
  with evidence.

## Explicitly avoided initially

Kafka, Redis, Elasticsearch, dedicated workflow engines, and microservices—unless benchmarks and
requirements justify an ADR (per proposal constraints).

## Open decisions

- Concrete SLOs/latency/throughput targets for MVP.
- Payload size limits and large payload storage.
- Retention/archival defaults and partitioning thresholds.
- Benchmark harness and load-test scenarios (see testing strategy).
