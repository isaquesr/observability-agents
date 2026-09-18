from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
workflow = (ROOT / "harness/workflows/feature.yaml").read_text(encoding="utf-8")
tools = (ROOT / "harness/policies/tools.yaml").read_text(encoding="utf-8")
roles = (ROOT / "agents/role-matrix.yaml").read_text(encoding="utf-8")
errors = []

for token in ("role: planner","role: implementer","role: verifier","high_impact_action"):
    if token not in workflow:
        errors.append(f"feature workflow missing {token}")
for token in ("terraform_apply", "terraform_destroy", "human_required", "unclassified_mutation"):
    if token not in tools:
        errors.append(f"tool policy missing {token}")
for token in ("planner:", "implementer:", "verifier:"):
    if token not in roles:
        errors.append(f"role matrix missing {token}")

if errors:
    print("\n".join(errors)); sys.exit(1)
print("harness-check: PASS")
