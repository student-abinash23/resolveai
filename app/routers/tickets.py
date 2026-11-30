from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
import datetime

from app.database import get_db
from app.models import Ticket, TicketStatus
from app.schemas import TicketCreate, TicketResponse, TicketUpdate, TriagePrediction
from app.ml.predictor import predictor
from app.rag.chain import rag_pipeline

router = APIRouter(prefix="/api/tickets", tags=["Tickets"])

@router.post("/", response_model=TicketResponse)
def create_ticket(ticket_in: TicketCreate, db: Session = Depends(get_db)):
    """
    Submits a new IT ticket.
    Auto-predicts category & priority with ML and generates initial AI troubleshooting steps.
    """
    full_text = f"{ticket_in.title}. {ticket_in.description}"
    
    # 1. ML Classification
    prediction = predictor.predict(full_text)
    
    # 2. RAG troubleshooting suggestion
    rag_result = rag_pipeline.query(full_text)
    suggested_solution = rag_result.get("answer", "")

    new_ticket = Ticket(
        title=ticket_in.title,
        description=ticket_in.description,
        requester_email=ticket_in.requester_email,
        requester_name=ticket_in.requester_name,
        category=prediction["category"],
        priority=prediction["priority"],
        confidence_category=prediction["confidence_category"],
        confidence_priority=prediction["confidence_priority"],
        ai_suggested_solution=suggested_solution,
        status=TicketStatus.OPEN.value
    )
    
    db.add(new_ticket)
    db.commit()
    db.refresh(new_ticket)
    return new_ticket

@router.get("/", response_model=List[TicketResponse])
def list_tickets(
    status: Optional[str] = Query(None, description="Filter by status"),
    category: Optional[str] = Query(None, description="Filter by category"),
    priority: Optional[str] = Query(None, description="Filter by priority"),
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    query = db.query(Ticket)
    if status:
        query = query.filter(Ticket.status == status)
    if category:
        query = query.filter(Ticket.category == category)
    if priority:
        query = query.filter(Ticket.priority == priority)
    
    return query.order_by(Ticket.id.desc()).offset(skip).limit(limit).all()

@router.get("/{ticket_id}", response_model=TicketResponse)
def get_ticket(ticket_id: int, db: Session = Depends(get_db)):
    ticket = db.query(Ticket).filter(Ticket.id == ticket_id).first()
    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")
    return ticket

@router.patch("/{ticket_id}", response_model=TicketResponse)
def update_ticket(ticket_id: int, update_in: TicketUpdate, db: Session = Depends(get_db)):
    ticket = db.query(Ticket).filter(Ticket.id == ticket_id).first()
    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")

    update_data = update_in.dict(exclude_unset=True)
    for field, val in update_data.items():
        setattr(ticket, field, val)

    if update_in.status == TicketStatus.RESOLVED.value and not ticket.resolved_at:
        ticket.resolved_at = datetime.datetime.utcnow()

    db.commit()
    db.refresh(ticket)
    return ticket

@router.post("/triage-preview", response_model=TriagePrediction)
def preview_triage(title: str, description: str):
    """Real-time ML preview for category & priority without persisting to DB."""
    full_text = f"{title}. {description}"
    pred = predictor.predict(full_text)
    return TriagePrediction(
        category=pred["category"],
        priority=pred["priority"],
        confidence_category=pred["confidence_category"],
        confidence_priority=pred["confidence_priority"],
        reasoning=f"Classified based on key IT support indicators with {pred['confidence_category']*100:.1f}% category confidence."
    )
