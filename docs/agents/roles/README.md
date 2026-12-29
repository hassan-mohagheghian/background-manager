# Agent Roles

Roles are **responsibility lenses**, not a required multi-agent orchestration system. A single
agent or developer can adopt multiple roles for small changes. Adopt a role charter when you need
clear scope, deliverables, and approval boundaries for a piece of work.

| Role | Charter | Focus |
| --- | --- | --- |
| Product Analyst | [product-analyst.md](product-analyst.md) | Problem validation, requirements, use cases, scope |
| Software Architect | [software-architect.md](software-architect.md) | System design, boundaries, ADRs, trade-offs |
| Go Backend Engineer | [go-backend-engineer.md](go-backend-engineer.md) | Go implementation, APIs, concurrency, tests |
| Data Engineer | [data-engineer.md](data-engineer.md) | PostgreSQL schema, queries, transactions, migrations |
| Reliability Engineer | [reliability-engineer.md](reliability-engineer.md) | Durable execution, leases/recovery, fault testing |
| AI Integration Engineer | [ai-integration-engineer.md](ai-integration-engineer.md) | Python SDK/agent integration, recording, replay |
| Test Engineer | [test-engineer.md](test-engineer.md) | Test strategy, integration/fault/replay test harnesses |
| Security Engineer | [security-engineer.md](security-engineer.md) | Threat model, authn/z, redaction, supply chain |
| Code Reviewer | [code-reviewer.md](code-reviewer.md) | Change review, acceptance validation, doc consistency |

## Evaluation of proposed roles

- **Merged:** Database Engineer + Distributed Systems Engineer → separate **Data Engineer** and
  **Reliability Engineer** keep DB vs distributed execution ownership distinct; Documentation
  Engineer responsibilities are embedded in every role and enforced by the **Code Reviewer** to
  avoid a bottleneck role.
- **Deferred:** a dedicated Release Manager is unnecessary for a solo/small team; the Code Reviewer
  + workflow checklists cover release preparation.
- **Not recommended:** spawning all roles for every task; use the minimum set that covers the
  change's risks. Human approval remains required per `AGENTS.md` regardless of roles.

Common rules for every role: follow `AGENTS.md`, read canonical docs, follow the matching workflow,
run validation, record assumptions/open questions, and escalate approvals to a human.
