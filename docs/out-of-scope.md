# Explicitly Excluded Features (Initial)

> These are out of scope for the initial MVP unless an ADR documents new evidence and approval.

## Out of scope

- **Exactly-once execution across arbitrary external systems** — not claimed or targeted.
- **General-purpose workflow engine / BPMN-style authoring DSL** — integrate with existing
  runtimes rather than rebuild orchestration platforms.
- **Replacing Temporal, Restate, LangSmith, or job queues** — no duplicate feature sets without a
  demonstrated advantage.
- **Kubernetes-first deployment / operator / multi-region HA** — Docker Compose/self-hosted
  single PostgreSQL first.
- **Additional infrastructure such as Kafka, Redis, Elasticsearch** — only if architecture and
  requirements justify it via ADR.
- **Microservice decomposition** — start as a modular monolith; split only with evidence.
- **Cryptographic proof of business correctness or truthful agent decisions** — evidence
  integrity only under stated trust assumptions.
- **LLM output determinism claims / model evaluation platform** — replay records LLM I/O; it
  does not make model behavior deterministic or replace evaluation suites.
- **Broad agent-framework adapter suite at MVP** — choose one or two integrations/use cases first.
- **Multi-tenant SaaS billing/control plane** — self-hosted open-source tool first; tenancy design
  still required for safe shared deployments before multi-tenant use.
- **GUI/dashboard as an MVP requirement** — API/SDK/trace inspection first; UI validated later.
- **Sandboxing arbitrary user code** — worker executes trusted code; untrusted code isolation is
  a separate design problem.
- **Public stable API/SDK versioning guarantees before MVP validation.**
