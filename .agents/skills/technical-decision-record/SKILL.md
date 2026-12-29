---
name: technical-decision-record
description: Write or update an Architecture Decision Record (ADR) for Tigridia with context, alternatives, decision, and consequences. Use when a significant technical or process decision is proposed, changed, superseded, or when an open question needs a documented decision path.
---

# Technical Decision Record

## Activation conditions
- A significant architectural, technology, process, or guarantee decision is made or proposed.
- An existing ADR needs superseding or an open decision needs a structured record.
- Not for routine small changes with no lasting trade-offs.

## Required context
- Decision question, evidence/prototypes/research, constraints, and stakeholders.
- [../../docs/architecture/decisions/README.md](../../../docs/architecture/decisions/README.md),
  [0000-template.md](../../../docs/architecture/decisions/0000-template.md), related docs/open
  questions, and [../../docs/vision.md](../../../docs/vision.md) principles.

## Workflow
1. **Pick the next ADR number** (do not reuse/rewrite accepted ADRs; supersede with a new one).
2. **Write Context:** problem, forces, constraints, verified facts, assumptions, related FR/NFR/
   ADRs. Separate facts from hypotheses.
3. **List Options:** include status quo and at least one simpler alternative; for each give
   description, pros, cons, risks, cost/operational burden.
4. **State Decision:** what is chosen, what is explicitly not chosen, and what remains open.
   Use status values from the ADR README (`Proposed`, `Accepted (planning)`, `Open`, etc.).
5. **Document Consequences:** positive/negative effects, follow-ups, mitigations, what becomes
   harder, validation needed before implementation.
6. **Update index and links:** add to `decisions/README.md`; link from affected docs/open
   questions; update or supersede related ADRs.
7. **Validate:** run `make validate`; ensure Mermaid/links valid and no contradictory statements.

## Constraints
- Do not present unvalidated hypotheses as accepted facts; do not backdate or falsify evidence.
- Do not rewrite accepted ADR history; supersede instead.
- Do not write product code; decision records are documentation.

## Expected outputs
- New/updated ADR file named `NNNN-kebab-title.md`, index entry, cross-links, updated open
  questions/validation notes.

## Quality checklist
- [ ] Status accurate; date and deciders recorded (or marked TBD deliberately).
- [ ] At least two options with real trade-offs and simpler alternative considered.
- [ ] Consequences/risks/validation requirements explicit.
- [ ] Related docs/ADRs/open questions updated; no duplicate or conflicting decisions.
