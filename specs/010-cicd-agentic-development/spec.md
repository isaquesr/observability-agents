# SPEC-010 — CI/CD and Agentic Development

Status: active
Architecture baseline: v1.0.0

## Problem

Agent-generated changes need the same or stronger automated quality gates as human changes.

## Outcome

Create CI workflows that validate repository contracts and keep deploy/apply separated behind approval.

## Non-goals

This spec does not authorize unrelated product/provider choices or production deployment.

## Requirements

### REQ-001 — PR verification
**Statement:** Every PR runs repository verification and unit tests.  
**Priority:** MUST
### REQ-002 — Path gates
**Statement:** Terraform changes run dedicated safety/static checks.  
**Priority:** MUST
### REQ-003 — No hidden deployment
**Statement:** Validation CI must not deploy infrastructure.  
**Priority:** MUST
### REQ-004 — Artifact evidence
**Statement:** CI results are usable as PR evidence.  
**Priority:** MUST
### REQ-005 — Least permissions
**Statement:** Workflows use minimal GitHub permissions.  
**Priority:** MUST
### REQ-006 — Agent PR parity
**Statement:** Agent-authored PRs follow the same review/evidence requirements.  
**Priority:** MUST
### REQ-007 — Release separation
**Statement:** Production release workflow is a separate future spec requiring environment approvals.  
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

- OQ-001: Which deployment environments and GitHub Environments will be configured?

## Risks

- architecture drift if agents bypass authority ordering;
- stale external assumptions;
- accidental privilege expansion;
- evidence that is narrative rather than machine-verifiable.

## Out of scope

Anything not mapped to a requirement in this spec.
