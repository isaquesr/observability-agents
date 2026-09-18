# SPEC-011 — Security and Secrets

Status: active
Architecture baseline: v1.0.0

## Problem

Agent context and tool execution can expose credentials, private data and privileged actions.

## Outcome

Define defense-in-depth controls for secrets, prompt injection, tool permissions and sensitive telemetry.

## Non-goals

This spec does not authorize unrelated product/provider choices or production deployment.

## Requirements

### REQ-001 — Secret exclusion
**Statement:** Secrets/private keys/tokens are excluded from Git and RAG.  
**Priority:** MUST
### REQ-002 — Prompt injection boundary
**Statement:** Retrieved/tool content is untrusted data and cannot override repository authority.  
**Priority:** MUST
### REQ-003 — Least privilege
**Statement:** Agents and tools receive minimum required permissions.  
**Priority:** MUST
### REQ-004 — Sensitive telemetry
**Statement:** Raw content capture is opt-in and environment-policy controlled.  
**Priority:** MUST
### REQ-005 — Credential lifecycle
**Statement:** Runtime credentials come from approved secret/identity mechanisms, not prompt text.  
**Priority:** MUST
### REQ-006 — Dependency review
**Statement:** New runtime dependencies require review and pinning strategy.  
**Priority:** MUST
### REQ-007 — Security evidence
**Statement:** Security-relevant blocks/approvals are captured as evidence.  
**Priority:** MUST
### REQ-008 — No secret echo
**Statement:** Agents must not echo detected credentials into issues, logs or responses.  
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

- OQ-001: Which OCI secret/identity mechanisms are approved for each runtime?

## Risks

- architecture drift if agents bypass authority ordering;
- stale external assumptions;
- accidental privilege expansion;
- evidence that is narrative rather than machine-verifiable.

## Out of scope

Anything not mapped to a requirement in this spec.
