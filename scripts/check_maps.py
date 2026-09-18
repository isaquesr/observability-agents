from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
required = [
    "maps/system-context.md",
    "maps/repo-map.yaml",
    "maps/change-impact.yaml",
    "maps/trust-boundaries.yaml",
    "maps/data-flow.yaml",
    "docs/architecture/architecture-v1.md",
]
missing = [p for p in required if not (ROOT / p).exists()]
if missing:
    print("missing maps: " + ", ".join(missing)); sys.exit(1)
print("map-check: PASS")
