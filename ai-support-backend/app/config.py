import os
from dotenv import load_dotenv

load_dotenv()

KAFKA_BOOTSTRAP_SERVERS = os.getenv("KAFKA_BOOTSTRAP_SERVERS", "localhost:9092")
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./support.db")
INBOUND_TOPIC = os.getenv("INBOUND_TOPIC", "support.tickets.inbound")
PROCESSED_TOPIC = os.getenv("PROCESSED_TOPIC", "support.tickets.processed")
USE_LLM = os.getenv("USE_LLM", "false").lower() == "true"
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
