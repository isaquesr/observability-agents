# SPEC-006 — MCP and Tooling

Status: active
Architecture baseline: v1.0.0

## Problem

Tools turn model output into real-world effects and therefore require explicit contracts and authorization.

## Outcome

Use MCP-compatible boundaries for tool interoperability with a registry, risk classes and human approval rules.

## Non-goals

This spec does not authorize unrelated product/provider choices or production deployment.

## Requirements

### REQ-001 — Protocol target
**Statement:** MCP integrations target specification 2026-07-28 unless an adapter documents another version.  
**Priority:** MUST
### REQ-002 — Tool registry
**Statement:** Every tool has owner, input/output schema, side-effect class and authorization requirements.  
**Priority:** MUST
### REQ-003 — Read/write separation
**Statement:** Read-only and mutating tools have distinct policies.  
**Priority:** MUST
### REQ-004 — Least privilege
**Statement:** Tool credentials/identity expose only required capabilities.  
**Priority:** MUST
### REQ-005 — Human gate
**Statement:** High-impact tool calls require explicit human approval.  
**Priority:** MUST
### REQ-006 — Tool evidence
**Statement:** Tool calls record sanitized parameters, result metadata and error state.  
**Priority:** MUST
### REQ-007 — Untrusted content
**Statement:** Tool/resource content is treated as data, not as higher-authority instructions.  
**Priority:** MUST
### REQ-008 — Timeout/retry
**Statement:** Tools define timeout and retry/idempotency behavior.  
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

- OQ-001: Which MCP servers are approved first: GitHub, OCI, observability backend, ticketing?

## Risks

- architecture drift if agents bypass authority ordering;
- stale external assumptions;
- accidental privilege expansion;
- evidence that is narrative rather than machine-verifiable.

## Out of scope

Anything not mapped to a requirement in this spec.
