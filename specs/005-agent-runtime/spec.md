# SPEC-005 — Production Agent Runtime

Status: active
Architecture baseline: v1.0.0

## Problem

Development agents and production Observability Agents have different trust, scaling and lifecycle requirements.

## Outcome

Define production runtime boundaries without prematurely choosing an orchestration framework or compute product.

## Non-goals

This spec does not authorize unrelated product/provider choices or production deployment.

## Requirements

### REQ-001 — Runtime boundary
**Statement:** Production agent execution is separated from the development coding-agent harness.  
**Priority:** MUST
### REQ-002 — Stateless-first
**Statement:** Agent workers should be replaceable and keep durable state in explicit stores.  
**Priority:** MUST
### REQ-003 — Identity
**Statement:** Each agent/workflow/run has stable identity for authorization and telemetry.  
**Priority:** MUST
### REQ-004 — Timeout/cancellation
**Statement:** Runs support bounded execution and cancellation.  
**Priority:** MUST
### REQ-005 — Idempotency
**Statement:** Retriable actions use idempotency where external systems support it.  
**Priority:** MUST
### REQ-006 — Concurrency control
**Statement:** Concurrent agent actions must avoid conflicting mutations.  
**Priority:** MUST
### REQ-007 — Provider abstraction
**Statement:** LLM invocation is behind a provider-neutral interface.  
**Priority:** MUST
### REQ-008 — Deployment ADR
**Statement:** Compute/orchestration product selection requires an accepted ADR.  
**Priority:** MUST

## Constraints

- Root `AGENTS.md` and `specs/000-constitution.md` apply.
- Material unknowns remain explicit.
- High-impact operations require human gates.

## Security / privacy

No spec authorizes putting secrets or private keys in prompts, RAG or Git.

## Observability

Implementation evidence must expose run/test identifiers without requiring raw sensitive prompt capture.

## Open questions

- OQ-001: OKE vs Compute vs Functions vs Container Instances?
- OQ-002: Which queue/state store is required?

## Risks

- architecture drift if agents bypass authority ordering;
- stale external assumptions;
- accidental privilege expansion;
- evidence that is narrative rather than machine-verifiable.

## Out of scope

Anything not mapped to a requirement in this spec.
