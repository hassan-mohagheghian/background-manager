# Competitive Analysis

> Status: **Research not yet completed.** This file records the required research plan and
> candidate comparison dimensions; it contains no verified findings yet. Do not present
> competitive claims as facts until sources and dates are recorded below.

## Purpose

Determine whether Tigridia deserves to be built and what defensible differentiation could exist.
Do not assume a market gap exists; identify it through evidence from documentation, pricing,
architecture docs, public issues, reviews, and user interviews.

## Competitors / categories to investigate

### Durable execution and workflow systems
- Temporal — https://temporal.io/
- Restate — https://restate.dev/
- DBOS — https://www.dbos.dev/
- Hatchet — https://hatchet.run/

### Background job systems
- Asynq — https://github.com/hibiken/asynq
- River — https://riverqueue.com/
- Celery — https://docs.celeryq.dev/

### AI observability and evaluation
- LangSmith — https://www.langchain.com/langsmith
- Arize Phoenix — https://phoenix.arize.com/
- Langfuse — https://langfuse.com/

Research additional relevant competitors discovered during the investigation.

## Required comparison matrix (fill during research)

For each competitor capture with source URLs and access date:

| Dimension | Questions |
| --- | --- |
| Main use cases | Who is it for? What workflows? |
| Architecture | Language/runtime, storage, deployment model, hosted/self-hosted |
| Execution model | Durable? Steps? Leases/retries? Human-in-the-loop? |
| Reliability guarantees | At-least-once? Idempotency? Exactly-once claims and scope? |
| Replay capabilities | Deterministic replay? Recorded side effects? Re-execution? |
| Observability | Traces, tool/LLM calls, tokens/cost, search, retention |
| Verification | Policy/assertion/evaluation/approval checks; separation from execution |
| Evidence/audit | Append-only, hash chains, signatures, export, tamper detection |
| SDKs/integrations | Languages, agent frameworks, framework lock-in |
| Licensing | OSS license, source-available, proprietary; commercial terms |
| Known limitations | Docs, issues, discussions, reviews; missing capabilities |
| Developer complaints | Forums, issue trackers, reviews (cite dates/sources) |

## Method and evidence rules

- Prefer primary sources: official docs, source code, licenses, issue trackers; record URLs and
  access dates in a research log.
- Separate verified facts from impressions.
- Compare against the actual problem statement, not feature counts alone.
- Include build-vs-integrate analysis (could Tigridia be a layer on top of an existing engine?).
- Conclusions must state what differentiation is defensible and what is not.

## Outputs to produce

1. Filled comparison matrix per competitor.
2. Summary of unmet needs with evidence.
3. Build/positioning recommendation (build/differentiate/integrate/pivot).
4. Open questions for user interviews.
5. Update to [market-gap-analysis.md](market-gap-analysis.md) and
   [architecture/decisions/](architecture/decisions/README.md) if the plan changes.

## Current status

- [ ] Temporal research
- [ ] Restate research
- [ ] DBOS research
- [ ] Hatchet research
- [ ] Asynq / River / Celery research
- [ ] LangSmith / Phoenix / Langfuse research
- [ ] User interviews
- [ ] Build vs integrate assessment
