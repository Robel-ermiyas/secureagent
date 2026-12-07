"""Unit tests for authentication and role guard (SA-TST-002)."""

import sys
import unittest
from pathlib import Path

BACKEND_DIR = Path(__file__).resolve().parent.parent / "src" / "backend"
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from auth import authenticate_user, is_role_allowed


class TestAuth(unittest.TestCase):
    def test_valid_student_login(self) -> None:
        user = authenticate_user("ETS1152/15", "password123")
        self.assertIsNotNone(user)
        self.assertEqual(user["role"], "student")

    def test_invalid_password_rejected(self) -> None:
        self.assertIsNone(authenticate_user("ETS1152/15", "wrong"))

    def test_role_guard(self) -> None:
        self.assertTrue(is_role_allowed("student", ["student", "admin"]))
        self.assertFalse(is_role_allowed("student", ["faculty", "admin"]))


if __name__ == "__main__":
    unittest.main()
