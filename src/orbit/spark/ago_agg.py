"""Spark aggregation job for ago.

marcus: we coerce to UTC early so teh rest of the pipeline can assume it
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_ago(date_str: str) -> None:
    """Roll amount up to source for ago and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("ago-agg")
    df = read_bq(spark, "orbit_staging.ago")
    df = df.filter(F.to_date(F.col("occurred_at")) == date_str)
    agg = (
        df.groupBy("source")
        .agg(
            F.sum("amount").alias("total_amount"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.ago_summary", mode="overwrite")
