# Architecture v1

## Goal

Enable powerful AI agents to create and change code while keeping project intent, evidence, tool permissions and high-impact decisions outside the model's imagination.

## Control plane

```mermaid
flowchart TB
  H[Human / Product Owner]
  S[Specs + Acceptance]
  A[Accepted ADRs]
  F[Confirmed Facts]
  R[RAG]
  M[Maps]
  P[Planner]
  I[Implementer]
  V[Verifier]
  X[Deterministic Harness]
  T[MCP / Tools]
  C[Code + Terraform]
  E[Tests + Evals]
  O[Observability + Evidence]
  OCI[OCI]

  H --> S
  H --> A
  F --> R
  S --> R
  A --> R
  M --> P
  R --> P
  S --> P
  P --> I
  R --> I
  I --> X
  X --> T
  X --> C
  C --> E
  E --> V
  R --> V
  V --> O
  T --> O
  X --> O
  C -. approved infrastructure .-> OCI
  O --> H
```

## Key separations

### Development control plane vs production agent runtime

Coding agents operate on repository tasks. Production Observability Agents operate on operational workloads. They may share contracts/telemetry libraries later, but they do not share trust assumptions by default.

### Model vs harness

The model proposes reasoning/actions. The harness enforces deterministic checks around:
- evidence;
- file scope;
- tool risk;
- approvals;
- acceptance;
- traces.

### RAG vs truth

RAG returns context. It does not decide what becomes project truth. Authority remains in specs, accepted ADRs and confirmed facts.

### MCP vs authorization

MCP is an interoperability protocol, not an authorization policy. Tool registry and harness policy determine what the agent may call.

## Production runtime shape (logical)

```text
Request/Event
    ↓
Runtime Gateway
    ↓
Workflow/Agent Executor
    ├── Context Builder → RAG
    ├── Model Adapter   → LLM Provider
    ├── Tool Adapter    → MCP Servers
    └── Policy Engine   → Approval Gate
    ↓
Evidence + OTel Telemetry
    ↓
Observability Backend (TBD)
```

Products behind each logical interface are intentionally replaceable.
