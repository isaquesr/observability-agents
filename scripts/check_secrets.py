from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
ignored = {".git",".venv","__pycache__",".terraform"}
patterns = [
    (re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"), "private key"),
    (re.compile(r"(?i)(api[_-]?key|access[_-]?token|secret[_-]?key|password|passphrase)\s*=\s*['\"][^'\"]{8,}"), "credential assignment"),
]
errors = []
for p in ROOT.rglob("*"):
    if not p.is_file() or any(part in ignored for part in p.parts):
        continue
    if p.suffix.lower() in {".zip",".png",".jpg",".jpeg",".gif",".pyc"}:
        continue
    try:
        text = p.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        continue
    for pattern,label in patterns:
        if pattern.search(text):
            errors.append(f"{p.relative_to(ROOT)}: possible {label}")
if errors:
    print("\n".join(errors)); sys.exit(1)
print("secret-check: PASS")
