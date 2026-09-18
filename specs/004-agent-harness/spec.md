# SPEC-004 — Agent Harness

Status: active
Architecture baseline: v1.0.0

## Problem

A prompt alone cannot reliably enforce scope, tool safety, evidence or stop conditions.

## Outcome

Create a deterministic harness contract that validates preconditions, policies, outputs and evidence around model-driven work.

## Non-goals

This spec does not authorize unrelated product/provider choices or production deployment.

## Requirements

### REQ-001 — Task envelope
**Statement:** Every run has spec, requirements, task, allowed paths and tool permissions.  
**Priority:** MUST
### REQ-002 — Preflight
**Statement:** The harness validates required evidence before implementation.  
**Priority:** MUST
### REQ-003 — Policy gate
**Statement:** Tool actions are checked against risk policies.  
**Priority:** MUST
### REQ-004 — Postflight
**Statement:** Outputs are verified against acceptance/evidence rules.  
**Priority:** MUST
### REQ-005 — Independent verifier
**Statement:** Verifier does not trust implementer narrative without repository evidence.  
**Priority:** MUST
### REQ-006 — Structured run record
**Statement:** Each run emits a structured record with inputs, decisions, actions and results.  
**Priority:** MUST
### REQ-007 — Provider adapter
**Statement:** Model/provider integrations are adapters behind a stable harness contract.  
**Priority:** MUST
### REQ-008 — Deterministic core
**Statement:** Critical safety checks do not depend on an LLM judgment.  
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

- OQ-001: Which model adapters are first priority for runtime automation?

## Risks

- architecture drift if agents bypass authority ordering;
- stale external assumptions;
- accidental privilege expansion;
- evidence that is narrative rather than machine-verifiable.

## Out of scope

Anything not mapped to a requirement in this spec.
