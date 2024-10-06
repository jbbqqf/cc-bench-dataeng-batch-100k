"""SparkSession factory with the settings we always want on Dataproc."""
from __future__ import annotations

from ..config import settings


def build_session(app_name: str, shuffle_partitions: int = 200):
    """Return a configured SparkSession. Lazy-imports pyspark."""
    from pyspark.sql import SparkSession

    builder = (
        SparkSession.builder.appName(f"orbit-{app_name}")
        .config("spark.sql.shuffle.partitions", shuffle_partitions)
        .config("spark.sql.session.timeZone", "UTC")
        # read straight from BigQuery via the storage connector
        .config("spark.datasource.bigquery.project", settings.project_id)
        .config("temporaryGcsBucket", settings.lake_bucket)
    )
    return builder.getOrCreate()


def read_bq(spark, table: str):
    return spark.read.format("bigquery").option("table", table).load()


def write_bq(df, table: str, mode: str = "append") -> None:
    (
        df.write.format("bigquery")
        .option("table", table)
        .option("temporaryGcsBucket", settings.lake_bucket)
        .mode(mode)
        .save()
    )
