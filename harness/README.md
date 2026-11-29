# Harness

The harness is the enforcement layer around model-driven work.

It receives a bounded task envelope, validates evidence/policy, records proposed actions and produces a run record. Model/provider calls are adapters; deterministic policy remains local.

`src/oa_harness/` contains the executable baseline.

```bash
oa-harness run examples/task-envelope.json
```

The MVP runner loads a TaskEnvelope, runs preflight and tool policy locally, writes a RunRecord, and does not call an LLM, OCI, GitHub, or Terraform.
