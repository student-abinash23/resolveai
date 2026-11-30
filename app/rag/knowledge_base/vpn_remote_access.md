# SOP 101: Corporate VPN & Remote Access Troubleshooting

## 1. Overview
The corporate virtual private network (VPN) utilizes Cisco AnyConnect and Palo Alto GlobalProtect to establish secure encrypted tunnels to internal enterprise applications, code repositories, and intranet portals.

## 2. Common Errors and Solutions

### Error: "Gateway Not Reachable" or "Connection Timeout"
- **Cause**: Outdated DNS cache, captive portal on local Wi-Fi, or corporate firewall IP block.
- **Troubleshooting Steps**:
  1. Disconnect and reconnect to your local home/hotspot Wi-Fi network.
  2. Open Command Prompt or PowerShell and flush your DNS resolver cache:
     ```bash
     ipconfig /flushdns
     ```
  3. Verify whether your local IP is 192.168.1.x or conflicting with corporate subnet 10.x.x.x.
  4. Change DNS servers on your network adapter temporarily to Cloudflare (`1.1.1.1`) or Google (`8.8.8.8`).
  5. Restart the Cisco AnyConnect / GlobalProtect client service.

### Error: "Host Certificate Verification Failed"
- Verify that your laptop has the latest Root CA certificate installed via Windows Updates or Jamf/Intune sync.
- If traveling internationally, connect via the secondary European or Asian gateway listed in the gateway dropdown.

### MFA Push Not Arriving
- Open your Authenticator app manually and enter the 6-digit rolling OTP passcode instead of waiting for push notification.
