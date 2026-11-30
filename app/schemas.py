from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime

class TicketBase(BaseModel):
    title: str = Field(..., example="Cannot connect to corporate VPN from home")
    description: str = Field(..., example="Cisco AnyConnect gives error 'Gateway not reachable' after entering credentials")
    requester_email: str = Field(..., example="john.doe@company.com")
    requester_name: Optional[str] = Field("Employee", example="John Doe")

class TicketCreate(TicketBase):
    pass

class TicketUpdate(BaseModel):
    status: Optional[str] = None
    priority: Optional[str] = None
    category: Optional[str] = None
    assigned_to: Optional[str] = None
    resolution_notes: Optional[str] = None

class TicketResponse(TicketBase):
    id: int
    category: str
    priority: str
    confidence_category: Optional[float] = None
    confidence_priority: Optional[float] = None
    ai_suggested_solution: Optional[str] = None
    resolution_notes: Optional[str] = None
    status: str
    assigned_to: Optional[str] = None
    created_at: datetime
    updated_at: datetime
    resolved_at: Optional[datetime] = None

    class Config:
        from_attributes = True

class TriagePrediction(BaseModel):
    category: str
    priority: str
    confidence_category: float
    confidence_priority: float
    reasoning: Optional[str] = None

class AskAssistantRequest(BaseModel):
    query: str
    requester_email: Optional[str] = "user@company.com"

class AskAssistantResponse(BaseModel):
    query: str
    answer: str
    sources: List[Dict[str, Any]]
    confidence: str = "High"

class AnalyticsSummaryResponse(BaseModel):
    total_tickets: int
    open_tickets: int
    in_progress_tickets: int
    resolved_tickets: int
    avg_resolution_hours: float
    categories_breakdown: Dict[str, int]
    priorities_breakdown: Dict[str, int]
    status_breakdown: Dict[str, int]
