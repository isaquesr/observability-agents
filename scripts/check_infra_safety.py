from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
errors = []

# GitHub Actions must not execute apply/destroy.
for p in (ROOT / ".github/workflows").glob("*.y*ml"):
    text = p.read_text(encoding="utf-8")
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("run:") and re.search(r"\bterraform\s+(apply|destroy)\b", stripped):
            errors.append(f"{p.relative_to(ROOT)}: forbidden automated Terraform mutation")

# Terraform files must not contain obvious private-key blocks.
for p in (ROOT / "infra/terraform").rglob("*"):
    if p.is_file():
        text = p.read_text(encoding="utf-8", errors="ignore")
        if "BEGIN PRIVATE KEY" in text:
            errors.append(f"{p.relative_to(ROOT)}: private key material")

# New architecture expects native OCI backend declaration in dev.
dev_versions = ROOT / "infra/terraform/environments/dev/versions.tf"
if dev_versions.exists() and 'backend "oci"' not in dev_versions.read_text(encoding="utf-8"):
    errors.append("dev Terraform does not declare native OCI backend")

if errors:
    print("\n".join(errors)); sys.exit(1)
print("infra-check: PASS")
