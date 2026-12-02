import asyncio
import json
import logging
from aiokafka import AIOKafkaProducer, AIOKafkaConsumer
from app.config import KAFKA_BOOTSTRAP_SERVERS, INBOUND_TOPIC, PROCESSED_TOPIC

logger = logging.getLogger(__name__)
_producer = None

async def get_producer() -> AIOKafkaProducer:
    global _producer
    if _producer is None:
        _producer = AIOKafkaProducer(bootstrap_servers=KAFKA_BOOTSTRAP_SERVERS)
        await _producer.start()
    return _producer

async def publish(topic: str, payload: dict):
    producer = await get_producer()
    await producer.send_and_wait(topic, json.dumps(payload).encode("utf-8"))

async def consume_and_process(handler):
    consumer = AIOKafkaConsumer(
        INBOUND_TOPIC,
        bootstrap_servers=KAFKA_BOOTSTRAP_SERVERS,
        group_id="support-ai-workers",
        auto_offset_reset="earliest",
    )
    await consumer.start()
    try:
        async for msg in consumer:
            try:
                payload = json.loads(msg.value.decode("utf-8"))
                result = await handler(payload)
                await publish(PROCESSED_TOPIC, result)
            except Exception:
                logger.exception("Failed to process Kafka message")
    finally:
        await consumer.stop()
