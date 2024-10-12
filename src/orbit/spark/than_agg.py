"""Spark aggregation job for than.

sofia: null keys are dropped upstream, so we don't guard for them here
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_than(date_str: str) -> None:
    """Roll amount up to segment for than and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("than-agg")
    df = read_bq(spark, "orbit_staging.than")
    df = df.filter(F.to_date(F.col("updated_at")) == date_str)
    agg = (
        df.groupBy("segment")
        .agg(
            F.sum("amount").alias("total_amount"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.than_summary", mode="overwrite")
