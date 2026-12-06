"""HTTP server for SecureAgent academic services portal (SA-SRC-BE-001)."""

import json
import os
import sys
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any, Dict

BACKEND_DIR = Path(__file__).resolve().parent
FRONTEND_DIR = BACKEND_DIR.parent / "frontend"
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from agent_service import list_requests, list_services, submit_service_request
from auth import authenticate_user


class SecureAgentHandler(SimpleHTTPRequestHandler):
    """Serve static frontend files and JSON API endpoints."""

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, directory=str(FRONTEND_DIR), **kwargs)

    def _send_json(self, status: int, payload: Any) -> None:
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _read_json_body(self) -> Dict[str, Any]:
        length = int(self.headers.get("Content-Length", "0"))
        raw = self.rfile.read(length) if length > 0 else b"{}"
        return json.loads(raw.decode("utf-8"))

    def do_GET(self) -> None:
        if self.path == "/api/services":
            self._send_json(200, {"services": list_services()})
            return
        if self.path == "/api/requests":
            self._send_json(200, {"requests": list_requests()})
            return
        if self.path == "/":
            self.path = "/login.html"
        super().do_GET()

    def do_POST(self) -> None:
        try:
            body = self._read_json_body()
        except json.JSONDecodeError:
            self._send_json(400, {"error": "Invalid JSON payload."})
            return

        if self.path == "/api/login":
            user = authenticate_user(body.get("user_id", ""), body.get("password", ""))
            if not user:
                self._send_json(401, {"error": "Invalid university ID or password."})
                return
            self._send_json(200, {"user": user})
            return

        if self.path == "/api/requests":
            ok, result = submit_service_request(
                user_id=body.get("user_id", ""),
                role=body.get("role", ""),
                service_id=body.get("service_id", ""),
                notes=body.get("notes", ""),
            )
            self._send_json(201 if ok else 403, result)
            return

        self._send_json(404, {"error": "Endpoint not found."})


def main() -> None:
    host = os.environ.get("SECUREAGENT_HOST", "127.0.0.1")
    port = int(os.environ.get("SECUREAGENT_PORT", "8000"))
    server = ThreadingHTTPServer((host, port), SecureAgentHandler)
    print(f"SecureAgent running at http://{host}:{port}")
    server.serve_forever()


if __name__ == "__main__":
    main()
