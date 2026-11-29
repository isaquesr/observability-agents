from __future__ import annotations
import argparse
import subprocess
import sys
from pathlib import Path

from .runner import run_task

ROOT = Path(__file__).resolve().parents[2]


def cmd_verify() -> int:
    return subprocess.call([sys.executable, str(ROOT / "scripts" / "verify_repo.py")], cwd=ROOT)


def cmd_run(envelope: Path) -> int:
    record = run_task(envelope)
    output_path = Path(record.results["output_path"])
    sys.stdout.write(output_path.read_text(encoding="utf-8"))
    if record.error_code or record.results.get("verifier_status") != "pass":
        return 1
    return 0


def main() -> None:
    parser = argparse.ArgumentParser(prog="oa-harness")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("verify")
    run_parser = sub.add_parser("run")
    run_parser.add_argument("envelope", type=Path)
    args = parser.parse_args()
    if args.command == "verify":
        raise SystemExit(cmd_verify())
    if args.command == "run":
        raise SystemExit(cmd_run(args.envelope))


if __name__ == "__main__":
    main()
