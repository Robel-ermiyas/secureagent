"""Core academic service request handler for SecureAgent (SA-SRC-AI-001)."""

from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from auth import is_role_allowed
from storage import load_db, save_db


def list_services(db_path: Optional[Path] = None) -> List[Dict[str, Any]]:
    """Return all available university academic services."""
    db = load_db(db_path)
    return db.get("services", [])


def list_requests(db_path: Optional[Path] = None) -> List[Dict[str, Any]]:
    """Return submitted academic service requests."""
    db = load_db(db_path)
    return db.get("requests", [])


def submit_service_request(
    user_id: str,
    role: str,
    service_id: str,
    notes: str,
    db_path: Optional[Path] = None,
) -> Tuple[bool, Dict[str, Any]]:
    """Validate role permissions and record a new academic service request."""
    db = load_db(db_path)
    services = {s["id"]: s for s in db.get("services", [])}
    service = services.get(service_id)
    if not service:
        return False, {"error": f"Unknown service ID: {service_id}"}

    if not is_role_allowed(role, service.get("allowed_roles", [])):
        return False, {
            "error": f"Role '{role}' is not authorized for '{service['name']}'."
        }

    requests = db.setdefault("requests", [])
    req_record = {
        "request_id": f"REQ-{len(requests) + 1:04d}",
        "user_id": user_id,
        "role": role,
        "service_id": service["id"],
        "service_name": service["name"],
        "notes": notes.strip() or "Standard request",
        "status": "Submitted",
        "created_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    }
    requests.append(req_record)
    save_db(db, db_path)
    return True, req_record
