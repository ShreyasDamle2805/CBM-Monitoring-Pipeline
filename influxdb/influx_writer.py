from influxdb_client import InfluxDBClient, Point, WritePrecision
from influxdb_client.client.write_api import SYNCHRONOUS

token = "qWl67Aqd7sK1FgU3YfIBDCx0Hb2vKPWFV7BtP6rk1nF3W0ZypXIIk1gWeIH5JpC1Eb_8Q7oIZER0j6_NT8mbpw=="
org = "ukshati"
bucket = "cbm_data"

client = InfluxDBClient(
    url="http://localhost:8086",
    token=token,
    org=org
)

write_api = client.write_api(write_options=SYNCHRONOUS)

machines = [
    ("M1", 75, 0.4, "NORMAL"),
    ("M2", 95, 1.5, "ALERT"),
    ("M3", 65, 0.3, "NORMAL")
]

for machine_id, temp, vib, status in machines:

    point = (
        Point("machine_status")
        .tag("machine_id", machine_id)
        .field("temperature", temp)
        .field("vibration", vib)
        .field("status", status)
        .field("status_code", 1 if status == "ALERT" else 0)
    )

    write_api.write(bucket=bucket, org=org, record=point)

    print(f"Written: {machine_id} -> {status}")

print("Done")