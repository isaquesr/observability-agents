import io
import json
import socket
import subprocess
import sys
import tempfile
import unittest
import urllib.request
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from oa_harness.adapters import NullModelAdapter
from oa_harness.cli import main
from oa_harness.runner import run_task
from oa_harness.verifier import verify_run_record_file

EXAMPLE_ENVELOPE = ROOT / "examples" / "task-envelope.json"


class RunnerTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.output_dir = Path(self._tmp.name)

    def tearDown(self):
        self._tmp.cleanup()

    def _write_envelope(self, **overrides) -> Path:
        payload = {
            "task_id": "TASK-TEST-001",
            "spec_id": "SPEC-004",
            "requirement_ids": ["REQ-001"],
            "allowed_paths": ["src/oa_harness/**"],
            "tool_permissions": ["filesystem.read"],
            "material_unknowns": [],
        }
        payload.update(overrides)
        path = self.output_dir / "envelope.json"
        path.write_text(json.dumps(payload), encoding="utf-8")
        return path

    def test_example_envelope_succeeds_without_executing(self):
        record = run_task(EXAMPLE_ENVELOPE, output_dir=self.output_dir)
        self.assertIsNone(record.error_code)
        self.assertEqual(record.status, "pass")
        self.assertEqual(record.spec_id, "SPEC-004")
        self.assertEqual(record.task_id, "TASK-EXAMPLE-001")
        self.assertTrue(Path(record.results["output_path"]).is_file())
        self.assertEqual(record.results["verifier_status"], "pass")
        self.assertTrue(all(action["executed"] is False for action in record.actions))
        on_disk = json.loads(Path(record.results["output_path"]).read_text(encoding="utf-8"))
        self.assertEqual(on_disk["inputs"]["tool_permissions"], ["filesystem.read", "filesystem.write.task_scope"])
        self.assertIn("decisions", on_disk)
        self.assertIn("actions", on_disk)
        self.assertIn("results", on_disk)

    def test_material_unknowns_block(self):
        path = self._write_envelope(material_unknowns=["production LLM provider"])
        record = run_task(path, output_dir=self.output_dir)
        self.assertEqual(record.error_code, "BLOCKED_BY_EVIDENCE")
        self.assertEqual(record.status, "blocked")
        self.assertEqual(record.results["verifier_status"], "pass")

    def test_apply_requires_human_and_is_not_executed(self):
        path = self._write_envelope(tool_permissions=["terraform.apply"])
        record = run_task(
            path,
            proposed_tools=["terraform.apply"],
            output_dir=self.output_dir,
        )
        self.assertEqual(record.error_code, "HUMAN_APPROVAL_REQUIRED")
        self.assertEqual(record.actions, [{"tool_id": "terraform.apply", "executed": False}])

    def test_cli_classifies_envelope_tool_permissions(self):
        apply_path = self._write_envelope(tool_permissions=["terraform.apply"])
        apply_record = run_task(apply_path, output_dir=self.output_dir)
        self.assertEqual(apply_record.error_code, "HUMAN_APPROVAL_REQUIRED")
        self.assertEqual(apply_record.actions, [{"tool_id": "terraform.apply", "executed": False}])

        destroy_path = self._write_envelope(
            task_id="TASK-TEST-DESTROY",
            tool_permissions=["terraform.destroy"],
        )
        destroy_record = run_task(destroy_path, output_dir=self.output_dir)
        self.assertEqual(destroy_record.error_code, "POLICY_DENIED")
        self.assertEqual(destroy_record.actions, [{"tool_id": "terraform.destroy", "executed": False}])

    def test_apply_with_approval_still_not_executed(self):
        path = self._write_envelope(tool_permissions=["terraform.apply"])
        record = run_task(
            path,
            proposed_tools=["terraform.apply"],
            human_approved=True,
            output_dir=self.output_dir,
        )
        self.assertIsNone(record.error_code)
        self.assertEqual(record.status, "pass")
        self.assertEqual(record.actions, [{"tool_id": "terraform.apply", "executed": False}])

    def test_destroy_denied(self):
        path = self._write_envelope(tool_permissions=["terraform.destroy"])
        record = run_task(
            path,
            proposed_tools=["terraform.destroy"],
            human_approved=True,
            output_dir=self.output_dir,
        )
        self.assertEqual(record.error_code, "POLICY_DENIED")
        self.assertEqual(record.actions, [{"tool_id": "terraform.destroy", "executed": False}])

    def test_tool_not_in_permissions_denied(self):
        path = self._write_envelope(tool_permissions=["filesystem.read"])
        record = run_task(
            path,
            proposed_tools=["filesystem.write.task_scope"],
            output_dir=self.output_dir,
        )
        self.assertEqual(record.error_code, "POLICY_DENIED")
        self.assertTrue(all(action["executed"] is False for action in record.actions))

    def test_missing_required_field_validation_failed(self):
        path = self._write_envelope()
        payload = json.loads(path.read_text(encoding="utf-8"))
        del payload["spec_id"]
        path.write_text(json.dumps(payload), encoding="utf-8")
        record = run_task(path, output_dir=self.output_dir)
        self.assertEqual(record.error_code, "VALIDATION_FAILED")
        self.assertEqual(record.status, "blocked")

    def test_null_adapter_is_not_invoked(self):
        with patch.object(NullModelAdapter, "complete", side_effect=AssertionError("LLM called")):
            record = run_task(EXAMPLE_ENVELOPE, output_dir=self.output_dir)
        self.assertIsNone(record.error_code)

    def test_null_adapter_exists_and_refuses_to_run(self):
        adapter = NullModelAdapter()
        with self.assertRaises(RuntimeError):
            adapter.complete("choose a provider")

    def test_no_subprocess_terraform_or_network(self):
        def forbid(*args, **kwargs):
            raise AssertionError(f"external call forbidden: {args!r} {kwargs!r}")

        with (
            patch.object(subprocess, "run", side_effect=forbid),
            patch.object(subprocess, "call", side_effect=forbid),
            patch.object(subprocess, "Popen", side_effect=forbid),
            patch.object(subprocess, "check_call", side_effect=forbid),
            patch.object(subprocess, "check_output", side_effect=forbid),
            patch.object(urllib.request, "urlopen", side_effect=forbid),
            patch.object(socket, "create_connection", side_effect=forbid),
        ):
            record = run_task(
                EXAMPLE_ENVELOPE,
                proposed_tools=["filesystem.read"],
                output_dir=self.output_dir,
            )
        self.assertIsNone(record.error_code)
        self.assertEqual(record.actions, [{"tool_id": "filesystem.read", "executed": False}])

    def test_consumed_record_is_the_verified_snapshot(self):
        record = run_task(EXAMPLE_ENVELOPE, output_dir=self.output_dir)
        path = Path(record.results["output_path"])
        on_disk = path.read_text(encoding="utf-8")
        payload = json.loads(on_disk)
        attested = verify_run_record_file(path)
        self.assertEqual(attested.status, "pass")
        self.assertEqual(payload["results"]["verifier_status"], attested.status)
        self.assertEqual(payload["timestamp"], record.timestamp)
        self.assertEqual(json.loads(record.to_json())["timestamp"], payload["timestamp"])

    def test_verifier_reads_disk_not_memory(self):
        record = run_task(EXAMPLE_ENVELOPE, output_dir=self.output_dir)
        path = Path(record.results["output_path"])
        record.status = "pass"
        record.error_code = None
        disk = json.loads(path.read_text(encoding="utf-8"))
        disk["status"] = "pass"
        disk["error_code"] = "BLOCKED_BY_EVIDENCE"
        path.write_text(json.dumps(disk, indent=2), encoding="utf-8")
        verdict = verify_run_record_file(path)
        self.assertEqual(verdict.status, "fail")

    def test_cli_run_prints_record_and_exits_zero(self):
        stdout = io.StringIO()
        with (
            patch("oa_harness.runner.DEFAULT_OUTPUT_DIR", self.output_dir),
            patch.object(sys, "argv", ["oa-harness", "run", str(EXAMPLE_ENVELOPE)]),
            patch.object(sys, "stdout", stdout),
        ):
            with self.assertRaises(SystemExit) as ctx:
                main()
        self.assertEqual(ctx.exception.code, 0)
        payload = json.loads(stdout.getvalue())
        self.assertEqual(payload["status"], "pass")
        self.assertIsNone(payload["error_code"])
        self.assertTrue(all(action["executed"] is False for action in payload["actions"]))
        self.assertEqual(
            [action["tool_id"] for action in payload["actions"]],
            ["filesystem.read", "filesystem.write.task_scope"],
        )

    def test_cli_run_apply_envelope_requires_approval(self):
        path = self._write_envelope(tool_permissions=["terraform.apply"])
        stdout = io.StringIO()
        with (
            patch("oa_harness.runner.DEFAULT_OUTPUT_DIR", self.output_dir),
            patch.object(sys, "argv", ["oa-harness", "run", str(path)]),
            patch.object(sys, "stdout", stdout),
        ):
            with self.assertRaises(SystemExit) as ctx:
                main()
        self.assertNotEqual(ctx.exception.code, 0)
        payload = json.loads(stdout.getvalue())
        self.assertEqual(payload["error_code"], "HUMAN_APPROVAL_REQUIRED")


if __name__ == "__main__":
    unittest.main()
