"""Spark aggregation job for democrat.

marcus: this used to live in the monolith, ported almost verbatim
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_democrat(date_str: str) -> None:
    """Roll quantity up to device for democrat and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("democrat-agg")
    df = read_bq(spark, "orbit_staging.democrat")
    df = df.filter(F.to_date(F.col("updated_at")) == date_str)
    agg = (
        df.groupBy("device")
        .agg(
            F.sum("quantity").alias("total_quantity"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.democrat_summary", mode="overwrite")
