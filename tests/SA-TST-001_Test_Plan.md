# SA-TST-001: Test Plan and Cases

- **CI ID:** `SA-TST-001`
- **Version:** `0.1.0`
- **Owner:** Helen Zelalem
- **Target Baseline:** `BL1`

## Test Scope
1. **Authentication (`tests/test_auth.py`):**
   - Valid student/faculty credentials return user profile.
   - Invalid password or empty ID returns `None`.
   - Role authorization helper allows permitted roles and rejects unauthorized roles.
2. **Core Service Action (`tests/test_service_action.py`):**
   - Student can submit `SRV-001` (Official Transcript Request) and persist to JSON.
   - Student is blocked from `SRV-004` (Grade Change Review — faculty/admin only).
