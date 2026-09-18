# SPEC-001 — Agent Platform Foundation

Status: active
Architecture baseline: v1.0.0

## Problem

Powerful coding agents can generate plausible code while silently filling gaps in project context.

## Outcome

Establish a vendor-neutral engineering control plane based on specs, grounded knowledge, maps, role contracts, deterministic gates and evidence.

## Non-goals

This spec does not authorize unrelated product/provider choices or production deployment.

## Requirements

### REQ-001 — Spec gate
**Statement:** No feature implementation is ready without an active spec containing stable requirement IDs.  
**Priority:** MUST
### REQ-002 — Grounded facts
**Statement:** Project facts carry status and provenance; unknown facts remain unknown.  
**Priority:** MUST
### REQ-003 — RAG provenance
**Statement:** Every retrievable chunk preserves source identity, locator, revision and content hash.  
**Priority:** MUST
### REQ-004 — Role separation
**Statement:** Planning, implementation and verification are logically separate roles.  
**Priority:** MUST
### REQ-005 — Traceability
**Statement:** Completed work traces requirement to task, code/change, test and evidence.  
**Priority:** MUST
### REQ-006 — Fail closed
**Statement:** Material unknowns block implementation.  
**Priority:** MUST
### REQ-007 — Infrastructure safety
**Statement:** Automated Terraform apply/destroy is prohibited.  
**Priority:** MUST
### REQ-008 — Secret isolation
**Statement:** Secrets are excluded from repository knowledge and prompts.  
**Priority:** MUST
### REQ-009 — Agent portability
**Statement:** Core repository contracts are independent from one model/coding-agent vendor.  
**Priority:** MUST
### REQ-010 — Executable verification
**Statement:** The repository provides deterministic checks executable locally and in CI.  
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

- OQ-001: Which production runtime will host Observability Agents?
- OQ-002: Which LLM/provider is production-approved?

## Risks

- architecture drift if agents bypass authority ordering;
- stale external assumptions;
- accidental privilege expansion;
- evidence that is narrative rather than machine-verifiable.

## Out of scope

Anything not mapped to a requirement in this spec.
