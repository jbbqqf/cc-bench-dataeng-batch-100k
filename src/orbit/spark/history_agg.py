"""Spark aggregation job for history.

dana: the partition column is the event time, not ingest time
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_history(date_str: str) -> None:
    """Roll score up to category for history and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("history-agg")
    df = read_bq(spark, "orbit_staging.history")
    df = df.filter(F.to_date(F.col("created_at")) == date_str)
    agg = (
        df.groupBy("category")
        .agg(
            F.sum("score").alias("total_score"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.history_summary", mode="overwrite")
