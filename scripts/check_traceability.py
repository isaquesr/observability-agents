from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
errors = []
for d in ROOT.glob("specs/[0-9][0-9][0-9]-*"):
    if d.name.startswith("000-"):
        continue
    spec = d / "spec.md"
    tasks = d / "tasks.md"
    if not spec.exists() or not tasks.exists():
        continue
    reqs = set(re.findall(r"\bREQ-\d{3}\b", spec.read_text(encoding="utf-8")))
    task_text = tasks.read_text(encoding="utf-8")
    for req in reqs:
        if req not in task_text:
            errors.append(f"{d.name}: {req} has no task mapping")
if errors:
    print("\n".join(errors)); sys.exit(1)
print("traceability-check: PASS")
