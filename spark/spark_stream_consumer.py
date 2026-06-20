from kafka import KafkaConsumer
import json

from influx_writer import (
    write_telemetry,
    write_alert
)

from email_sender import send_alert


consumer = KafkaConsumer(
    "machine-data",
    bootstrap_servers="localhost:9092",
    auto_offset_reset="latest",
    enable_auto_commit=True,
    group_id="cbm_group",
    value_deserializer=lambda x:
        json.loads(x.decode("utf-8"))
)


def detect_fault(data, imbalance):

    faults = []

    if data["temperature"] > 80:
        faults.append("OVERHEAT")

    if data["vibration"] > 4:
        faults.append("HIGH_VIBRATION")

    if imbalance > 20:
        faults.append("CURRENT_IMBALANCE")

    if data["rpm"] < 1430:
        faults.append("RPM_DROP")

    if len(faults) == 0:
        return "NORMAL"

    return ",".join(faults)


print("Listening...")


for msg in consumer:

    data = msg.value

    imbalance = (
        max(
            data["current_r"],
            data["current_y"],
            data["current_b"]
        )
        -
        min(
            data["current_r"],
            data["current_y"],
            data["current_b"]
        )
    )

    write_telemetry(
        data,
        imbalance
    )

    fault = detect_fault(
        data,
        imbalance
    )

    print(data)

    if fault != "NORMAL":

        write_alert(
            data["machine_id"],
            fault
        )

        email_body = (
            f"Machine : {data['machine_id']}\n\n"
            f"Fault : {fault}\n\n"
            f"Temperature : {data['temperature']}\n\n"
            f"Vibration : {data['vibration']}\n\n"
            f"Current Imbalance : {imbalance}\n\n"
            f"Power : {data['power']}\n\n"
            f"RPM : {data['rpm']}"
        )

        try:

            send_alert(
                f"CBM ALERT - {data['machine_id']} - {fault} - {data['temperature']}",
                email_body
            )

        except Exception as e:

            print(
                "Email Error:",
                e
            )

        print("ALERT GENERATED")