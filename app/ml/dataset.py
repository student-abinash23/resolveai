"""
Curated IT Service Desk Training Dataset
Categories:
- Network & VPN
- Hardware
- Software & Access
- Email & Collaboration
- Security

Priorities:
- Low
- Medium
- High
- Critical
"""

IT_TICKET_TRAINING_DATA = [
    # Network & VPN
    {
        "text": "Cannot connect to corporate VPN AnyConnect gateway unreachable timeout error",
        "category": "Network & VPN",
        "priority": "High"
    },
    {
        "text": "Wi-Fi keeps dropping on the 4th floor conference room access point disconnections",
        "category": "Network & VPN",
        "priority": "Medium"
    },
    {
        "text": "GlobalProtect VPN client says secure gateway is not responding authentication failed",
        "category": "Network & VPN",
        "priority": "High"
    },
    {
        "text": "Entire office local area network switch is offline no internet for sales team",
        "category": "Network & VPN",
        "priority": "Critical"
    },
    {
        "text": "Slow internet connection speed test shows less than 2 Mbps in branch office",
        "category": "Network & VPN",
        "priority": "Medium"
    },
    {
        "text": "Cannot access internal intranet portal internal DNS resolution failing",
        "category": "Network & VPN",
        "priority": "High"
    },
    {
        "text": "Need guest Wi-Fi credentials for external visitors arriving next week",
        "category": "Network & VPN",
        "priority": "Low"
    },
    {
        "text": "Ethernet wall port 3B at desk 42 is physically broken no link light",
        "category": "Network & VPN",
        "priority": "Low"
    },
    {
        "text": "Core router flap causing intermittent latency across production subnet",
        "category": "Network & VPN",
        "priority": "Critical"
    },
    {
        "text": "Home office VPN error code 412 host certificate verification rejected",
        "category": "Network & VPN",
        "priority": "Medium"
    },

    # Hardware
    {
        "text": "Dell laptop screen flickering violently and turning black periodically",
        "category": "Hardware",
        "priority": "High"
    },
    {
        "text": "MacBook Pro battery swelling trackpad hard to press bulging chassis",
        "category": "Hardware",
        "priority": "Critical"
    },
    {
        "text": "Need dual monitor displayport cable and USB-C dock replacement",
        "category": "Hardware",
        "priority": "Low"
    },
    {
        "text": "Desk phone handset has static noise and audio cutting out",
        "category": "Hardware",
        "priority": "Low"
    },
    {
        "text": "Laptop keyboard keycaps broken specifically enter and spacebar keys",
        "category": "Hardware",
        "priority": "Medium"
    },
    {
        "text": "Workstation refuses to power on no LED light power supply possibly dead",
        "category": "Hardware",
        "priority": "High"
    },
    {
        "text": "Office laser printer 2nd floor jammed and spitting toner error E-04",
        "category": "Hardware",
        "priority": "Medium"
    },
    {
        "text": "Ergonomic wireless mouse stopped tracking bluetooth sensor malfunction",
        "category": "Hardware",
        "priority": "Low"
    },
    {
        "text": "Executive conference room main AV display projector bulb burnt out before board meeting",
        "category": "Hardware",
        "priority": "Critical"
    },
    {
        "text": "External backup SSD drive clicking noise and failing to mount on Windows",
        "category": "Hardware",
        "priority": "High"
    },

    # Software & Access
    {
        "text": "Locked out of Active Directory account after 3 failed password attempts",
        "category": "Software & Access",
        "priority": "High"
    },
    {
        "text": "Requesting access to Jira project engineering board and Confluence space",
        "category": "Software & Access",
        "priority": "Low"
    },
    {
        "text": "SAP ERP logon error 10061 connection refused by application server",
        "category": "Software & Access",
        "priority": "Critical"
    },
    {
        "text": "Need PyCharm Professional license key renewed for data science team",
        "category": "Software & Access",
        "priority": "Medium"
    },
    {
        "text": "Okta MFA push notifications not arriving on new iPhone Authenticator setup",
        "category": "Software & Access",
        "priority": "High"
    },
    {
        "text": "New hire onboarded today needs Salesforce and GitHub enterprise permissions",
        "category": "Software & Access",
        "priority": "Medium"
    },
    {
        "text": "Adobe Creative Cloud license expired needs department approval renewal",
        "category": "Software & Access",
        "priority": "Low"
    },
    {
        "text": "Docker Desktop installation requires local admin rights on developer laptop",
        "category": "Software & Access",
        "priority": "Medium"
    },
    {
        "text": "Payroll software crash unhandled exception during month end salary processing",
        "category": "Software & Access",
        "priority": "Critical"
    },
    {
        "text": "Requesting read-only access to financial analytics Snowflake warehouse",
        "category": "Software & Access",
        "priority": "Low"
    },

    # Email & Collaboration
    {
        "text": "Outlook keeps crashing on launch with error mso20win32client.dll",
        "category": "Email & Collaboration",
        "priority": "High"
    },
    {
        "text": "Cannot send emails to external domains Exchange queue 451 4.4.0 timeout",
        "category": "Email & Collaboration",
        "priority": "Critical"
    },
    {
        "text": "Microsoft Teams microphone not working during team standup calls",
        "category": "Email & Collaboration",
        "priority": "Medium"
    },
    {
        "text": "Need distribution list created for APAC marketing team announcement",
        "category": "Email & Collaboration",
        "priority": "Low"
    },
    {
        "text": "Shared mailbox billing@company.com missing from Outlook sidebar folder list",
        "category": "Email & Collaboration",
        "priority": "Medium"
    },
    {
        "text": "Slack message notifications delayed by 30 minutes on desktop app",
        "category": "Email & Collaboration",
        "priority": "Low"
    },
    {
        "text": "Calendar invite double booking error Zoom room scheduling synchronization broken",
        "category": "Email & Collaboration",
        "priority": "Medium"
    },
    {
        "text": "Mailbox storage full warning exceeded 50GB quota cannot receive new invoices",
        "category": "Email & Collaboration",
        "priority": "High"
    },
    {
        "text": "Company-wide email broadcast failed with throttling error Exchange Online",
        "category": "Email & Collaboration",
        "priority": "Critical"
    },
    {
        "text": "Out of office automatic reply rule not firing for external senders",
        "category": "Email & Collaboration",
        "priority": "Low"
    },

    # Security
    {
        "text": "Received suspicious phishing email pretending to be CEO wire transfer urgent",
        "category": "Security",
        "priority": "Critical"
    },
    {
        "text": "BitLocker recovery key screen appeared after BIOS firmware update boot locked",
        "category": "Security",
        "priority": "High"
    },
    {
        "text": "CrowdStrike Falcon detected ransomware heuristic trojan in downloads folder",
        "category": "Security",
        "priority": "Critical"
    },
    {
        "text": "Lost corporate laptop in airport transit terminal urgently need remote device wipe",
        "category": "Security",
        "priority": "Critical"
    },
    {
        "text": "Security badge access card deactivated at front building turnstile",
        "category": "Security",
        "priority": "Medium"
    },
    {
        "text": "USB flash drive blocked by endpoint data loss prevention DLP security policy",
        "category": "Security",
        "priority": "Medium"
    },
    {
        "text": "Suspicious login alert from IP address in unknown overseas country at 3 AM",
        "category": "Security",
        "priority": "Critical"
    },
    {
        "text": "Need permission to test open source library through security vulnerability scan",
        "category": "Security",
        "priority": "Low"
    },
    {
        "text": "Annual cybersecurity compliance awareness training certificate submission",
        "category": "Security",
        "priority": "Low"
    },
    {
        "text": "SSL certificate expired on internal HR employee portal showing warning",
        "category": "Security",
        "priority": "High"
    }
]
