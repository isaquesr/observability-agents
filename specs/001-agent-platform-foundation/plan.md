# Plan — SPEC-001

Status: architecture-baseline

## Requirements covered

All requirements in `001-agent-platform-foundation/spec.md`.

## Architecture approach

Implement the capability through repository contracts first. Product/provider adapters may be added only when the active spec and ADR authorize them.

## Expected zones

- `knowledge/`
- `rag/`
- `maps/`
- `agents/`
- `harness/`
- `mcp/`
- `observability/`
- `evals/`
- `src/oa_harness/`
- `infra/terraform/` where applicable

## Security

Fail closed for material unknowns. Use least privilege and human gates for high-impact actions.

## Verification

`python3 scripts/verify_repo.py` plus requirement-specific tests/evals.

## Rollback

Repository changes are PR/revert based. Cloud/runtime mutation is outside this baseline plan unless separately approved.
