"""Integration tests for academic service request action (SA-TST-003)."""

import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
BACKEND_DIR = REPO_ROOT / "src" / "backend"
SEED_DB = REPO_ROOT / "src" / "data" / "secureagent_db.json"
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from agent_service import list_requests, list_services, submit_service_request


class TestServiceAction(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp_dir = tempfile.TemporaryDirectory()
        self.db_path = Path(self.tmp_dir.name) / "test_db.json"
        shutil.copy(SEED_DB, self.db_path)

    def tearDown(self) -> None:
        self.tmp_dir.cleanup()

    def test_list_services(self) -> None:
        services = list_services(self.db_path)
        self.assertGreaterEqual(len(services), 4)

    def test_student_can_submit_transcript_request(self) -> None:
        ok, record = submit_service_request(
            user_id="ETS1152/15",
            role="student",
            service_id="SRV-001",
            notes="Scholarship application",
            db_path=self.db_path,
        )
        self.assertTrue(ok)
        self.assertEqual(record["request_id"], "REQ-0001")
        self.assertEqual(len(list_requests(self.db_path)), 1)

    def test_student_blocked_from_faculty_service(self) -> None:
        ok, err = submit_service_request(
            user_id="ETS1152/15",
            role="student",
            service_id="SRV-004",
            notes="Unauthorized attempt",
            db_path=self.db_path,
        )
        self.assertFalse(ok)
        self.assertIn("not authorized", err["error"])


if __name__ == "__main__":
    unittest.main()
