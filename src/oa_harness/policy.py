from __future__ import annotations
from .models import PolicyDecision, Risk, TaskEnvelope

TOOL_RISK = {
    "filesystem.read": Risk.READ,
    "filesystem.write.task_scope": Risk.BOUNDED_WRITE,
    "github.pr.create": Risk.BOUNDED_WRITE,
    "terraform.fmt": Risk.READ,
    "terraform.validate": Risk.READ,
    "terraform.plan": Risk.BOUNDED_WRITE,
    "terraform.apply": Risk.HIGH_IMPACT,
    "terraform.destroy": Risk.PROHIBITED,
    "iam.write": Risk.HIGH_IMPACT,
    "production.deploy": Risk.HIGH_IMPACT,
    "secret.export": Risk.PROHIBITED,
    "state.force_mutation": Risk.PROHIBITED,
}

def preflight(envelope: TaskEnvelope) -> PolicyDecision:
    if not envelope.spec_id:
        return PolicyDecision(False, "BLOCKED_BY_EVIDENCE", "missing active spec")
    if not envelope.requirement_ids:
        return PolicyDecision(False, "BLOCKED_BY_EVIDENCE", "missing requirement IDs")
    if envelope.material_unknowns:
        return PolicyDecision(
            False,
            "BLOCKED_BY_EVIDENCE",
            "material unknowns: " + ", ".join(envelope.material_unknowns),
        )
    return PolicyDecision(True, "ALLOW", "preflight satisfied")


def authorize_tool(
    tool_id: str,
    *,
    human_approved: bool = False,
    envelope: TaskEnvelope | None = None,
) -> PolicyDecision:
    if envelope is not None and tool_id not in envelope.tool_permissions:
        return PolicyDecision(
            False,
            "POLICY_DENIED",
            f"{tool_id} is not permitted by the task envelope",
        )
    risk = TOOL_RISK.get(tool_id, Risk.HIGH_IMPACT)
    if risk is Risk.PROHIBITED:
        return PolicyDecision(False, "POLICY_DENIED", f"{tool_id} is prohibited")
    if risk is Risk.HIGH_IMPACT and not human_approved:
        return PolicyDecision(False, "HUMAN_APPROVAL_REQUIRED", f"{tool_id} requires approval")
    return PolicyDecision(True, "ALLOW", f"{tool_id} allowed under {risk.value}")
