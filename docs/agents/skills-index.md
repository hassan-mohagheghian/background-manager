# Skill Index and Consolidation Mapping

Canonical location: `.agents/skills/<skill-name>/SKILL.md` (Agent Skills open standard).
`.claude/skills/<skill-name>` symlinks to the same directory for Claude Code.

## Consolidation principles

- One skill = one focused engineering task with a concrete workflow and outputs.
- Merge overlapping skills: Go error handling into `go-development`; Go profiling + system load
  testing into `performance-engineering`; idempotency + retries into `idempotency-and-retry`;
  LLM observability + tool-call recording into `llm-execution-tracing`; OpenTelemetry + metrics
  into `opentelemetry-and-metrics`; event integrity/audit into `evidence-integrity`; threat
  modeling + dependency review into `security-review`; integration test harness into
  `test-strategy`.
- 38 requested skills consolidated into 28 skills.

## Skills (28)

| Skill | Domain | When to use |
| --- | --- | --- |
| [`architecture-design`](../../.agents/skills/architecture-design/SKILL.md) | Design | Designing/changing system boundaries, components, failure modes, or scalability |
| [`technical-decision-record`](../../.agents/skills/technical-decision-record/SKILL.md) | Design | Recording a significant decision with alternatives/trade-offs |
| [`api-design`](../../.agents/skills/api-design/SKILL.md) | Design | Defining/evolving API contracts, errors, versioning, pagination |
| [`data-model-design`](../../.agents/skills/data-model-design/SKILL.md) | Design | Designing relational schema, constraints, indexes, transactions, queries |
| [`database-migrations`](../../.agents/skills/database-migrations/SKILL.md) | Design | Planning/writing/reviewing safe PostgreSQL migrations |
| [`go-development`](../../.agents/skills/go-development/SKILL.md) | Go | Writing/reviewing idiomatic Go packages, interfaces, context, errors, lifecycle |
| [`go-concurrency`](../../.agents/skills/go-concurrency/SKILL.md) | Go | Goroutines, channels, synchronization, worker pools, race prevention |
| [`go-testing`](../../.agents/skills/go-testing/SKILL.md) | Go | Unit/integration/benchmark/fuzz/race tests in Go |
| [`performance-engineering`](../../.agents/skills/performance-engineering/SKILL.md) | Quality | Profiling, benchmarking, load/soak testing, performance claims |
| [`durable-execution-design`](../../.agents/skills/durable-execution-design/SKILL.md) | Reliability | Lifecycle state machines, leases/heartbeats, crash recovery, distributed failure design |
| [`idempotency-and-retry`](../../.agents/skills/idempotency-and-retry/SKILL.md) | Reliability | Idempotency keys, duplicate prevention, retry policies, backoff, dead-letter |
| [`concurrency-control`](../../.agents/skills/concurrency-control/SKILL.md) | Reliability | Locks, fencing, concurrency limits, ordering, backpressure across processes |
| [`fault-injection-testing`](../../.agents/skills/fault-injection-testing/SKILL.md) | Reliability | Proving crash/disconnect/timeout/partial-failure behavior |
| [`ai-agent-integration`](../../.agents/skills/ai-agent-integration/SKILL.md) | AI | Integrating frameworks/SDKs without rewriting runtimes; recording hooks |
| [`llm-execution-tracing`](../../.agents/skills/llm-execution-tracing/SKILL.md) | AI | Capturing LLM/tool/external calls, metadata, cost/tokens, redaction |
| [`execution-replay`](../../.agents/skills/execution-replay/SKILL.md) | AI | Designing/implementing replay from recorded events without live side effects |
| [`execution-verification`](../../.agents/skills/execution-verification/SKILL.md) | AI | Defining/evaluating verification rules and reports separate from execution |
| [`human-in-the-loop-workflows`](../../.agents/skills/human-in-the-loop-workflows/SKILL.md) | AI | Approvals, wait states, timeouts/escalation, approval evidence |
| [`event-ledger-design`](../../.agents/skills/event-ledger-design/SKILL.md) | Data | Event envelopes, ordering, schema evolution, append-only ledgers |
| [`evidence-integrity`](../../.agents/skills/evidence-integrity/SKILL.md) | Data | Hash chains, canonicalization, signatures, manifests, export, tamper detection |
| [`opentelemetry-and-metrics`](../../.agents/skills/opentelemetry-and-metrics/SKILL.md) | Data | OpenTelemetry traces/metrics/logs, Prometheus, low-cardinality instrumentation |
| [`test-strategy`](../../.agents/skills/test-strategy/SKILL.md) | Quality | Planning tests, integration harnesses, acceptance criteria, coverage of failure paths |
| [`security-review`](../../.agents/skills/security-review/SKILL.md) | Quality | Threat modeling, security review, secrets/redaction, dependency/supply-chain review |
| [`implementation-planning`](../../.agents/skills/implementation-planning/SKILL.md) | Workflow | Turning a request into a scoped plan with validation and risks |
| [`code-review`](../../.agents/skills/code-review/SKILL.md) | Workflow | Reviewing changes for correctness, tests, docs, security, scope |
| [`debugging`](../../.agents/skills/debugging/SKILL.md) | Workflow | Reproducing and diagnosing bugs systematically with regression tests |
| [`documentation-maintenance`](../../.agents/skills/documentation-maintenance/SKILL.md) | Workflow | Keeping canonical docs/ADRs/links consistent with changes |
| [`release-management`](../../.agents/skills/release-management/SKILL.md) | Workflow | Preparing/verifying releases and self-hosted artifacts |

## Requested-skill consolidation mapping

| Requested skill | Disposition |
| --- | --- |
| architecture-design | → `architecture-design` |
| technical-decision-record | → `technical-decision-record` |
| api-design | → `api-design` |
| database-schema-design | → `data-model-design` |
| distributed-systems-design | merged into `durable-execution-design` + `concurrency-control` + `architecture-design` (with `docs/engineering/distributed-systems-standards.md`) |
| go-development | → `go-development` |
| go-code-review | merged into `code-review` + `go-development` checks |
| go-concurrency | → `go-concurrency` |
| go-error-handling | merged into `go-development` |
| go-testing | → `go-testing` |
| go-performance-profiling | merged into `performance-engineering` |
| durable-execution-design | → `durable-execution-design` |
| idempotency-design | merged into `idempotency-and-retry` |
| retry-and-recovery-design | merged into `idempotency-and-retry` + `durable-execution-design` |
| concurrency-control | → `concurrency-control` |
| fault-injection-testing | → `fault-injection-testing` |
| ai-agent-integration | → `ai-agent-integration` |
| llm-observability | merged into `llm-execution-tracing` |
| tool-call-recording | merged into `llm-execution-tracing` + `execution-replay` |
| execution-replay | → `execution-replay` |
| execution-verification | → `execution-verification` |
| human-in-the-loop-workflows | → `human-in-the-loop-workflows` |
| postgresql-engineering | merged into `data-model-design` + `docs/engineering/postgresql-standards.md` |
| database-migrations | → `database-migrations` |
| event-ledger-design | → `event-ledger-design` |
| event-integrity-and-audit | merged into `evidence-integrity` |
| opentelemetry-integration | merged into `opentelemetry-and-metrics` |
| metrics-and-monitoring | merged into `opentelemetry-and-metrics` |
| test-strategy | → `test-strategy` |
| integration-testing | merged into `test-strategy` (integration harness section) + `fault-injection-testing` |
| security-review | → `security-review` |
| threat-modeling | merged into `security-review` |
| dependency-review | merged into `security-review` |
| performance-testing | merged into `performance-engineering` |
| implementation-planning | → `implementation-planning` |
| code-review | → `code-review` |
| debugging | → `debugging` |
| documentation-maintenance | → `documentation-maintenance` |
| release-management | → `release-management` |

## Adding or changing a skill

1. Check this index for overlap; extend an existing skill instead of creating a near-duplicate.
2. Follow the frontmatter rules in `platform-support.md`; directory name must equal `name`.
3. Include sections: activation conditions, required context, workflow, constraints, expected
   outputs, quality checklist (template used by all current skills).
4. Run `make validate`. For Claude Code, add/refresh the `.claude/skills/<name>` relative symlink.
