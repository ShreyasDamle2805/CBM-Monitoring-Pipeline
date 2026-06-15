from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("CBM Analysis") \
    .getOrCreate()

data = [
    ("M1", 75, 0.4),
    ("M2", 88, 0.9),
    ("M3", 95, 1.5),
    ("M4", 70, 0.3)
]

columns = ["machine_id", "temperature", "vibration"]

df = spark.createDataFrame(data, columns)

print("\n=== Machine Data ===")
df.show()

print("\n=== Machines needing maintenance ===")

alerts = df.filter(
    (df.temperature > 90) |
    (df.vibration > 1.0)
)

alerts.show()

spark.stop()