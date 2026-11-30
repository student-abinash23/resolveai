import datetime
from sqlalchemy import Column, Integer, String, Text, DateTime, Float, Enum
import enum
from app.database import Base

class TicketStatus(str, enum.Enum):
    OPEN = "Open"
    IN_PROGRESS = "In Progress"
    RESOLVED = "Resolved"
    CLOSED = "Closed"

class TicketCategory(str, enum.Enum):
    NETWORK = "Network & VPN"
    HARDWARE = "Hardware"
    ACCESS = "Software & Access"
    EMAIL = "Email & Collaboration"
    SECURITY = "Security"

class TicketPriority(str, enum.Enum):
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"
    CRITICAL = "Critical"

class Ticket(Base):
    __tablename__ = "tickets"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=False)
    requester_email = Column(String(255), nullable=False)
    requester_name = Column(String(255), nullable=True)
    
    # ML & Triage predictions
    category = Column(String(64), nullable=False, default=TicketCategory.ACCESS.value)
    priority = Column(String(32), nullable=False, default=TicketPriority.MEDIUM.value)
    confidence_category = Column(Float, nullable=True)
    confidence_priority = Column(Float, nullable=True)
    
    # AI Troubleshooting / Resolution
    ai_suggested_solution = Column(Text, nullable=True)
    resolution_notes = Column(Text, nullable=True)
    
    # Lifecycle
    status = Column(String(32), nullable=False, default=TicketStatus.OPEN.value)
    assigned_to = Column(String(255), nullable=True)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.datetime.utcnow, onupdate=datetime.datetime.utcnow)
    resolved_at = Column(DateTime, nullable=True)

class KBDocument(Base):
    __tablename__ = "kb_documents"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    title = Column(String(255), nullable=False)
    category = Column(String(64), nullable=False)
    content = Column(Text, nullable=False)
    source_file = Column(String(255), nullable=True)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
