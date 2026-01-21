Security Assessment Report

Tools Used:
- John the Ripper (password cracking simulation)
- SQLite inspection

Testing Performed:
- Password hash analysis
- Brute-force attack simulation

Results:
- bcrypt-hashed passwords were resistant to cracking
- MFA prevented login even if password was known
- RBAC successfully blocked unauthorized access

Recommendations:
- Enforce password rotation
- Add account lockout after failed attempts
- Use hardware-based MFA in production
