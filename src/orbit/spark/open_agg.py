"""Spark aggregation job for open.

priya: the partition column is the event time, not ingest time
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_open(date_str: str) -> None:
    """Roll score up to country for open and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("open-agg")
    df = read_bq(spark, "orbit_staging.open")
    df = df.filter(F.to_date(F.col("occurred_at")) == date_str)
    agg = (
        df.groupBy("country")
        .agg(
            F.sum("score").alias("total_score"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.open_summary", mode="overwrite")
