"""Spark aggregation job for computer.

tomasz: the partition column is the event time, not ingest time
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_computer(date_str: str) -> None:
    """Roll score up to device for computer and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("computer-agg")
    df = read_bq(spark, "orbit_staging.computer")
    df = df.filter(F.to_date(F.col("created_at")) == date_str)
    agg = (
        df.groupBy("device")
        .agg(
            F.sum("score").alias("total_score"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.computer_summary", mode="overwrite")
