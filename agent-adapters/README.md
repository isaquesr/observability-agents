# Coding Agent Adapters

The repository authority is `AGENTS.md`, specs, ADRs and facts.

Supported interaction patterns:
- GitHub Copilot: `.github/copilot-instructions.md` + path instructions + `AGENTS.md`.
- ChatGPT/Codex/other agents: start by supplying/reading root `AGENTS.md` and the active spec.
- Claude/Gemini: root adapter files point back to `AGENTS.md`.
- IDE-specific rule files may be added later, but must not duplicate project truth.

Do not maintain divergent constitutions per vendor.
