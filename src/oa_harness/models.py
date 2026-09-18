from __future__ import annotations
from dataclasses import dataclass, field
from enum import Enum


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
