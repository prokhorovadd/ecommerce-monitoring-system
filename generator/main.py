import time
import uuid
import json
import random
from faker import Faker
import pika
from datetime import datetime

fake = Faker()

import os
RABBITMQ_HOST = os.getenv("RABBITMQ_HOST", "localhost")
RABBITMQ_USER = "user"
RABBITMQ_PASS = "password"

# Подключение к RabbitMQ
credentials = pika.PlainCredentials(RABBITMQ_USER, RABBITMQ_PASS)
connection = pika.BlockingConnection(
    pika.ConnectionParameters(host=RABBITMQ_HOST, credentials=credentials)
)
channel = connection.channel()
channel.exchange_declare(exchange='events', exchange_type='topic', durable=True)

EVENT_TYPES = ['view', 'add_to_cart', 'purchase', 'error']
PRODUCTS = [f'p{i}' for i in range(1, 21)]
DEVICES = ['mobile', 'desktop']
REGIONS = ['EU', 'US', 'ASIA']

def generate_event():
    event_type = random.choices(EVENT_TYPES, weights=[0.6,0.25,0.1,0.05])[0]
    event = {
        "event_id": str(uuid.uuid4()),
        "event_type": event_type,
        "user_id": f'u_{random.randint(1,100)}',
        "session_id": f's_{random.randint(1,1000)}',
        "product_id": random.choice(PRODUCTS),
        "price": round(random.uniform(10,500), 2) if event_type == 'purchase' else 0,
        "timestamp": datetime.utcnow().isoformat(),
        "device": random.choices(DEVICES, weights=[0.7, 0.3])[0],
        "region": random.choices(REGIONS, weights=[0.25, 0.3, 0.45])[0]
    }
    return event

while True:
    event = generate_event()
    channel.basic_publish(
        exchange='events',
        routing_key=event['event_type'],
        body=json.dumps(event)
    )
    print("Sent:", event)
    time.sleep(0.5)  # 2 события в секунду
