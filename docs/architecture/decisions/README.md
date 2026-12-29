# Architecture Decision Records

ADRs capture significant decisions with context, alternatives, and consequences. Status values:
**Proposed**, **Accepted (planning)**, **Open** (decision not made), **Superseded**, **Rejected**.

| ADR | Title | Status |
| --- | --- | --- |
| [0001](0001-go-core-engine.md) | Go for the core engine | Accepted (planning) |
| [0002](0002-postgresql-primary-store.md) | PostgreSQL as primary durable store | Accepted (planning) |
| [0003](0003-modular-monolith.md) | Modular monolith with server/worker binaries | Accepted (planning) |
| [0004](0004-agent-workspace-standard.md) | AGENTS.md + Agent Skills workspace standard | Accepted (planning) |
| [0005](0005-api-transport-open.md) | API transport selection | Open |
| [0006](0006-replay-semantics.md) | Replay semantics and side-effect safety | Accepted (planning) |

Use [0000-template.md](0000-template.md) for new ADRs. Number sequentially; never rewrite accepted
ADRs—supersede them with a new ADR and link both.
