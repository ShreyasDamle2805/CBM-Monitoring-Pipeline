from kafka import KafkaProducer
import json
import time
import random

producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

while True:
    data = {
        "machine_id": random.choice(["M1", "M2", "M3"]),
        "temperature": random.randint(60, 110),
        "vibration": round(random.uniform(0.2, 2.0), 2)
    }

    producer.send("machine-data", value=data)

    print("Sent:", data)

    time.sleep(2)