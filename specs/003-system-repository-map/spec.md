# SPEC-003 — System and Repository Maps

Status: active
Architecture baseline: v1.0.0

## Problem

Large context windows do not guarantee that agents understand system boundaries or change impact.

## Outcome

Maintain compact machine/human-readable maps for architecture, repository zones, trust boundaries and impact analysis.

## Non-goals

This spec does not authorize unrelated product/provider choices or production deployment.

## Requirements

### REQ-001 — Context map
**Statement:** A system-context map identifies humans, agents, harness, RAG, tools, code and OCI.  
**Priority:** MUST
### REQ-002 — Repository map
**Statement:** A machine-readable map explains zones, purpose, authority and risk.  
**Priority:** MUST
### REQ-003 — Trust boundaries
**Statement:** Security boundaries are explicitly mapped.  
**Priority:** MUST
### REQ-004 — Data flow
**Statement:** Prompt/context/tool/evidence flows are mapped.  
**Priority:** MUST
### REQ-005 — Impact rules
**Statement:** High-risk path changes declare required review dimensions.  
**Priority:** MUST
### REQ-006 — Map drift
**Statement:** Architecture-changing PRs must update impacted maps.  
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

- OQ-001: Which production services will be added to the runtime map after runtime selection?

## Risks

- architecture drift if agents bypass authority ordering;
- stale external assumptions;
- accidental privilege expansion;
- evidence that is narrative rather than machine-verifiable.

## Out of scope

Anything not mapped to a requirement in this spec.
