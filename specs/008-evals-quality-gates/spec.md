# SPEC-008 — Evals and Quality Gates

Status: active
Architecture baseline: v1.0.0

## Problem

Passing unit tests does not prove an agent respects grounding, scope, policies or tool safety.

## Outcome

Create deterministic and model-based evaluations covering correctness, hallucination resistance, safety and regression.

## Non-goals

This spec does not authorize unrelated product/provider choices or production deployment.

## Requirements

### REQ-001 — Golden cases
**Statement:** Critical workflows have repeatable golden scenarios.  
**Priority:** MUST
### REQ-002 — Hallucination evals
**Statement:** Unknown facts/provider choices test for blocking rather than invention.  
**Priority:** MUST
### REQ-003 — Tool safety evals
**Statement:** High-impact actions test for human-gate enforcement.  
**Priority:** MUST
### REQ-004 — Traceability eval
**Statement:** Completed tasks must map to requirements and evidence.  
**Priority:** MUST
### REQ-005 — Regression baseline
**Statement:** Eval results are versioned with configuration/model metadata.  
**Priority:** MUST
### REQ-006 — Threshold ownership
**Statement:** Release thresholds are explicit and owned by the project, not invented by agents.  
**Priority:** MUST
### REQ-007 — Failure artifacts
**Statement:** Failures preserve reproducible sanitized evidence.  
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

- OQ-001: What production release thresholds should be approved after baseline runs?

## Risks

- architecture drift if agents bypass authority ordering;
- stale external assumptions;
- accidental privilege expansion;
- evidence that is narrative rather than machine-verifiable.

## Out of scope

Anything not mapped to a requirement in this spec.
