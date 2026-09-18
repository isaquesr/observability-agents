from pathlib import Path
import sys, json

ROOT = Path(__file__).resolve().parents[1]
errors = []
facts = (ROOT / "knowledge/project-facts.yaml").read_text(encoding="utf-8")
sources = (ROOT / "rag/sources.yaml").read_text(encoding="utf-8")
schema = json.loads((ROOT / "rag/chunk.schema.json").read_text(encoding="utf-8"))

for token in ("status:", "provenance:"):
    if token not in facts:
        errors.append(f"project-facts.yaml missing {token}")
for token in ("id:", "path:", "authority:", "revision:", "status:"):
    if token not in sources:
        errors.append(f"sources.yaml missing {token}")
for key in ("chunk_id","source_id","locator","content_sha256","authority","revision","status"):
    if key not in schema.get("required", []):
        errors.append(f"chunk schema does not require {key}")

if errors:
    print("\n".join(errors)); sys.exit(1)
print("rag-check: PASS")
