# SOP 303: Outlook, Exchange & Microsoft Teams Troubleshooting

## 1. Outlook Crash / Freeze on Startup
- **Symptoms**: Outlook hangs on "Loading Profile" or crashes with `mso20win32client.dll` or `KERNELBASE.dll`.
- **Resolution**:
  1. Launch Outlook in Safe Mode: Press `Win + R`, type `outlook.exe /safe`, and hit Enter.
  2. If Outlook launches in Safe Mode, navigate to **File > Options > Add-ins**, manage **COM Add-ins**, and uncheck third-party integrations (Zoom, Webex, Adobe PDF Maker).
  3. Recreate the Outlook profile: Open Control Panel > Mail (Microsoft Outlook) > Show Profiles > Add a new profile and let it sync.

## 2. Mailbox Quota Full (50 GB Limit)
- When reaching 49+ GB, outbound and inbound email delivery may be throttled.
- Clean up deleted items and archive emails older than 12 months using **Online Archive**.
- Empty the **Sync Issues / Conflicts** folder: press `Ctrl + 6` in Outlook to reveal hidden system folders.

## 3. Microsoft Teams Audio / Video Issues
- Ensure peripheral permissions are allowed under Windows Settings > Privacy & Security > Microphone / Camera.
- Clear Teams cache: Exit Microsoft Teams completely. Open File Explorer, go to `%appdata%\Microsoft\Teams` (or `%localappdata%\Packages\MSTeams_8wekyb3d8bbwe\LocalCache`), and clear the cache directories.
