# Observability

The architecture uses OpenTelemetry as the interoperability model.

GenAI semantic conventions evolve; pin/record the convention version used by an implementation. Raw prompts, outputs and retrieval documents may contain sensitive data, so content recording is disabled by default.

Core correlation identifiers:
- `workflow_id`
- `run_id`
- `agent_id`
- `task_id`
- `spec_id`
- `requirement_ids`
- trace/span IDs
