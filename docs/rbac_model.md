Role-Based Access Control Model

Roles Defined:
- Admin: Full access (read, write, delete)
- Manager: Limited access (read, write)
- User: Minimal access (read only)

Access Control Logic:
- Permissions are checked before resource access
- Unauthorized actions are blocked with HTTP 403

Least Privilege:
- Users are assigned the lowest required role by default
- Privilege escalation is restricted to administrators
