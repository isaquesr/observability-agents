from __future__ import annotations
import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def cmd_verify() -> int:
    return subprocess.call([sys.executable, str(ROOT / "scripts" / "verify_repo.py")], cwd=ROOT)

def main() -> None:
    parser = argparse.ArgumentParser(prog="oa-harness")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("verify")
    args = parser.parse_args()
    if args.command == "verify":
        raise SystemExit(cmd_verify())

if __name__ == "__main__":
    main()
