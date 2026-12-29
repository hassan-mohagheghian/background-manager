---
name: performance-engineering
description: Measure, profile, benchmark, and load-test Tigridia to support or improve performance, and report reproducible evidence without overclaiming. Use for Go pprof/benchmarks, PostgreSQL query-plan work, load/soak testing, capacity planning, or performance regression reviews.
---

# Performance Engineering

## Activation conditions
- A performance/scalability question, bottleneck, regression, or milestone target.
- Profiling Go CPU/heap/block/mutex, optimizing hot queries, designing load/soak tests, or
  evaluating scalability claims.
- Not for micro-optimizing without a benchmark or clear requirement.

## Required context
- Target metric/workload and acceptance criteria; architecture/scalability docs
  ([../../docs/architecture/scalability.md](../../../docs/architecture/scalability.md));
  [../../docs/engineering/testing-strategy.md](../../../docs/engineering/testing-strategy.md);
  deployment/environment specs; existing benchmark/load harness.

## Workflow
1. **Define question and baseline:** metric (p50/p95/p99 latency, throughput, allocations, DB
   time, pool wait), workload/mix, environment/version, success threshold. Measure baseline first
   with a reproducible script/benchmark; record exact command/config.
2. **Profile before changing:** Go `pprof` (CPU, allocs, mutex, block), traces/metrics, PostgreSQL
   `EXPLAIN (ANALYZE, BUFFERS)`/pg_stat_statements, pool/queue metrics. Identify dominant cost.
3. **Check correctness constraints:** identify invariants (locks, ordering, durability, sequential
   tx) that cannot be weakened; avoid trading guarantees for speed without approval.
4. **Optimize the bottleneck minimally:** better algorithm/query/index/batching/pooling/avoided
   allocations; prefer simple changes; avoid premature infra (Kafka/Redis/K8s) or microservices.
5. **Re-measure with identical harness:** compare before/after including variance; run race/
   regression tests; check tail latency and resource usage, not only averages.
6. **Design load/soak tests for system claims:** ramp/concurrency scenarios, sustained soak,
   failure under load (with `fault-injection-testing`), DB saturation/backpressure observation;
   set abort/safety limits so tests don't damage environments.
7. **Document evidence:** environment, versions, dataset sizes, commands, numbers, limitations;
   update performance/scalability docs and open questions. State only what measurements prove.
8. **Validate:** `make validate` plus harness results recorded.

## Constraints
- Do not publish benchmark numbers without a reproducible committed harness/method.
- Do not claim production-scale capacity from toy benchmarks; label assumptions/limits.
- Do not add infrastructure/dependencies or weaken reliability without approved ADR.

## Expected outputs
- Baseline/after measurements with environment and command, profile/plan findings, optimization
  diff if any, load/soak test harness and report, updated docs/open questions.

## Quality checklist
- [ ] Baseline and after use same reproducible workload/environment.
- [ ] Profile/plan evidence identifies bottleneck; optimization targets it.
- [ ] Correctness/race/regression tests pass; guarantees unchanged or approved.
- [ ] Tail latency/resource use/limits documented; no overclaiming.
- [ ] Harness committed/runnable; docs updated.
