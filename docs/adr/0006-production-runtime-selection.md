# ADR-0006 — Production runtime selection remains open

Status: proposed
Date: 2026-09-18

## Context

Observability Agents needs architecture decisions that remain explicit and reviewable rather than being silently introduced by coding agents.

## Decision

- Do not select OKE, Compute, Functions, Container Instances or an orchestration framework without workload evidence.
- Runtime selection must evaluate concurrency, long-running tasks, identity, networking, cost and operations.

## Consequences

Agents must follow this decision status. `proposed` ADRs cannot be treated as confirmed architecture.

## Reversibility

A later ADR may supersede this one with explicit evidence and migration impact.

## Related requirements

See relevant specs under `specs/`.
