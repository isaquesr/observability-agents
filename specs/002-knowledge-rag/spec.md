# SPEC-002 — Knowledge and RAG

Status: active
Architecture baseline: v1.0.0

## Problem

Agents need context but unrestricted retrieval can mix stale, low-authority or untraceable information.

## Outcome

Provide a provenance-preserving retrieval architecture with authority-aware filtering and explicit freshness/status.

## Non-goals

This spec does not authorize unrelated product/provider choices or production deployment.

## Requirements

### REQ-001 — Source registry
**Statement:** Every RAG source has stable ID, authority, revision, status and origin.  
**Priority:** MUST
### REQ-002 — Chunk provenance
**Statement:** Every chunk carries source ID, locator and SHA-256 of chunk content.  
**Priority:** MUST
### REQ-003 — Authority ordering
**Statement:** Retrieval and synthesis respect repository source authority.  
**Priority:** MUST
### REQ-004 — Freshness
**Statement:** Sources may be active, stale, superseded or quarantined.  
**Priority:** MUST
### REQ-005 — Secret exclusion
**Statement:** Ingestion rejects configured secret/private-key patterns.  
**Priority:** MUST
### REQ-006 — Bounded retrieval
**Statement:** Agents request context for specific requirements/tasks rather than loading the whole corpus.  
**Priority:** MUST
### REQ-007 — Citation contract
**Statement:** Agent claims based on retrieved content retain source IDs in evidence.  
**Priority:** MUST
### REQ-008 — No truth promotion
**Statement:** RAG retrieval never promotes inferred/proposed content into confirmed project truth.  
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

- OQ-001: Which production vector/search backend will be selected?
- OQ-002: Which external corpora are approved for ingestion?

## Risks

- architecture drift if agents bypass authority ordering;
- stale external assumptions;
- accidental privilege expansion;
- evidence that is narrative rather than machine-verifiable.

## Out of scope

Anything not mapped to a requirement in this spec.
