# SPEC-007 — Agent Observability

Status: active
Architecture baseline: v1.0.0

## Problem

Agent systems are difficult to debug without correlating model calls, retrieval, tools, policies and acceptance evidence.

## Outcome

Standardize traces, metrics and logs around OpenTelemetry-compatible semantics while minimizing sensitive content capture.

## Non-goals

This spec does not authorize unrelated product/provider choices or production deployment.

## Requirements

### REQ-001 — Trace hierarchy
**Statement:** A run correlates workflow, agent invocation, retrieval, model call, tool call and verification.  
**Priority:** MUST
### REQ-002 — OpenTelemetry
**Statement:** Telemetry uses OpenTelemetry concepts and semantic conventions where applicable.  
**Priority:** MUST
### REQ-003 — Sensitive content off
**Statement:** Raw prompts, outputs and retrieved documents are not recorded by default.  
**Priority:** MUST
### REQ-004 — Cost/usage
**Statement:** Token/usage/cost metadata is captured when provider exposes it and policy permits.  
**Priority:** MUST
### REQ-005 — Evidence links
**Statement:** Acceptance evidence references trace/run identifiers.  
**Priority:** MUST
### REQ-006 — Error taxonomy
**Statement:** Policy blocks, tool errors, model errors and verification failures are distinguishable.  
**Priority:** MUST
### REQ-007 — Backend portability
**Statement:** Telemetry export remains backend-neutral through OTLP-compatible boundaries where practical.  
**Priority:** MUST
### REQ-008 — Retention policy
**Statement:** Production retention requires an explicit privacy/security decision.  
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

- OQ-001: Which telemetry backend/UI will be selected?
- OQ-002: What are production retention periods?

## Risks

- architecture drift if agents bypass authority ordering;
- stale external assumptions;
- accidental privilege expansion;
- evidence that is narrative rather than machine-verifiable.

## Out of scope

Anything not mapped to a requirement in this spec.
