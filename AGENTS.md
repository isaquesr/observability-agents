# AGENTS.md — Repository Constitution for AI Agents

Applies to every AI coding agent operating in this repository.

## Authority order

1. Active `specs/**/spec.md`
2. Active `specs/**/acceptance.md`
3. Accepted ADRs in `docs/adr/`
4. `knowledge/project-facts.yaml` entries with `status: confirmed`
5. Approved `plan.md`
6. Current bounded task
7. Source code and tests
8. Official external documentation referenced by the task
9. General model knowledge

Lower authority MUST NOT override higher authority.

## Before editing

You MUST report:
- active spec ID;
- REQ IDs being implemented;
- ACC IDs being satisfied;
- intended file scope;
- grounded facts/ADRs used;
- material unknowns, if any.

If a material unknown exists, return exactly:

`BLOCKED_BY_EVIDENCE: <missing evidence or decision>`

and do not implement around it.

## Anti-hallucination rules

Never invent:
- requirements;
- files or APIs that have not been verified;
- OCI compartments, OCIDs, IAM groups/policies or networking;
- schema fields;
- provider capabilities;
- library/API versions;
- production architecture choices;
- secrets or credentials.

Never promote `proposed`, `inferred` or `unknown` facts to `confirmed`.

## Change discipline

- Make the smallest change that satisfies the task.
- Do not perform opportunistic architectural refactors.
- Architecture changes require an ADR update.
- New external dependencies require justification.
- New MCP tools require registry + risk classification.
- New telemetry attributes must be reviewed for sensitive-content risk.
- High-impact tool actions require a human gate.

## Infrastructure

Allowed autonomously:
- `terraform fmt`
- `terraform validate`
- static/security lint
- `terraform plan` in an explicitly selected environment

Not allowed autonomously:
- `terraform apply`
- `terraform destroy`
- IAM privilege expansion
- production deploy
- secret rotation/deletion
- state mutation/recovery

## Definition of Done

A task is done only when:
- relevant tests pass;
- acceptance evidence exists;
- requirement traceability is complete;
- maps/ADRs are updated if architecture changed;
- `python3 scripts/verify_repo.py` passes;
- no new untracked assumption was introduced.
