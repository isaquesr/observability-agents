# SPEC-012 — Human Approval Gates

Status: active
Architecture baseline: v1.0.0

## Problem

Some correct-looking agent actions can be irreversible, privileged or costly.

## Outcome

Define consistent action classes and explicit approvals before high-impact effects.

## Non-goals

This spec does not authorize unrelated product/provider choices or production deployment.

## Requirements

### REQ-001 — Risk classes
**Statement:** Tool/actions are classified read, bounded-write, high-impact or prohibited.  
**Priority:** MUST
### REQ-002 — Explicit approval
**Statement:** High-impact actions require approval tied to the proposed action.  
**Priority:** MUST
### REQ-003 — Approval scope
**Statement:** Approval has actor, action, target and expiry/run scope.  
**Priority:** MUST
### REQ-004 — Revalidation
**Statement:** Changed parameters invalidate prior approval when material.  
**Priority:** MUST
### REQ-005 — Audit evidence
**Statement:** Approval/refusal is preserved in run evidence.  
**Priority:** MUST
### REQ-006 — Default deny
**Statement:** Unclassified mutating operations are high-impact by default.  
**Priority:** MUST
### REQ-007 — Prohibited automation
**Statement:** Destructive state recovery, secret export and privilege-escalation patterns are never automatic.  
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

- OQ-001: Which UI/workflow will capture production human approvals?

## Risks

- architecture drift if agents bypass authority ordering;
- stale external assumptions;
- accidental privilege expansion;
- evidence that is narrative rather than machine-verifiable.

## Out of scope

Anything not mapped to a requirement in this spec.
