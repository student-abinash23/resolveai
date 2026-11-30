# SOP 505: Security Incident Response & Phishing Reporting

## 1. Suspicious Phishing Email Identified
- **Indicators**: Urgent demands for money or gift cards, fake CEO spoofing, mismatched sender domain (e.g. `@company-internal.co` instead of `@company.com`), requests to enter passwords on external forms.
- **Protocol**:
  1. Do NOT click any links, download attachments, or reply to the email.
  2. Click the **"Report Phishing" (FishHook icon)** in your Outlook ribbon.
  3. If you accidentally entered your password into a form:
     - Disconnect from the internet immediately (toggle Wi-Fi off or pull Ethernet cable).
     - Call the 24/7 Security Operations Center (SOC) hotline at +1-800-SEC-DESK.
     - Change your master Active Directory / Okta password from a secondary safe device.

## 2. Lost or Stolen Company Device
- Immediate report is mandatory within 1 hour of loss.
- Provide the asset tag or serial number to the IT security hotline.
- Security engineers will trigger an immediate Microsoft Intune / Jamf remote wipe and revoke all Active Directory session tokens.
