from contextlib import asynccontextmanager
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db, init_db
from app.kafka import publish
from app.config import INBOUND_TOPIC
from app.models import Ticket
from app.schemas import TicketCreate, TicketResponse
from app.worker import start_worker

@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    task = None
    try:
        task = asyncio.create_task(start_worker())
    except Exception:
        pass
    yield
    if task:
        task.cancel()

import asyncio
app = FastAPI(title="AI Customer Support Automation API", version="1.0.0", lifespan=lifespan)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/api/tickets", response_model=TicketResponse)
async def create_ticket(payload: TicketCreate, db: Session = Depends(get_db)):
    ticket = Ticket(**payload.model_dump())
    db.add(ticket)
    db.commit()
    db.refresh(ticket)

    await publish(INBOUND_TOPIC, {"ticket_id": ticket.id})
    return ticket

@app.get("/api/tickets", response_model=list[TicketResponse])
def list_tickets(db: Session = Depends(get_db)):
    return db.query(Ticket).order_by(Ticket.id.desc()).all()

@app.get("/api/tickets/{ticket_id}", response_model=TicketResponse)
def get_ticket(ticket_id: int, db: Session = Depends(get_db)):
    ticket = db.get(Ticket, ticket_id)
    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")
    return ticket
