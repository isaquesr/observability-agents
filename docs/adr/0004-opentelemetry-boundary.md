# ADR-0004 — OpenTelemetry as telemetry interoperability boundary

Status: accepted
Date: 2026-09-18

## Context

Observability Agents needs architecture decisions that remain explicit and reviewable rather than being silently introduced by coding agents.

## Decision

- Use OpenTelemetry concepts/OTLP-compatible export where practical.
- Raw GenAI content capture is off by default because it can contain sensitive information.

## Consequences

Agents must follow this decision status. `proposed` ADRs cannot be treated as confirmed architecture.

## Reversibility

A later ADR may supersede this one with explicit evidence and migration impact.

## Related requirements

See relevant specs under `specs/`.
