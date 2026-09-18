# System Context

```mermaid
flowchart LR
  Human[Human]
  Repo[Specs / Code / ADRs]
  Harness[Agent Harness]
  RAG[RAG]
  MCP[MCP Tools]
  OTel[Telemetry / Evidence]
  OCI[OCI]
  GitHub[GitHub]
  LLM[LLM Provider TBD]

  Human --> Repo
  Repo --> Harness
  Harness --> RAG
  Harness --> LLM
  Harness --> MCP
  MCP --> GitHub
  MCP --> OCI
  Harness --> OTel
  MCP --> OTel
  OTel --> Human
```
