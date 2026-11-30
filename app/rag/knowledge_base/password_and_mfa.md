# SOP 202: Active Directory, Okta MFA & Password Reset Policy

## 1. Password Policy Standards
- Minimum length: 14 characters.
- Must contain uppercase letters, lowercase letters, numbers, and special symbols (!@#$%^&*).
- Cannot contain portions of the user's full name or previous 10 passwords.
- Passwords expire every 90 days.

## 2. Account Lockout Self-Service
- Accounts automatically lock for 30 minutes after 5 consecutive incorrect login attempts.
- **To Unlock Immediately**:
  1. Navigate to the self-service portal: `https://identity.company.com/unlock`.
  2. Enter your corporate email and verify your identity via SMS or Okta Verify Authenticator.
  3. Once unlocked, wait 60 seconds before re-entering credentials to avoid race condition lockouts.

## 3. Registering a New MFA Device (New Phone Setup)
1. If you changed your smartphone, do not wipe your old device until the new device is enrolled.
2. Sign in to `https://login.company.com/settings`.
3. Under "Security Factors", select "Add New Authenticator".
4. Scan the QR code using Google Authenticator, Microsoft Authenticator, or Okta Verify.
5. If you do not have access to your old phone, an IT Service Desk agent must perform a voice verification before resetting your MFA tokens.
