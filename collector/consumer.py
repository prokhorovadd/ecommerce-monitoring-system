import pika
import json
from datetime import datetime
from clickhouse_driver import Client

# -----------------------------
# RabbitMQ
# -----------------------------
import os
RABBITMQ_HOST = os.getenv("RABBITMQ_HOST", "localhost")
RABBITMQ_USER = "user"
RABBITMQ_PASS = "password"

# -----------------------------
# ClickHouse
# -----------------------------
CLICKHOUSE_HOST = os.getenv("CLICKHOUSE_HOST", "localhost")
CLICKHOUSE_DB = "ecommerce"

ch_client = Client(host=CLICKHOUSE_HOST, database=CLICKHOUSE_DB)

# -----------------------------
# Подключение к RabbitMQ
# -----------------------------
credentials = pika.PlainCredentials(RABBITMQ_USER, RABBITMQ_PASS)
connection = pika.BlockingConnection(
    pika.ConnectionParameters(host=RABBITMQ_HOST, credentials=credentials)
)
channel = connection.channel()

channel.exchange_declare(exchange="events", exchange_type="topic", durable=True)
queue_name = "events.raw"
channel.queue_declare(queue=queue_name, durable=True)
channel.queue_bind(exchange="events", queue=queue_name, routing_key="#")

# -----------------------------
# SQL-шаблон вставки
# -----------------------------
INSERT_SQL = """
INSERT INTO events (
    event_time,
    event_type,
    event_id,
    user_id,
    session_id,
    product_id,
    price,
    device,
    region
) VALUES
"""

# -----------------------------
# Callback обработки сообщений
# -----------------------------
def callback(ch, method, properties, body):
    try:
        event = json.loads(body)

        row = (
            datetime.fromisoformat(event["timestamp"]),
            event["event_type"],
            event["event_id"],
            event["user_id"],
            event["session_id"],
            event["product_id"],
            float(event["price"]),
            event["device"],
            event["region"]
        )

        ch_client.execute(INSERT_SQL, [row])

        print(f"[x] Inserted event {event['event_type']} {event['event_id']}")
        ch.basic_ack(delivery_tag=method.delivery_tag)

    except Exception as e:
        print("Error:", e)

# -----------------------------
# Start consuming
# -----------------------------
channel.basic_consume(queue=queue_name, on_message_callback=callback)

print("[*] Waiting for messages. Ctrl+C to exit.")
channel.start_consuming()

