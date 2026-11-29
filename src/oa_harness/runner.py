from __future__ import annotations

import uuid
from pathlib import Path
from typing import Sequence

from .models import EnvelopeValidationError, PolicyDecision, TaskEnvelope, load_task_envelope
from .policy import authorize_tool, preflight
from .trace import RunRecord, write_run_record
from .verifier import verify_run_record_file

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_OUTPUT_DIR = ROOT / "evidence" / "runs"


def run_task(
    envelope_path: Path,
    *,
    proposed_tools: Sequence[str] | None = None,
    human_approved: bool = False,
    output_dir: Path | None = None,
) -> RunRecord:
    """Load an envelope, fail closed on policy/grounding, and write a RunRecord.

    Classifies tools without executing them and without calling a model.
    When proposed_tools is omitted, the envelope tool_permissions are classified.
    """
    output_dir = output_dir or DEFAULT_OUTPUT_DIR
    run_id = uuid.uuid4().hex

    try:
        envelope = load_task_envelope(Path(envelope_path))
    except EnvelopeValidationError as exc:
        partial = envelope_from_payload(exc.payload)
        actions = [{"tool_id": tool_id, "executed": False} for tool_id in (proposed_tools or ())]
        record = _make_record(
            run_id=run_id,
            envelope=partial,
            status="blocked",
            error_code="VALIDATION_FAILED",
            decisions=[{"code": "VALIDATION_FAILED", "reason": str(exc), "allowed": False}],
            actions=actions,
        )
        return persist_and_verify(record, output_dir)

    tools = tuple(proposed_tools) if proposed_tools is not None else envelope.tool_permissions
    actions = [{"tool_id": tool_id, "executed": False} for tool_id in tools]
    decisions: list[dict] = []
    pre = preflight(envelope)
    decisions.append(_decision_payload(pre))
    error_code = None if pre.allowed else pre.code

    if pre.allowed:
        for tool_id in tools:
            decision = authorize_tool(
                tool_id,
                human_approved=human_approved,
                envelope=envelope,
            )
            decisions.append(_decision_payload(decision))
            if not decision.allowed and error_code is None:
                error_code = decision.code

    record = _make_record(
        run_id=run_id,
        envelope=envelope,
        status="pass" if error_code is None else "blocked",
        error_code=error_code,
        decisions=decisions,
        actions=actions,
    )

    post = postflight(envelope, record)
    record.decisions = [*record.decisions, _decision_payload(post)]
    if not post.allowed:
        record.error_code = post.code
        record.status = "fail" if post.code == "ACCEPTANCE_FAILED" else "blocked"

    return persist_and_verify(record, output_dir)


def postflight(envelope: TaskEnvelope, record: RunRecord) -> PolicyDecision:
    if record.spec_id != envelope.spec_id or record.task_id != envelope.task_id:
        return PolicyDecision(False, "ACCEPTANCE_FAILED", "record identifiers do not match envelope")
    if list(record.requirement_ids) != list(envelope.requirement_ids):
        return PolicyDecision(False, "ACCEPTANCE_FAILED", "requirement_ids do not match envelope")
    return PolicyDecision(True, "ALLOW", "postflight satisfied")


def persist_and_verify(record: RunRecord, output_dir: Path) -> RunRecord:
    output_dir.mkdir(parents=True, exist_ok=True)
    path = output_dir / f"{record.run_id}.json"
    record.results = {"output_path": str(path), "verifier_status": "pending"}
    write_run_record(record, output_dir)
    verdict = verify_run_record_file(path)
    record.results = {"output_path": str(path), "verifier_status": verdict.status}
    write_run_record(record, output_dir)
    attested = verify_run_record_file(path)
    if attested.status != "pass":
        record.results = {"output_path": str(path), "verifier_status": attested.status}
        write_run_record(record, output_dir)
    return record


def envelope_from_payload(payload: dict) -> TaskEnvelope:
    def as_str_tuple(key: str) -> tuple[str, ...]:
        value = payload.get(key) or ()
        if isinstance(value, list):
            return tuple(str(item) for item in value)
        return ()

    return TaskEnvelope(
        task_id=str(payload.get("task_id") or ""),
        spec_id=str(payload.get("spec_id") or ""),
        requirement_ids=as_str_tuple("requirement_ids"),
        allowed_paths=as_str_tuple("allowed_paths"),
        tool_permissions=as_str_tuple("tool_permissions"),
        material_unknowns=as_str_tuple("material_unknowns"),
    )


def _make_record(
    *,
    run_id: str,
    envelope: TaskEnvelope,
    status: str,
    error_code: str | None,
    decisions: list[dict],
    actions: list[dict],
) -> RunRecord:
    return RunRecord(
        run_id=run_id,
        task_id=envelope.task_id,
        spec_id=envelope.spec_id,
        status=status,
        requirement_ids=list(envelope.requirement_ids),
        evidence_ids=[f"ev-{run_id}"],
        error_code=error_code,
        inputs={
            "task_id": envelope.task_id,
            "spec_id": envelope.spec_id,
            "requirement_ids": list(envelope.requirement_ids),
            "allowed_paths": list(envelope.allowed_paths),
            "tool_permissions": list(envelope.tool_permissions),
            "material_unknowns": list(envelope.material_unknowns),
        },
        decisions=list(decisions),
        actions=list(actions),
    )


def _decision_payload(decision: PolicyDecision) -> dict:
    return {"code": decision.code, "reason": decision.reason, "allowed": decision.allowed}
