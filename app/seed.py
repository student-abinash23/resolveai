import datetime
import random
from app.database import SessionLocal, Base, engine
from app.models import Ticket, TicketStatus, TicketCategory, TicketPriority
from app.ml.predictor import predictor

def seed_database():
    """Populates historical tickets for testing and analytics dashboard demonstration."""
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()

    # Check if already seeded
    existing_count = db.query(Ticket).count()
    if existing_count >= 15:
        print(f"[Seed] Database already has {existing_count} tickets. Skipping seed.")
        db.close()
        return

    sample_issues = [
        ("Cisco AnyConnect gives Gateway Unreachable", "Cannot connect to VPN from home Wi-Fi after router reboot.", "sarah.connor@corp.com", "Sarah Connor", "Network & VPN", "High"),
        ("Outlook crashes on launch after update", "Error mentioning mso20win32client.dll when launching Outlook.", "mike.ross@corp.com", "Mike Ross", "Email & Collaboration", "High"),
        ("Need access to Jira Engineering board", "Please grant access to the frontend payments board on Jira.", "rachel.zane@corp.com", "Rachel Zane", "Software & Access", "Low"),
        ("Laptop battery bulging significantly", "The bottom trackpad is pushed up and chassis is bent near battery.", "harvey.specter@corp.com", "Harvey Specter", "Hardware", "Critical"),
        ("Suspicious email requesting gift cards from CEO", "Received email from ceo@corp-executive.com demanding urgent wire transfer.", "donna.paulsen@corp.com", "Donna Paulsen", "Security", "Critical"),
        ("Wi-Fi keeps dropping on 3rd floor", "Disconnects every 10 minutes in the conference room.", "louis.litt@corp.com", "Louis Litt", "Network & VPN", "Medium"),
        ("Printer on 2nd floor out of paper and jammed", "LaserJet 400 paper jam error E-02.", "alex.williams@corp.com", "Alex Williams", "Hardware", "Low"),
        ("SAP ERP logon error 10061 connection refused", "Cannot process monthly invoicing on finance server.", "katrina.bennett@corp.com", "Katrina Bennett", "Software & Access", "Critical"),
        ("Okta MFA push not received on new phone", "Switched to iPhone 16 and not getting push notifications.", "jessica.pearson@corp.com", "Jessica Pearson", "Software & Access", "High"),
        ("Dual monitor USB-C dock not detecting screen", "Secondary Dell monitor displays No Signal via dock.", "robert.zane@corp.com", "Robert Zane", "Hardware", "Medium"),
        ("Distribution list needed for Q4 Marketing", "Please create marketing-q4@corp.com with 12 members.", "brian.altman@corp.com", "Brian Altman", "Email & Collaboration", "Low"),
        ("Teams microphone cutting out in meetings", "Others say my voice sounds robotic and cuts off.", "samantha.wheeler@corp.com", "Samantha Wheeler", "Email & Collaboration", "Medium"),
        ("Lost company badge at front entrance", "Need a replacement badge printed for turnstile access.", "harold.gunderson@corp.com", "Harold Gunderson", "Security", "Medium"),
        ("Requesting Python IDE license renewal", "PyCharm subscription expired for backend dev team.", "gretchen.bodinski@corp.com", "Gretchen Bodinski", "Software & Access", "Low"),
        ("BitLocker recovery screen on startup", "After BIOS update, Windows asks for 48-digit recovery key.", "norman.bates@corp.com", "Norman Bates", "Security", "High"),
    ]

    now = datetime.datetime.utcnow()

    for title, desc, email, name, cat, prio in sample_issues:
        full_text = f"{title}. {desc}"
        pred = predictor.predict(full_text)
        
        # Randomize status and realistic resolution times for dashboard
        status_choice = random.choice([TicketStatus.RESOLVED.value, TicketStatus.RESOLVED.value, TicketStatus.IN_PROGRESS.value, TicketStatus.OPEN.value])
        days_ago = random.randint(1, 14)
        created_at = now - datetime.timedelta(days=days_ago, hours=random.randint(1, 12))
        
        resolved_at = None
        if status_choice == TicketStatus.RESOLVED.value:
            res_hours = random.uniform(1.2, 8.5)
            resolved_at = created_at + datetime.timedelta(hours=res_hours)

        ticket = Ticket(
            title=title,
            description=desc,
            requester_email=email,
            requester_name=name,
            category=cat or pred["category"],
            priority=prio or pred["priority"],
            confidence_category=pred["confidence_category"],
            confidence_priority=pred["confidence_priority"],
            ai_suggested_solution="Follow standard troubleshooting procedure as per IT SOP.",
            status=status_choice,
            assigned_to="Tier-1 Support Team" if status_choice != TicketStatus.OPEN.value else None,
            created_at=created_at,
            resolved_at=resolved_at
        )
        db.add(ticket)

    db.commit()
    print(f"[Seed] Successfully seeded {len(sample_issues)} sample IT tickets.")
    db.close()

if __name__ == "__main__":
    seed_database()
