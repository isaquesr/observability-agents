# ADR-0005 — Native OCI backend for new Terraform state

Status: accepted
Date: 2026-09-18

## Context

Observability Agents needs architecture decisions that remain explicit and reviewable rather than being silently introduced by coding agents.

## Decision

- Target Terraform >=1.12 and the OCI backend for new shared state.
- Do not build new architecture on the deprecated OCI S3-compatible state pattern.
- Require bucket versioning and least-privilege access.

## Consequences

Agents must follow this decision status. `proposed` ADRs cannot be treated as confirmed architecture.

## Reversibility

A later ADR may supersede this one with explicit evidence and migration impact.

## Related requirements

See relevant specs under `specs/`.
