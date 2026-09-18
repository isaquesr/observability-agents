import sys
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from oa_harness.grounding import GroundedClaim, validate_claim


class GroundingTests(unittest.TestCase):
    def test_source_required(self):
        errors = validate_claim(GroundedClaim("x", (), "confirmed_fact"))
        self.assertIn("claim has no source IDs", errors)

    def test_valid_claim(self):
        errors = validate_claim(GroundedClaim("OCI is used", ("FACT-003",), "confirmed_fact"))
        self.assertEqual(errors, [])


if __name__ == "__main__":
    unittest.main()
