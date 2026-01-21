Authentication Policy

This system enforces strong authentication using the following mechanisms:

1. Password Policy
- Minimum 12 characters
- Combination of uppercase, lowercase, numbers, and symbols
- Passwords are never stored in plaintext

2. Password Protection
- Passwords are hashed using bcrypt
- Salted hashing prevents rainbow table attacks

3. Multi-Factor Authentication
- Time-based One-Time Passwords (TOTP) are used
- Compatible with Google Authenticator
- MFA is mandatory during login

These measures significantly reduce the risk of unauthorized access.
