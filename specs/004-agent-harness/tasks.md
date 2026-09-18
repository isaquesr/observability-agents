# Tasks — SPEC-004

These tasks establish the architecture contract. Runtime/product implementations may create follow-on tasks after decisions are grounded.

- [x] TASK-001 — REQ-001 — architecture contract: Task envelope
  - scope: repository architecture baseline
  - verification: repository static gates and review
- [x] TASK-002 — REQ-002 — architecture contract: Preflight
  - scope: repository architecture baseline
  - verification: repository static gates and review
- [x] TASK-003 — REQ-003 — architecture contract: Policy gate
  - scope: repository architecture baseline
  - verification: repository static gates and review
- [x] TASK-004 — REQ-004 — architecture contract: Postflight
  - scope: repository architecture baseline
  - verification: repository static gates and review
- [x] TASK-005 — REQ-005 — architecture contract: Independent verifier
  - scope: repository architecture baseline
  - verification: repository static gates and review
- [x] TASK-006 — REQ-006 — architecture contract: Structured run record
  - scope: repository architecture baseline
  - verification: repository static gates and review
- [x] TASK-007 — REQ-007 — architecture contract: Provider adapter
  - scope: repository architecture baseline
  - verification: repository static gates and review
- [x] TASK-008 — REQ-008 — architecture contract: Deterministic core
  - scope: repository architecture baseline
  - verification: repository static gates and review

Runtime follow-on (deterministic `oa-harness run`; no LLM/OCI/GitHub/Terraform execution):

- [x] TASK-009 — REQ-001, REQ-002, REQ-006 — load envelope, preflight, CLI `run`, structured RunRecord
  - scope: `src/oa_harness/cli.py`, `src/oa_harness/models.py`, `src/oa_harness/runner.py`, `src/oa_harness/trace.py`
  - verification: `tests/test_runner.py`
- [x] TASK-010 — REQ-003, REQ-008 — enforce tool policy without executing tools or LLM judgment
  - scope: `src/oa_harness/policy.py`
  - verification: `tests/test_policy.py`, `tests/test_runner.py`
- [x] TASK-011 — REQ-004, REQ-005 — postflight + independent file-backed verifier
  - scope: `src/oa_harness/verifier.py`, `src/oa_harness/runner.py`
  - verification: `tests/test_runner.py`
- [x] TASK-012 — REQ-007 — vendor-neutral null adapter interface; not invoked on `run`
  - scope: `src/oa_harness/adapters.py`
  - verification: `tests/test_runner.py`

