# Failure Model

Expected failure classes:

- `BLOCKED_BY_EVIDENCE`
- `POLICY_DENIED`
- `HUMAN_APPROVAL_REQUIRED`
- `TOOL_ERROR`
- `MODEL_ERROR`
- `VALIDATION_FAILED`
- `ACCEPTANCE_FAILED`
- `SECURITY_VIOLATION`
- `CONFLICT_DETECTED`

A system that cannot classify a mutating operation defaults to `HUMAN_APPROVAL_REQUIRED`.
