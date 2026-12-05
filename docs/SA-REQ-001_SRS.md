# SA-REQ-001: Software Requirements Specification (SRS)

- **CI ID:** `SA-REQ-001`
- **Version:** `1.0.0`
- **Owner:** Robel Ermiyas
- **Baseline:** `BL0`

## 1. Functional Requirements
- **FR-01 (User Authentication):** The system shall allow university users (Students, Faculty, Administrators) to sign in on the login page using their university ID and password.
- **FR-02 (Academic Service Listing):** After authentication, the system shall display a list of available university academic services (Official Transcript Request, Academic Clearance, Course Add/Drop).
- **FR-03 (Core Action — Submit Academic Service Request):** Authenticated users shall be able to select an academic service, enter a brief justification/note, and submit a request that is validated against their role permissions.
- **FR-04 (Persistence):** Submitted requests shall be persisted in a local JSON database (`src/data/secureagent_db.json`) with a unique request ID, timestamp, user ID, and status.

## 2. Non-Functional Requirements
- **NFR-01 (Role Enforcement):** Unauthorized role actions shall be rejected by the backend before persisting data.
- **NFR-02 (Simplicity & Portability):** The prototype shall run locally using Python 3 standard library and static HTML/CSS/JS without external database servers.
- **NFR-03 (Traceability):** Every requirement and source file shall map to a unique CI ID in `docs/CI_Register.xlsx`.
