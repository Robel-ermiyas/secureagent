"""Authentication and role verification for SecureAgent (SA-SRC-BE-002)."""

from pathlib import Path
from typing import Any, Dict, Optional

from storage import load_db


def authenticate_user(
    user_id: str, password: str, db_path: Optional[Path] = None
) -> Optional[Dict[str, Any]]:
    """Verify user credentials and return public user profile if valid."""
    if not user_id or not password:
        return None
    db = load_db(db_path)
    for user in db.get("users", []):
        if user.get("id") == user_id.strip() and user.get("password") == password:
            return {
                "id": user["id"],
                "name": user["name"],
                "role": user["role"],
            }
    return None


def is_role_allowed(role: str, allowed_roles: list[str]) -> bool:
    """Return True when the given role is authorized for the service."""
    return bool(role) and role in allowed_roles
