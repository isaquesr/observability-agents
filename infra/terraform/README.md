# OCI Terraform Architecture

This repository knows OCI + Terraform are part of the project, but it does **not** infer the user's tenancy/compartment/network from CLI snippets.

## Baseline

- Terraform core: `>= 1.12.0, < 2.0.0`
- OCI provider: deliberately constrained in `versions.tf`
- New shared state: native `oci` backend
- Object Storage state bucket: versioning required
- Credentials: environment/config/approved workload identity, not committed HCL
- Apply/destroy: human-gated/manual

The S3-compatible OCI state pattern is not the target for new architecture because Oracle documents it as deprecated when native OCI backend is available.

## Directory model

- `bootstrap/` — creates state/KMS prerequisites; normally starts with local state and is manually controlled.
- `environments/dev/` — safe skeleton, no guessed production resources.
- `modules/` — reusable modules added only from approved specs.

Environment topology is intentionally incomplete until SPEC-009 open questions are resolved.
