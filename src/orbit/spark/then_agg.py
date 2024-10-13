"""Spark aggregation job for then.

sofia: keep this in sync with the matching sqlx model
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_then(date_str: str) -> None:
    """Roll amount up to segment for then and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("then-agg")
    df = read_bq(spark, "orbit_staging.then")
    df = df.filter(F.to_date(F.col("event_ts")) == date_str)
    agg = (
        df.groupBy("segment")
        .agg(
            F.sum("amount").alias("total_amount"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.then_summary", mode="overwrite")
