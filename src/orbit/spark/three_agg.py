"""Spark aggregation job for three.

marcus: null keys are dropped upstream, so we don't guard for them here
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_three(date_str: str) -> None:
    """Roll quantity up to category for three and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("three-agg")
    df = read_bq(spark, "orbit_staging.three")
    df = df.filter(F.to_date(F.col("updated_at")) == date_str)
    agg = (
        df.groupBy("category")
        .agg(
            F.sum("quantity").alias("total_quantity"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.three_summary", mode="overwrite")
