# Observability Agents

Spec-driven, evidence-grounded engineering platform for building **Observability Agents** with powerful coding agents while minimizing hallucination, uncontrolled architectural drift, and unsafe tool execution.

> Repository architecture version: **1.0.0**
> Generated/verified: **2026-09-18**

## Why this repository exists

AI coding agents are useful when they operate inside a strong engineering control plane. This repository makes the control plane the source of truth:

```text
FACTS + SOURCES
      ↓
     RAG
      ↓
     SPEC
      ↓
     PLAN
      ↓
     TASK
      ↓
 IMPLEMENTATION
      ↓
 TESTS + EVALS
      ↓
   VERIFIER
      ↓
   EVIDENCE
      ↓
 HUMAN / PR GATE
```

A model response is never evidence by itself.

## Architectural layers

| Layer | Responsibility |
|---|---|
| `specs/` | What/why, requirements and acceptance criteria |
| `knowledge/` | Project truth ledger, glossary and source catalog |
| `rag/` | Retrieval contracts, authority model, chunk/provenance schemas |
| `maps/` | System, trust, data, repository and change-impact maps |
| `agents/` | Role contracts and stop conditions |
| `harness/` | Deterministic policy + orchestration contracts |
| `mcp/` | MCP protocol target, tool registry and authorization boundaries |
| `observability/` | Trace/evidence model and telemetry conventions |
| `evals/` | Golden, safety, hallucination and regression evaluations |
| `infra/terraform/` | OCI infrastructure boundary and safe Terraform baseline |
| `.github/` | Copilot instructions, PR templates and CI gates |
| `src/oa_harness/` | Executable vendor-neutral verification harness |

## Hard rules

1. **No spec, no feature implementation.**
2. `unknown` never becomes `confirmed` because a model guessed it.
3. Material unknowns fail closed as `BLOCKED_BY_EVIDENCE`.
4. Every completed change traces `REQ → TASK → FILE → TEST → EVIDENCE`.
5. RAG chunks without provenance are invalid.
6. Secrets never enter repository knowledge or prompts.
7. Terraform automation may `fmt`, `validate` and `plan`; autonomous `apply` is forbidden.
8. IAM, production deploy, destructive operations and secret access require an explicit human gate.
9. Models/providers are adapters; project truth is vendor-neutral.
10. A verifier checks repository evidence independently of the implementer's narrative.

## Quick start

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"

make verify
make test
```

Create a new spec:

```bash
python3 scripts/new_spec.py 013 "my feature"
```

Inspect architecture:

```bash
cat maps/system-context.md
cat docs/architecture/architecture-v1.md
```

## Development workflow

```text
1. /spec       define behavior, constraints, open questions
2. /clarify    resolve material unknowns
3. /plan       design implementation without changing requirements
4. /tasks      create bounded work units
5. implement   one task at a time
6. test/eval   generate machine evidence
7. verify      independent verification
8. PR          human review / approval
```

See `docs/runbooks/agent-development.md`.

## Current grounded project facts

The repository is intentionally conservative. Facts already established in the project are recorded in `knowledge/project-facts.yaml`. The project currently confirms:

- Observability Agents / AgentOps is the project domain.
- LLMs, MCP and agent harnesses are part of the architecture space.
- OCI is the infrastructure environment being worked on.
- Terraform is used for infrastructure/state work.
- Development may use ChatGPT, GitHub Copilot, Cursor/other coding agents.
- The desired workflow is spec-driven and explicitly anti-hallucination.

Product choices not yet confirmed by the project remain `unknown` or are recorded as explicit architecture decisions.

## Compatibility anchors

The repository design is aligned with:
- GitHub Spec Kit's current spec-driven workflow model.
- GitHub Copilot repository/path/agent instructions.
- MCP specification target `2026-07-28`.
- OpenTelemetry semantic conventions as the telemetry interoperability layer.
- Terraform OCI native backend for OCI Object Storage (Terraform >= 1.12).

See `docs/references/official-sources.md`.

## Important distinction

This repository is the **engineering control plane** and architecture source of truth. It does not assume that the development harness and the future production Observability Agents runtime are the same program.
