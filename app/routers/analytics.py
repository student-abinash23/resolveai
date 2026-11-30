from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.database import get_db
from app.models import Ticket, TicketStatus
from app.schemas import AnalyticsSummaryResponse
import datetime

router = APIRouter(prefix="/api/analytics", tags=["Analytics"])

@router.get("/summary", response_model=AnalyticsSummaryResponse)
def get_analytics_summary(db: Session = Depends(get_db)):
    """Computes aggregated service desk operational metrics."""
    tickets = db.query(Ticket).all()
    total_tickets = len(tickets)
    
    open_count = sum(1 for t in tickets if t.status == TicketStatus.OPEN.value)
    in_progress_count = sum(1 for t in tickets if t.status == TicketStatus.IN_PROGRESS.value)
    resolved_count = sum(1 for t in tickets if t.status in [TicketStatus.RESOLVED.value, TicketStatus.CLOSED.value])

    # Category breakdown
    cat_counts = {}
    for t in tickets:
        cat = t.category or "Other"
        cat_counts[cat] = cat_counts.get(cat, 0) + 1

    # Priority breakdown
    prio_counts = {}
    for t in tickets:
        prio = t.priority or "Medium"
        prio_counts[prio] = prio_counts.get(prio, 0) + 1

    # Status breakdown
    status_counts = {}
    for t in tickets:
        st = t.status or "Open"
        status_counts[st] = status_counts.get(st, 0) + 1

    # Calculate average resolution time for resolved tickets
    resolution_times = []
    for t in tickets:
        if t.resolved_at and t.created_at:
            delta = (t.resolved_at - t.created_at).total_seconds() / 3600.0
            if delta >= 0:
                resolution_times.append(delta)

    avg_res_hours = round(sum(resolution_times) / len(resolution_times), 2) if resolution_times else 2.5

    return AnalyticsSummaryResponse(
        total_tickets=total_tickets,
        open_tickets=open_count,
        in_progress_tickets=in_progress_count,
        resolved_tickets=resolved_count,
        avg_resolution_hours=avg_res_hours,
        categories_breakdown=cat_counts,
        priorities_breakdown=prio_counts,
        status_breakdown=status_counts
    )
