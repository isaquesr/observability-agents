from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path

REQUIRED_RECORD_FIELDS = (
    "run_id",
    "task_id",
    "spec_id",
    "status",
    "requirement_ids",
    "evidence_ids",
    "inputs",
    "decisions",
    "actions",
    "results",
    "timestamp",
)


@dataclass(frozen=True)
class VerifierVerdict:
    status: str
    reason: str


def verify_run_record_file(path: Path) -> VerifierVerdict:
    """Independently parse a RunRecord from disk. Do not accept in-memory objects."""
    try:
        payload = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return VerifierVerdict("fail", f"cannot parse run record: {exc}")
    if not isinstance(payload, dict):
        return VerifierVerdict("fail", "run record must be a JSON object")

    missing = [name for name in REQUIRED_RECORD_FIELDS if name not in payload]
    if missing:
        return VerifierVerdict("fail", "missing fields: " + ", ".join(missing))

    error_code = payload.get("error_code")
    status = payload.get("status")
    if error_code and status == "pass":
        return VerifierVerdict("fail", "status/error_code disagree")
    if not error_code and status != "pass":
        return VerifierVerdict("fail", "status/error_code disagree")

    actions = payload.get("actions") or []
    if isinstance(actions, list):
        for action in actions:
            if isinstance(action, dict) and action.get("executed"):
                return VerifierVerdict("fail", "run record reports an executed tool")

    return VerifierVerdict("pass", "record consistent")
