from __future__ import annotations

import json
from dataclasses import dataclass
from enum import Enum
from pathlib import Path

REQUIRED_ENVELOPE_FIELDS = (
    "task_id",
    "spec_id",
    "requirement_ids",
    "allowed_paths",
    "tool_permissions",
)


class Risk(str, Enum):
    READ = "read"
    BOUNDED_WRITE = "bounded_write"
    HIGH_IMPACT = "high_impact"
    PROHIBITED = "prohibited"


@dataclass(frozen=True)
class TaskEnvelope:
    task_id: str
    spec_id: str
    requirement_ids: tuple[str, ...]
    allowed_paths: tuple[str, ...]
    tool_permissions: tuple[str, ...] = ()
    material_unknowns: tuple[str, ...] = ()


class EnvelopeValidationError(ValueError):
    def __init__(self, message: str, payload: dict | None = None):
        super().__init__(message)
        self.payload = payload or {}


def load_task_envelope(path: Path) -> TaskEnvelope:
    try:
        raw = Path(path).read_text(encoding="utf-8")
    except OSError as exc:
        raise EnvelopeValidationError(f"cannot read envelope: {exc}") from exc
    try:
        data = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise EnvelopeValidationError(f"invalid JSON: {exc}") from exc
    if not isinstance(data, dict):
        raise EnvelopeValidationError("envelope must be a JSON object")

    missing = [name for name in REQUIRED_ENVELOPE_FIELDS if name not in data]
    if missing:
        raise EnvelopeValidationError("missing required fields: " + ", ".join(missing), data)
    for name in ("task_id", "spec_id"):
        if not isinstance(data[name], str):
            raise EnvelopeValidationError(f"{name} must be a string", data)
    for name in ("requirement_ids", "allowed_paths", "tool_permissions"):
        value = data[name]
        if not isinstance(value, list) or not all(isinstance(item, str) for item in value):
            raise EnvelopeValidationError(f"{name} must be an array of strings", data)
    unknowns = data.get("material_unknowns", [])
    if unknowns is None:
        unknowns = []
    if not isinstance(unknowns, list) or not all(isinstance(item, str) for item in unknowns):
        raise EnvelopeValidationError("material_unknowns must be an array of strings", data)

    return TaskEnvelope(
        task_id=data["task_id"],
        spec_id=data["spec_id"],
        requirement_ids=tuple(data["requirement_ids"]),
        allowed_paths=tuple(data["allowed_paths"]),
        tool_permissions=tuple(data["tool_permissions"]),
        material_unknowns=tuple(unknowns),
    )


@dataclass(frozen=True)
class PolicyDecision:
    allowed: bool
    code: str
    reason: str


@dataclass
class Evidence:
    evidence_id: str
    kind: str
    requirement_ids: list[str]
    status: str
    artifact: str
    run_id: str | None = None
