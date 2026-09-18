# ADR-0001 — Spec-driven control plane

Status: accepted
Date: 2026-09-18

## Context

Observability Agents needs architecture decisions that remain explicit and reviewable rather than being silently introduced by coding agents.

## Decision

- Specifications and acceptance criteria are first-class implementation contracts.
- Agent output cannot override repository authority.
- Changes are verified through deterministic gates and evidence.

## Consequences

Agents must follow this decision status. `proposed` ADRs cannot be treated as confirmed architecture.

## Reversibility

A later ADR may supersede this one with explicit evidence and migration impact.

## Related requirements

See relevant specs under `specs/`.
