from pathlib import Path
import re
import shutil
import sys

ROOT = Path(__file__).resolve().parents[1]

def slugify(value: str) -> str:
    value = value.lower().strip()
    value = re.sub(r"[^a-z0-9]+", "-", value).strip("-")
    return value

if len(sys.argv) < 3:
    raise SystemExit("usage: python3 scripts/new_spec.py NNN 'feature name'")

num = sys.argv[1]
name = " ".join(sys.argv[2:])
if not re.fullmatch(r"\d{3}", num):
    raise SystemExit("NNN must be three digits")

target = ROOT / "specs" / f"{num}-{slugify(name)}"
if target.exists():
    raise SystemExit(f"already exists: {target}")

template = ROOT / "specs" / "_template"
shutil.copytree(template, target)

for p in target.glob("*.md"):
    text = p.read_text(encoding="utf-8")
    text = text.replace("SPEC-NNN", f"SPEC-{num}").replace("Feature name", name)
    p.write_text(text, encoding="utf-8")

print(target.relative_to(ROOT))
