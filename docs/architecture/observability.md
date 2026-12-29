# Observability Strategy

> Status: Draft. Uses OpenTelemetry and Prometheus-compatible metrics as initial direction
> (revisitable via ADR). Exact metric/span names and SLOs are defined during implementation.

## Three pillars + execution ledger

- **Execution ledger (source of truth):** structured, durable events/traces per execution used by
  replay, verification, evidence, and user-facing trace views.
- **Traces (OpenTelemetry):** distributed spans for API requests, scheduler claims, worker step
  execution, DB operations where useful, external/LLM calls (with sanitized attributes), replay,
  verification, and evidence export. Correlate using execution/step/attempt IDs and trace context.
- **Metrics (Prometheus):** counters/histograms/gauges for request rates/latency/errors, execution
  lifecycle transitions, lease claims/expiries, retries, dead-letters, DB pool/query latency,
  queue/backlog depth, replay/verification outcomes, event append latency.
- **Logs (structured):** operational logs with correlation fields; never the sole record of
  execution history and never containing secrets/unredacted sensitive payloads by default.

## Principles

- Low-cardinality metric labels only (never execution/event IDs, raw URLs, user input, error text).
- Sampling/redaction must not compromise execution ledger integrity; telemetry sampling is
  separate from durable event recording.
- Consistent resource attributes/service names for server/worker; propagate W3C trace context
  across API/worker/external calls where possible.
- Instrumentation lives near boundaries with helper packages in `internal/observability`, not
  scattered ad hoc globals.
- Security: redact sensitive fields in spans/logs; configurable exporter endpoints; self-hosted
  setup must not require a paid vendor.

## Operational dashboards/alerts (to define with metrics)

Suggested initial alerts: lease expiry rate, retry rate by definition, dead-letter growth, event
append failures, DB connection saturation, API error rate/latency, worker heartbeat gaps.

## Open items

- Exact span/metric naming conventions, SLO targets, retention.
- Logging library/format (slog JSON likely) and OpenTelemetry SDK version/exporters.
