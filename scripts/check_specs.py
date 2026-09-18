from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
errors = []

spec_dirs = sorted(ROOT.glob("specs/[0-9][0-9][0-9]-*"))
for d in spec_dirs:
    if d.name.startswith("000-"):
        continue
    spec = d / "spec.md"
    acc = d / "acceptance.md"
    plan = d / "plan.md"
    tasks = d / "tasks.md"
    for p in (spec, acc, plan, tasks):
        if not p.exists():
            errors.append(f"{d.relative_to(ROOT)}: missing {p.name}")
    if not spec.exists():
        continue
    text = spec.read_text(encoding="utf-8")
    reqs = set(re.findall(r"\bREQ-\d{3}\b", text))
    if not reqs:
        errors.append(f"{spec.relative_to(ROOT)}: no requirements")
    if "## Open questions" not in text:
        errors.append(f"{spec.relative_to(ROOT)}: missing Open questions")
    if acc.exists():
        acc_text = acc.read_text(encoding="utf-8")
        for req in reqs:
            if req not in acc_text:
                errors.append(f"{acc.relative_to(ROOT)}: missing acceptance mapping for {req}")

if errors:
    print("\n".join(errors))
    sys.exit(1)
print(f"spec-check: PASS ({len(spec_dirs)-1} feature specs)")
