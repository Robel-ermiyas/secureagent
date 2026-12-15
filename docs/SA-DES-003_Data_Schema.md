# SA-DES-003: JSON Data Schema Specification

- **CI ID:** `SA-DES-003`
- **Version:** `1.0.0`
- **Owner:** Heaven Tadesse
- **Baseline:** `BL0`

## `src/data/secureagent_db.json` Structure

```json
{
  "users": [
    {
      "id": "ETS1152/15",
      "name": "Robel Ermiyas",
      "role": "student",
      "password": "demo-password"
    }
  ],
  "services": [
    {
      "id": "SRV-001",
      "name": "Official Transcript Request",
      "allowed_roles": ["student", "admin"],
      "description": "Request an official stamped academic transcript."
    }
  ],
  "requests": [
    {
      "request_id": "REQ-0001",
      "user_id": "ETS1152/15",
      "role": "student",
      "service_id": "SRV-001",
      "service_name": "Official Transcript Request",
      "notes": "For scholarship application",
      "status": "Submitted",
      "created_at": "2026-12-05T12:00:00Z"
    }
  ]
}
```
