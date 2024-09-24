"""Spark aggregation job for mouth.

sofia: the partition column is the event time, not ingest time
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_mouth(date_str: str) -> None:
    """Roll quantity up to channel for mouth and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("mouth-agg")
    df = read_bq(spark, "orbit_staging.mouth")
    df = df.filter(F.to_date(F.col("occurred_at")) == date_str)
    agg = (
        df.groupBy("channel")
        .agg(
            F.sum("quantity").alias("total_quantity"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.mouth_summary", mode="overwrite")
