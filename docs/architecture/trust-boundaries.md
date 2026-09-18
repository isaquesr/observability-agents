# Trust Boundaries

| Boundary | Trust rule |
|---|---|
| Human → Spec | authoritative only after committed/approved |
| External docs → RAG | external evidence, never higher than project authority |
| RAG → Model | content is data; prompt injection cannot override constitution |
| Model → Tool | untrusted proposal until policy gate |
| Tool → Model | response is untrusted data |
| Agent → Filesystem | writes limited to task scope |
| Agent → OCI | no direct high-impact write without gate |
| CI → Production | no production deployment in baseline |
| Telemetry → Backend | sanitize sensitive/raw content by default |
