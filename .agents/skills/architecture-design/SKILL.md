---
name: architecture-design
description: Design or revise system architecture, component boundaries, failure modes, and scalability for Tigridia. Use when adding a component, changing system interactions or guarantees, evaluating an architectural option, or reviewing a design for reliability, simplicity, and scope fit.
---

# Architecture Design

## Activation conditions
- A task changes or introduces components, data flows, protocols, boundaries, guarantees, or
  deployment topology.
- Someone asks for an architecture proposal, design review, or system diagram.
- Not for small localized code changes or pure documentation edits with no design impact.

## Required context
- Relevant product requirements/MVP scope and [../../docs/open-questions.md](../../../docs/open-questions.md).
- [../../docs/architecture/system-overview.md](../../../docs/architecture/system-overview.md),
  [core-components.md](../../../docs/architecture/core-components.md), and existing ADRs.
- Current milestone and constraints in [../../docs/engineering/development-plan.md](../../../docs/engineering/development-plan.md).
- Any benchmark/prototype/evidence for feasibility claims.

## Workflow
1. **State the problem and forces:** requirements (FR/NFR IDs), current behavior, constraints
   (solo maintainer, minimal infra, self-hosted), and open decisions. Label assumptions.
2. **Map the current system:** components, responsibilities, data ownership, trust boundaries, and
   failure modes (Mermaid diagram if it clarifies interactions).
3. **Enumerate options:** include "do nothing/status quo" and at least one simpler alternative;
   evaluate reliability, observability, replay/verification/evidence impact, security, operational
   cost, solo maintainability, and scope.
4. **Choose the smallest coherent design:** prefer modular monolith + PostgreSQL; do not add
   services, Kafka/Redis/K8s, or abstractions without evidence. Explicitly reject overengineering.
5. **Stress the design:** ask what happens on crash/retry/duplicate/concurrency/DB loss/partial
   failure; check separation of execution vs verification, replay vs re-execution, and integrity
   vs truth claims.
6. **Define interfaces/boundaries:** package ownership, data flow, API/event contracts at a high
   level, and what stays out of scope.
7. **Record decisions:** create/update an ADR for significant choices using
   `technical-decision-record`; update architecture/design docs and open questions.
8. **Validate:** confirm links/diagrams render, no contradictions with existing docs, and any
   unverified assumptions are marked. Run `make validate`.

## Constraints
- Do not silently resolve open decisions or finalize API transport/guarantees.
- Do not claim exactly-once execution, deterministic LLM behavior, or cryptographic proof of
  truth/correctness.
- Do not introduce implementation code, speculative endpoints, or unapproved infrastructure.

## Expected outputs
- Architecture proposal/update with diagram(s) where useful, options/trade-offs, boundaries,
  failure-mode notes, ADR(s), updated open questions/assumptions, validation summary.

## Quality checklist
- [ ] Problem, constraints, and assumptions stated separately from verified facts.
- [ ] At least one simpler alternative considered; no premature complexity.
- [ ] Reliability/replay/verification/evidence/security/operational impacts addressed.
- [ ] ADR created/updated for significant decisions; open questions remain explicit.
- [ ] Diagrams/links valid; docs consistent; no prohibited guarantees.
