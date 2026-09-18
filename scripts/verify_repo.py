from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
checks = [
    "check_specs.py",
    "check_rag.py",
    "check_maps.py",
    "check_harness.py",
    "check_secrets.py",
    "check_traceability.py",
    "check_infra_safety.py",
]
for check in checks:
    result = subprocess.run([sys.executable, str(ROOT / "scripts" / check)], cwd=ROOT)
    if result.returncode:
        raise SystemExit(result.returncode)
print("verify: PASS")
