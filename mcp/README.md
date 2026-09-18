# MCP Boundary

Target specification for new integrations: **2026-07-28**.

MCP exposes tools/resources/prompts across interoperable clients/servers, but the repository does not treat protocol availability as authorization.

Every mutating tool must:
- exist in `tool-registry.yaml`;
- have a risk class;
- define owner and side effects;
- define timeout/retry behavior;
- pass harness policy;
- emit sanitized evidence.
