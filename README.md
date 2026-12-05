# SecureAgent

**SecureAgent: A Zero-Trust, Role-Governed AI Agent Platform for University Academic Services**

Department of Software Engineering — Addis Ababa Science and Technology University (AASTU)  
Course: Software Configuration Management  
Instructor: Mr. Yimer A.

---

## Project Overview

SecureAgent is a role-governed academic service portal that demonstrates Software Configuration Management (SCM) practices under IEEE Std 828-2012. The application provides:
- **Authentication (`src/frontend/login.html`):** Role-based sign-in for students, faculty, and academic administrators.
- **Academic Service List (`src/frontend/index.html`):** Catalog of university academic services (official transcript request, clearance form, course add/drop).
- **Core Functional Action (`src/backend/agent_service.py`):** Submitting and validating a role-governed academic service request.
- **JSON Persistence (`src/data/secureagent_db.json`):** Lightweight local JSON storage for users, services, and request records.

---

## Repository Structure

```text
secureagent/
├── docs/          # SCMP, Project Plan, CI Register, SRS, Design Specs, Change Log
├── src/           # Frontend (HTML/CSS/JS), Backend (Python), and JSON Data Store
├── tests/         # Test Plan and automated unit/integration tests
├── releases/      # Versioned release notes and packaged baselines (v1.0, v1.1)
└── .github/       # PR template, Change Request issue template, CI workflow
```

---

## Team & SCM Roles

| No. | Member | Student ID | Project & SCM Role |
| --- | --- | --- | --- |
| 1 | Robel Ermiyas | ETS1152/15 | Team Lead / Project Manager & SCM Manager (CCB Chair) |
| 2 | Kaleab Birhanu | ETS0730/15 | Backend Developer (CCB Member) |
| 3 | Haymanot Girma | ETS0651/15 | Frontend Developer |
| 4 | Heaven Tadesse | ETS0655/15 | AI Agent & Database Developer |
| 5 | Helen Zelalem | ETS0660/15 | Test & QA Engineer (CCB Member) |
| 6 | Helen Lemessa | ETS0659/15 | Documentation & DevOps (Configuration Librarian) |

---

## Local Setup & Running Tests

```bash
# Run the backend server (Python 3 standard library)
python3 src/backend/app.py

# Run unit and integration tests
python3 -m unittest discover -s tests -v
```
