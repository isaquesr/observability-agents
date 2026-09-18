# Architecture Status

Architecture baseline: **v1.0.0**

## Accepted at repository level

- Spec-driven change control.
- Evidence/provenance model.
- Role separation between planning, implementation and verification.
- Fail-closed material unknown handling.
- Vendor-neutral harness core.
- MCP as the external tool interoperability boundary.
- OpenTelemetry as the telemetry interoperability boundary.
- OCI + Terraform infrastructure boundary.
- Native OCI Terraform backend target for new state.
- Explicit human gates for high-impact actions.

## Deliberately unresolved deployment choices

These remain project decisions, not model guesses:

- production LLM provider/model;
- production vector database;
- final production agent orchestration framework;
- final observability storage/backend/UI;
- production OCI compute target (OKE, Compute, Functions, Container Instances, etc.);
- exact tenancy/compartment/network topology;
- identity model for production workloads.

Each unresolved choice has an ADR/spec path and a blocking rule where appropriate.
