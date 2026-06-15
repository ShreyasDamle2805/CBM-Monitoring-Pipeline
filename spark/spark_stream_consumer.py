from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("CBMStreaming") \
    .master("local[*]") \
    .getOrCreate()

spark.sparkContext.setLogLevel("ERROR")

print("Spark started successfully!")

spark.stop()