# AI Customer Support Automation — Backend

FastAPI backend that receives customer support tickets, publishes them to Kafka,
classifies intent, recommends a solution, and generates a response draft.

## Stack
- Python 3.11+
- FastAPI
- Kafka (aiokafka)
- Pydantic
- scikit-learn (optional local classifier)
- Docker Compose

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

Kafka must be available at `KAFKA_BOOTSTRAP_SERVERS`, default `localhost:9092`.

## Docker

```bash
docker compose up --build
```

## API

- `POST /api/tickets` — submit a customer query
- `GET /api/tickets` — list processed tickets
- `GET /api/tickets/{ticket_id}` — get one ticket
- `GET /health` — health check
- Swagger UI: http://localhost:8000/docs

## Flow

1. React dashboard submits a ticket.
2. FastAPI persists it as `PENDING` and publishes it to Kafka topic `support.tickets.inbound`.
3. Kafka consumer classifies the query, recommends a solution, and drafts a response.
4. Result is saved and published to `support.tickets.processed`.
5. Dashboard polls `/api/tickets` for updated results.
