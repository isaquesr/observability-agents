# ADR-0002 — Vendor-neutral harness core

Status: accepted
Date: 2026-09-18

## Context

Observability Agents needs architecture decisions that remain explicit and reviewable rather than being silently introduced by coding agents.

## Decision

- Core harness contracts do not depend on a single LLM/coding-agent provider.
- Provider-specific behavior belongs in adapters.

## Consequences

Agents must follow this decision status. `proposed` ADRs cannot be treated as confirmed architecture.

## Reversibility

A later ADR may supersede this one with explicit evidence and migration impact.

## Related requirements

See relevant specs under `specs/`.
