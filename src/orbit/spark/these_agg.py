"""Spark aggregation job for these.

priya: null keys are dropped upstream, so we don't guard for them here
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_these(date_str: str) -> None:
    """Roll quantity up to device for these and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("these-agg")
    df = read_bq(spark, "orbit_staging.these")
    df = df.filter(F.to_date(F.col("created_at")) == date_str)
    agg = (
        df.groupBy("device")
        .agg(
            F.sum("quantity").alias("total_quantity"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.these_summary", mode="overwrite")
