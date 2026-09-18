---
applyTo: "infra/terraform/**/*.{tf,hcl,tfvars}"
---
Terraform is high-impact code.
Never put credentials, passphrases, private keys or secret values in configuration.
Do not add autonomous apply/destroy behavior.
Use native OCI backend for new state where compatible.
All new resources must map to an active spec and accepted architecture decision.
