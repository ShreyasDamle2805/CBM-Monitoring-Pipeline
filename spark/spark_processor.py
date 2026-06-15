from pyspark.sql import SparkSession
from pyspark.sql.functions import col

spark = SparkSession.builder \
    .appName("CBM Pipeline") \
    .getOrCreate()

data = [
    ("M1", 75, 0.4),
    ("M2", 95, 1.5),
    ("M3", 65, 0.3)
]

df = spark.createDataFrame(
    data,
    ["machine_id", "temperature", "vibration"]
)

result = df.withColumn(
    "status",
    (col("temperature") > 90) | (col("vibration") > 1.0)
)

result.show()

spark.stop()