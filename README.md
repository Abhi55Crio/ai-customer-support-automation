# AI Customer Support Automation

AI-powered customer support system that classifies customer queries, recommends solutions, summarizes issues, and generates customer responses. Built with React, FastAPI, Kafka, and Docker.

![AI Customer Support Dashboard](dashboard-screenshot.png)

## Live Demo

Add your deployed URL here after AWS deployment:

- **Live Dashboard:** http://YOUR_EC2_PUBLIC_IP
- **API Health:** http://YOUR_EC2_PUBLIC_IP:8000/health
- **API Docs:** http://YOUR_EC2_PUBLIC_IP:8000/docs

## Features

- Submit customer support tickets from a React dashboard
- Asynchronous ticket processing with Apache Kafka
- AI-based intent classification: billing, technical, account, shipping, and general
- Priority and confidence scoring
- Recommended resolution for each ticket type
- Automatic issue summarization
- AI-generated customer response drafts
- Ticket filtering by status and category
- REST API with Swagger documentation
- Docker-based local and cloud deployment

## Architecture

```text
React Dashboard
      |
      v
FastAPI REST API
      |
      v
Kafka Topic: support.tickets.inbound
      |
      v
AI Worker
      |-- Classifies query
      |-- Determines priority
      |-- Recommends solution
      |-- Summarizes issue
      |-- Generates response
      |
      v
Kafka Topic: support.tickets.processed
      |
      v
Database / Dashboard
```

## Tech Stack

| Layer | Technology |
|---|---|
| Frontend | React, Vite, Axios, CSS |
| Backend | Python, FastAPI, Pydantic |
| Async processing | Apache Kafka, aiokafka |
| Database | SQLite for demo; PostgreSQL recommended for production |
| AI | Rule-based classification engine with optional LLM integration |
| Deployment | Docker, Docker Compose, AWS EC2 |

## Project Structure

```text
ai-support-backend/
├── app/
│   ├── main.py
│   ├── worker.py
│   ├── kafka.py
│   ├── ai_service.py
│   ├── models.py
│   ├── schemas.py
│   ├── database.py
│   └── config.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
└── README.md

ai-support-frontend/
├── src/
│   ├── App.jsx
│   ├── api.js
│   ├── main.jsx
│   └── styles.css
├── index.html
├── package.json
├── vite.config.js
└── README.md
```

## Run Locally

### 1. Start Kafka

```bash
cd ai-support-backend
docker compose up -d kafka
```

### 2. Start Backend

```bash
python -m venv .venv
source .venv/bin/activate      # macOS/Linux
# .venv\Scripts\activate       # Windows

pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload --port 8000
```

Backend: http://localhost:8000  
API docs: http://localhost:8000/docs

### 3. Start Frontend

Open a second terminal:

```bash
cd ai-support-frontend
npm install
cp .env.example .env
npm run dev
```

Dashboard: http://localhost:5173

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/tickets` | Create and process a support ticket |
| GET | `/api/tickets` | Get all tickets |
| GET | `/api/tickets/{id}` | Get a single ticket |
| GET | `/health` | Backend health check |

## Example Request

```json
{
  "customer_name": "Priya Sharma",
  "customer_email": "priya@example.com",
  "subject": "Refund not received",
  "message": "I was charged twice for my subscription and have not received a refund."
}
```

## AI Workflow

1. The customer submits a support request.
2. FastAPI saves the ticket and publishes it to Kafka.
3. The Kafka worker processes the ticket asynchronously.
4. The AI service classifies the issue and assigns a priority.
5. The system recommends a resolution and generates a response.
6. The processed result is saved and displayed in the React dashboard.

## LLM Integration

The demo uses a deterministic rule-based AI engine, so it runs without an external LLM API key.

The service layer is designed to support OpenAI, Perplexity, Azure OpenAI, or an internal enterprise LLM through environment-based configuration.

## AWS Deployment

The application can be deployed on AWS EC2 using Docker Compose:

- React dashboard served through Nginx
- FastAPI backend container
- Kafka container
- SQLite database for demonstration

## Resume Bullet

- Built an AI-powered customer support automation platform using React, FastAPI, Apache Kafka, and Docker; implemented asynchronous ticket processing, intent classification, solution recommendation, summarization, and AI-generated response drafting.

## Author

Add your name and GitHub profile link here.
