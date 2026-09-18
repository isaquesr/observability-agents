# GitHub Copilot Instructions

This repository is spec-driven.

Before changing code:
1. read root `AGENTS.md`;
2. locate the active spec;
3. identify `REQ-*`, `ACC-*`, and task IDs;
4. read accepted ADRs and confirmed facts relevant to the task;
5. declare intended file scope.

Do not implement if a material decision is unknown. Return `BLOCKED_BY_EVIDENCE`.

Repository facts are not inferred from previous model output.

Infrastructure rules:
- never embed credentials;
- never add automated `terraform apply` or `destroy`;
- validate and plan only;
- IAM broadening requires explicit human review.

Every implementation must be explainable through:
`Requirement → Task → Change → Test → Evidence`.
