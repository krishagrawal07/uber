from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from pyspark.sql import DataFrame, SparkSession
from pyspark.sql import functions as F
from pyspark.sql.types import DoubleType, IntegerType, StringType, StructField, StructType


@dataclass(frozen=True)
class StreamingJobConfig:
    kafka_bootstrap_servers: str = "localhost:9092"
    input_topic: str = "rides"
    checkpoint_path: str = "./checkpoints/ride-analytics"
    raw_output_path: str = "s3a://ride-analytics/raw"
    watermark_delay_seconds: int = 300
    micro_batch_interval: str = "10 seconds"


RIDE_EVENT_SCHEMA = StructType(
    [
        StructField("ride_id", StringType(), False),
        StructField("driver_id", StringType(), False),
        StructField("passenger_id", StringType(), False),
        StructField("pickup_location", StringType(), False),
        StructField("drop_location", StringType(), False),
        StructField("pickup_lat", DoubleType(), False),
        StructField("pickup_long", DoubleType(), False),
        StructField("drop_lat", DoubleType(), False),
        StructField("drop_long", DoubleType(), False),
        StructField("ride_status", StringType(), False),
        StructField("ride_type", StringType(), False),
        StructField("fare", DoubleType(), False),
        StructField("distance", DoubleType(), False),
        StructField("duration", IntegerType(), False),
        StructField("surge_multiplier", DoubleType(), False),
        StructField("payment_type", StringType(), False),
        StructField("city", StringType(), False),
        StructField("country", StringType(), False),
        StructField("timestamp", StringType(), False),
    ]
)


def build_spark_session(app_name: str = "ride-analytics-streaming") -> SparkSession:
    return (
        SparkSession.builder.appName(app_name)
        .config("spark.sql.shuffle.partitions", "12")
        .config("spark.sql.streaming.statefulOperator.checkCorrectness", "true")
        .config("spark.sql.streaming.forceDeleteTempCheckpointLocation", "true")
        .getOrCreate()
    )


def read_from_kafka(spark: SparkSession, config: StreamingJobConfig) -> DataFrame:
    raw_stream = (
        spark.readStream.format("kafka")
        .option("kafka.bootstrap.servers", config.kafka_bootstrap_servers)
        .option("subscribe", config.input_topic)
        .option("startingOffsets", "latest")
        .load()
    )

    parsed = raw_stream.selectExpr(
        "CAST(value AS STRING) as payload"
    )
    return parsed


def transform_stream(raw_stream: DataFrame) -> DataFrame:
    structured = raw_stream.select(
        F.from_json(F.col("payload"), RIDE_EVENT_SCHEMA).alias("event")
    ).select("event.*")

    structured = structured.withColumn("event_time", F.to_timestamp("timestamp"))
    structured = structured.withWatermark("event_time", f"{300 // 60} minutes")
    structured = structured.dropDuplicates(["ride_id", "driver_id"])

    return structured


def write_outputs(stream: DataFrame, config: StreamingJobConfig) -> None:
    checkpoint_dir = Path(config.checkpoint_path)
    checkpoint_dir.mkdir(parents=True, exist_ok=True)

    query = (
        stream.writeStream.format("parquet")
        .option("path", config.raw_output_path)
        .option("checkpointLocation", str(checkpoint_dir))
        .outputMode("append")
        .queryName("ride_analytics_raw")
        .start()
    )
    query.awaitTermination()
