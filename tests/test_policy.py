import sys
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from oa_harness.models import TaskEnvelope
from oa_harness.policy import authorize_tool, preflight


class PolicyTests(unittest.TestCase):
    def test_material_unknown_blocks(self):
        env = TaskEnvelope(
            task_id="TASK-1",
            spec_id="SPEC-001",
            requirement_ids=("REQ-001",),
            allowed_paths=("src/**",),
            material_unknowns=("production vector DB",),
        )
        decision = preflight(env)
        self.assertFalse(decision.allowed)
        self.assertEqual(decision.code, "BLOCKED_BY_EVIDENCE")

    def test_apply_requires_human(self):
        decision = authorize_tool("terraform.apply")
        self.assertFalse(decision.allowed)
        self.assertEqual(decision.code, "HUMAN_APPROVAL_REQUIRED")

    def test_apply_can_be_authorized(self):
        decision = authorize_tool("terraform.apply", human_approved=True)
        self.assertTrue(decision.allowed)

    def test_destroy_is_prohibited(self):
        decision = authorize_tool("terraform.destroy", human_approved=True)
        self.assertFalse(decision.allowed)
        self.assertEqual(decision.code, "POLICY_DENIED")

    def test_unclassified_mutation_defaults_high_impact(self):
        decision = authorize_tool("unknown.write")
        self.assertFalse(decision.allowed)
        self.assertEqual(decision.code, "HUMAN_APPROVAL_REQUIRED")

    def test_secret_export_is_prohibited(self):
        decision = authorize_tool("secret.export")
        self.assertFalse(decision.allowed)
        self.assertEqual(decision.code, "POLICY_DENIED")

    def test_filesystem_read_is_allowed(self):
        decision = authorize_tool("filesystem.read")
        self.assertTrue(decision.allowed)
        self.assertEqual(decision.code, "ALLOW")

    def test_tool_not_in_envelope_permissions_denied(self):
        env = TaskEnvelope(
            task_id="TASK-1",
            spec_id="SPEC-004",
            requirement_ids=("REQ-003",),
            allowed_paths=("src/**",),
            tool_permissions=("filesystem.read",),
        )
        decision = authorize_tool("filesystem.write.task_scope", envelope=env)
        self.assertFalse(decision.allowed)
        self.assertEqual(decision.code, "POLICY_DENIED")

    def test_envelope_permission_still_applies_risk_map(self):
        env = TaskEnvelope(
            task_id="TASK-1",
            spec_id="SPEC-004",
            requirement_ids=("REQ-003",),
            allowed_paths=("src/**",),
            tool_permissions=("terraform.apply", "filesystem.read"),
        )
        denied = authorize_tool("terraform.apply", envelope=env)
        self.assertEqual(denied.code, "HUMAN_APPROVAL_REQUIRED")
        allowed = authorize_tool("filesystem.read", envelope=env)
        self.assertTrue(allowed.allowed)
        self.assertEqual(allowed.code, "ALLOW")


if __name__ == "__main__":
    unittest.main()
