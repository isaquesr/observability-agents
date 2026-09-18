# Runbook — Terraform on OCI

## Baseline

- Terraform >= 1.12 for new native OCI backend use.
- OCI provider version is deliberately constrained.
- State is remote in OCI Object Storage for shared/live environments.
- State bucket versioning is required by the architecture.
- Credentials remain outside Git/HCL.

## Safe local workflow

```bash
terraform fmt -check -recursive
terraform init -backend=false
terraform validate
```

Environment-specific remote initialization must use an approved backend config and identity.

`terraform apply` is never an automatic coding-agent step.
