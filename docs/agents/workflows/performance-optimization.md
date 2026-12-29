# Workflow: Performance Optimization

## Trigger
Measured slowness, scalability bottleneck, capacity planning, or performance milestone targets.

## Roles and skills
- Roles: Go Backend Engineer / Data Engineer / Reliability Engineer as relevant, Test Engineer,
  Software Architect for architectural changes, Code Reviewer.
- Skills: `performance-engineering`, `go-testing`, `data-model-design` (query plans/indexes),
  `concurrency-control`, `opentelemetry-and-metrics`, `implementation-planning`,
  `documentation-maintenance`, `code-review`.

## Steps
1. **Define target and measure baseline:** workload, environment, metric (latency/throughput/
   allocations/DB time), reproducible benchmark/load harness; record before numbers.
2. **Profile/bottleneck analysis:** pprof (CPU/heap/block/mutex), `EXPLAIN (ANALYZE, BUFFERS)`,
   pool/metrics/traces; distinguish real bottleneck from guess.
3. **Check correctness constraints first:** locks/transactions, backpressure, ordering,
   idempotency—do not trade away guarantees for speed silently.
4. **Implement smallest optimization:** algorithm/index/query/batching/pooling; avoid speculative
   micro-optimizations or premature infra.
5. **Re-measure** with same harness; run race/regression tests; inspect p99 not just averages.
6. **Document results:** before/after numbers, environment, harness link, trade-offs/limits; no
   unverified performance claims. Consider whether architecture/infra ADR is needed (avoid
   Kafka/Redis/K8s shortcuts).

## Validation and completion criteria
- Reproducible before/after measurements with stated environment/workload.
- Correctness, concurrency, and regression tests pass; guarantees unchanged or explicitly approved.
- Benchmarks/load tests committed or documented as runnable.
- Docs/perf notes updated with limitations and follow-ups.

## Human approvals
Required for architectural/infrastructure changes, schema changes with production risk, or
changing concurrency/backpressure semantics that affect reliability.
