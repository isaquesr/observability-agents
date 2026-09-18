# Runbook — Agent-Guided Development

## 1. Start from a spec

Do not ask an agent "build X" against an empty architecture. Create/update the spec first.

## 2. Resolve material unknowns

Use `knowledge/project-facts.yaml`, accepted ADRs and official references. If a material question remains, record it and block implementation.

## 3. Plan

The planner maps requirements to files, interfaces, risks and tests.

## 4. Task

Break work into bounded tasks with allowed files and verification.

## 5. Implement

The implementer handles one bounded task at a time.

## 6. Verify locally

```bash
make verify
make test
```

## 7. Evaluate

Run relevant cases in `evals/`.

## 8. Independent verification

The verifier checks repository evidence, not just the implementer's explanation.

## 9. PR

Open a PR with requirement/task/evidence mapping.

## 10. High-impact operations

Terraform apply, IAM changes, production deploys, destructive actions and secret operations require a separate explicit approval.
