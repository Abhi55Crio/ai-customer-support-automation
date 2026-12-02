import asyncio
from app.ai_service import AIService
from app.database import SessionLocal, init_db
from app.kafka import consume_and_process
from app.models import Ticket

ai = AIService()

async def process_ticket(payload: dict) -> dict:
    db = SessionLocal()
    try:
        ticket = db.get(Ticket, payload["ticket_id"])
        if not ticket:
            return payload

        classification = ai.classify(ticket.message)
        ticket.category = classification["category"]
        ticket.confidence = classification["confidence"]
        ticket.priority = "HIGH" if classification["category"] == "technical" else "MEDIUM"
        ticket.recommended_solution = ai.recommend(ticket.category)
        ticket.generated_response = ai.draft_response(
            ticket.category, ticket.customer_name, ticket.message
        )
        ticket.summary = ai.summarize(ticket.message)
        ticket.status = "PROCESSED"
        db.commit()

        return {
            "ticket_id": ticket.id,
            "status": ticket.status,
            "category": ticket.category,
            "priority": ticket.priority,
            "confidence": ticket.confidence,
            "recommended_solution": ticket.recommended_solution,
            "generated_response": ticket.generated_response,
            "summary": ticket.summary,
        }
    finally:
        db.close()

async def start_worker():
    init_db()
    await consume_and_process(process_ticket)

if __name__ == "__main__":
    asyncio.run(start_worker())
