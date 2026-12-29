# Deployment Strategy

> Status: Draft. Initial target: self-hosted Docker Compose. No Kubernetes requirement initially.
> No manifests exist yet; they are created in the release milestone.

## Initial deployment model (proposed)

- Containers: `tigridia-server`, `tigridia-worker`, PostgreSQL (and optional telemetry stack later).
- Single-node Docker Compose for local development and small self-hosted deployments.
- Configuration via environment variables (and/or documented config file later); secrets injected
  by operator, never baked into images.
- Database migrations run via an explicit migration command/job (or documented startup behavior—
  decision open); avoid silent destructive migrations.
- Health/readiness endpoints on server; worker exposes minimal health/telemetry.
- Persistent volume for PostgreSQL; evidence exports written on demand/streamed rather than
  assumed persistent storage.

## Operational concerns

- Backup/restore and retention procedures documented before release.
- Upgrades: versioned images, migration compatibility (expand/contract), rollback limitations
  stated.
- Observability: OpenTelemetry/Prometheus endpoints optional/configurable; self-hosted default
  should not require external SaaS.
- TLS/reverse proxy guidance for production self-hosting; least-privilege DB credentials.
- Resource sizing guidance is provisional until benchmarks exist.

## Explicitly deferred

Kubernetes manifests/operator, Helm charts, managed cloud offerings, multi-region HA, autoscaling
orchestration, and additional datastores are deferred until justified (see
[../out-of-scope.md](../out-of-scope.md)).

## Open questions

- Migration tooling choice (e.g., golang-migrate vs goose vs embedded runner) and execution model.
- Whether server and worker ship as one image with different commands or separate images.
- Logging/metrics/tracing exporter defaults and example Compose telemetry profile.
