"""JSON persistence helper for SecureAgent (SA-SRC-DB-001)."""

import json
import os
from pathlib import Path
from typing import Any, Dict

DEFAULT_DB_PATH = Path(__file__).resolve().parent.parent / "data" / "secureagent_db.json"


def get_db_path() -> Path:
    """Return the configured JSON database path."""
    env_path = os.environ.get("SECUREAGENT_DB_PATH")
    return Path(env_path) if env_path else DEFAULT_DB_PATH


def load_db(db_path: Path | None = None) -> Dict[str, Any]:
    """Load the JSON database from disk."""
    path = db_path or get_db_path()
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def save_db(data: Dict[str, Any], db_path: Path | None = None) -> None:
    """Persist the JSON database to disk."""
    path = db_path or get_db_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
