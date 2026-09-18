# ADR-0007 — Production RAG storage remains open

Status: proposed
Date: 2026-09-18

## Context

Observability Agents needs architecture decisions that remain explicit and reviewable rather than being silently introduced by coding agents.

## Decision

- Define retrieval contract before selecting vector/search product.
- Selection must be benchmarked using project evals and operational constraints.

## Consequences

Agents must follow this decision status. `proposed` ADRs cannot be treated as confirmed architecture.

## Reversibility

A later ADR may supersede this one with explicit evidence and migration impact.

## Related requirements

See relevant specs under `specs/`.
