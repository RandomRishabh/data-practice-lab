from pyspark.sql import SparkSession


def get_spark(existing_spark=None):
    if existing_spark is not None:
        return existing_spark

    return (
        SparkSession.builder
        .master("local[*]")
        .appName("PySparkLoginStreak")
        .getOrCreate()
    )
