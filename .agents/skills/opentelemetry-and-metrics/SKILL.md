---
name: opentelemetry-and-metrics
description: Instrument Tigridia with OpenTelemetry traces/metrics/logs and Prometheus-compatible metrics, including context propagation, semantic attributes, low-cardinality labels, redaction, and dashboards/alerts. Use when adding observability instrumentation or reviewing telemetry quality; not for execution ledger events/replay recording.
---

# OpenTelemetry and Metrics

## Activation conditions
- Adding/reviewing OpenTelemetry spans, metrics, structured logs, exporters, correlation IDs, or
  Prometheus instrumentation.
- Defining alerting/dashboard metrics for server/worker/scheduler/replay/verification.
- Not for recording execution history events (use `llm-execution-tracing`/`event-ledger-design`).

## Required context
- [../../docs/architecture/observability.md](../../../docs/architecture/observability.md),
  [../../docs/engineering/go-standards.md](../../../docs/engineering/go-standards.md),
  [../../docs/engineering/security-standards.md](../../../docs/engineering/security-standards.md),
  and critical paths/metrics needed (API, scheduler/lease, worker, DB, event append, replay,
  verification).

## Workflow
1. **Identify signals/questions:** which operational questions/alerts each span/metric/log answers;
   avoid unbounded telemetry noise. Execution history remains source of truth for traces.
2. **Design spans/context:** span names/attributes at boundaries (API request, claim/lease, step,
   external/LLM call, DB where useful, replay, verify, export); propagate W3C trace context
   through API/worker/external calls; record errors/status correctly.
3. **Design metrics:** counters/histograms/gauges with units; low-cardinality labels only (no
   execution IDs/raw URLs/prompt text/error messages); define buckets for latency histograms;
   include lease expiry, retries, dead-letter, stale commits, queue/backlog, DB pool, event append.
4. **Logging correlation:** structured logs with trace/span and execution/attempt IDs; redact
   sensitive fields; never log secrets/prompts by default; avoid duplicate logging at every layer.
5. **Security/config:** configurable exporters/endpoints, self-hosted-friendly defaults, no
   external SaaS requirement; sampling does not affect durable execution ledger.
6. **Instrumentation implementation:** helper package in `internal/observability`; explicit
   dependency injection; avoid global state where practical; graceful flush/shutdown of providers.
7. **Verify:** integration test with in-memory exporter/collector or local endpoint; assert span
   structure/metrics emitted; grep/tests for sensitive attribute leakage; document dashboards/
   alerts and metric names.
8. **Document/validate:** update observability docs; run `make validate`.

## Constraints
- No high-cardinality labels, no secrets/PII in spans/logs/metrics, no telemetry as sole audit/
  history record.
- Do not claim production observability works until exporters/config verified locally.
- No product code before approved milestone.

## Expected outputs
- Telemetry design/instrumentation, span/metric catalog (name/type/labels/meaning), local
  verification, redaction tests, dashboard/alert suggestions, updated docs.

## Quality checklist
- [ ] Spans/context cover critical boundaries and propagate correctly.
- [ ] Metrics low-cardinality with units/buckets and useful alerts.
- [ ] Logs structured/correlated/redacted.
- [ ] Self-hosted/configurable exporters; graceful shutdown/flush.
- [ ] Tests verify emission and no sensitive leaks; docs updated.
