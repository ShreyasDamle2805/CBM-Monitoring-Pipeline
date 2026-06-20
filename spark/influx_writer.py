from influxdb_client import (
    InfluxDBClient,
    Point
)

from dotenv import load_dotenv
import os

load_dotenv()

token = os.getenv("INFLUX_TOKEN")
org = os.getenv("INFLUX_ORG")
bucket = os.getenv("INFLUX_BUCKET")
url = os.getenv("INFLUX_URL")

client = InfluxDBClient(
    url=url,
    token=token,
    org=org
)

write_api = client.write_api()


def write_telemetry(data, imbalance):

    point = (
        Point("machine_telemetry")
        .tag("machine_id", data["machine_id"])
        .field("temperature", float(data["temperature"]))
        .field("vibration", float(data["vibration"]))
        .field("current_r", float(data["current_r"]))
        .field("current_y", float(data["current_y"]))
        .field("current_b", float(data["current_b"]))
        .field("power", float(data["power"]))
        .field("rpm", float(data["rpm"]))
        .field("imbalance", float(imbalance))
    )

    write_api.write(
        bucket=bucket,
        record=point
    )


from datetime import datetime


def write_alert(machine_id, fault):

    print(f"WRITING TO INFLUX -> {machine_id} : {fault}")

    point = (
        Point("machine_alerts")
        .tag("machine_id", machine_id)
        .tag("fault_type", fault)
        .field("alert", 1)
        .time(datetime.utcnow())
    )

    write_api.write(
        bucket=bucket,
        record=point
    )