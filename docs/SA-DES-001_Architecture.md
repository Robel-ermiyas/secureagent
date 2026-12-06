# SA-DES-001: System Architecture Overview

- **CI ID:** `SA-DES-001`
- **Version:** `1.0.0`
- **Owner:** Kaleab Birhanu
- **Baseline:** `BL0`

## Component Overview
1. **Frontend (`src/frontend/`):** Static HTML/CSS/JS served by the backend HTTP server (`login.html`, `index.html`, `styles.css`, `app.js`).
2. **Backend API (`src/backend/app.py`):** Python `http.server` exposing:
   - `POST /api/login` — authenticates user via `auth.py`
   - `GET /api/services` — returns available academic services
   - `POST /api/requests` — validates role and submits a service request via `agent_service.py`
   - `GET /api/requests` — returns submitted requests
3. **Persistence (`src/backend/storage.py` + `src/data/secureagent_db.json`):** Reads and writes JSON records atomically.
