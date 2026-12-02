from datetime import datetime
from typing import Optional
from pydantic import BaseModel, EmailStr, Field

class TicketCreate(BaseModel):
    customer_name: str = Field(min_length=2, max_length=120)
    customer_email: EmailStr
    subject: str = Field(min_length=3, max_length=200)
    message: str = Field(min_length=10)

class TicketResponse(BaseModel):
    id: int
    customer_name: str
    customer_email: str
    subject: str
    message: str
    status: str
    category: Optional[str]
    priority: Optional[str]
    confidence: Optional[str]
    recommended_solution: Optional[str]
    generated_response: Optional[str]
    summary: Optional[str]
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
