# SPEC-009 — OCI Infrastructure

Status: active
Architecture baseline: v1.0.0

## Problem

Cloud architecture and Terraform state are high-impact and cannot be safely inferred from local CLI configuration or partial history.

## Outcome

Provide an OCI/Terraform architecture boundary with secure state, environment separation and human-gated deployment.

## Non-goals

This spec does not authorize unrelated product/provider choices or production deployment.

## Requirements

### REQ-001 — Terraform baseline
**Statement:** Terraform core target is >=1.12 for new OCI native backend usage.  
**Priority:** MUST
### REQ-002 — Native OCI state
**Statement:** New remote state targets the OCI backend/Object Storage rather than deprecated S3-compatible mode.  
**Priority:** MUST
### REQ-003 — State protection
**Statement:** State storage requires versioning, encryption strategy and least-privilege access.  
**Priority:** MUST
### REQ-004 — Environment separation
**Statement:** State keys and environment configuration are separated.  
**Priority:** MUST
### REQ-005 — No credentials in HCL
**Statement:** Credentials/private keys/passphrases are not committed.  
**Priority:** MUST
### REQ-006 — No autonomous apply
**Statement:** CI/agents do not run apply/destroy automatically.  
**Priority:** MUST
### REQ-007 — Topology spec
**Statement:** Compartment, network, compute, KMS and IAM topology requires explicit environment specs.  
**Priority:** MUST
### REQ-008 — Provider pinning
**Statement:** OCI provider/core constraints are versioned and deliberately upgraded.  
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

- OQ-001: Exact tenancy/compartment topology?
- OQ-002: Target compute/runtime?
- OQ-003: KMS/state bucket design for each environment?

## Risks

- architecture drift if agents bypass authority ordering;
- stale external assumptions;
- accidental privilege expansion;
- evidence that is narrative rather than machine-verifiable.

## Out of scope

Anything not mapped to a requirement in this spec.
