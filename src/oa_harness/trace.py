from __future__ import annotations
import json
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path

@dataclass
class RunRecord:
    run_id: str
    task_id: str
    spec_id: str
    status: str
    requirement_ids: list[str]
    evidence_ids: list[str]
    error_code: str | None = None
    inputs: dict = field(default_factory=dict)
    decisions: list = field(default_factory=list)
    actions: list = field(default_factory=list)
    results: dict = field(default_factory=dict)

    def to_json(self) -> str:
        payload = asdict(self)
        payload["timestamp"] = datetime.now(timezone.utc).isoformat()
        return json.dumps(payload, indent=2, sort_keys=True)

def write_run_record(record: RunRecord, directory: Path) -> Path:
    directory.mkdir(parents=True, exist_ok=True)
    path = directory / f"{record.run_id}.json"
    path.write_text(record.to_json() + "\n", encoding="utf-8")
    return path
