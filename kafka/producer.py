from kafka import KafkaProducer
import pandas as pd
import json
import time

producer = KafkaProducer(
    bootstrap_servers="localhost:9092",
    value_serializer=lambda x: json.dumps(x).encode("utf-8")
)

df = pd.read_csv("machine_data.csv")

for _, row in df.iterrows():

    data = {
        "machine_id": row["machine_id"],
        "temperature": float(row["temperature"]),
        "vibration": float(row["vibration"]),
        "current_r": float(row["current_r"]),
        "current_y": float(row["current_y"]),
        "current_b": float(row["current_b"]),
        "power": float(row["power"]),
        "rpm": float(row["rpm"])
    }

    producer.send(
        "machine-data",
        value=data
    )

    print("Sent:", data)

    time.sleep(2)

producer.flush()

print("Dataset completed")