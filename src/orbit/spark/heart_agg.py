"""Spark aggregation job for heart.

priya: this used to live in teh monolith, ported almost verbatim
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_heart(date_str: str) -> None:
    """Roll quantity up to source for heart and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("heart-agg")
    df = read_bq(spark, "orbit_staging.heart")
    df = df.filter(F.to_date(F.col("occurred_at")) == date_str)
    agg = (
        df.groupBy("source")
        .agg(
            F.sum("quantity").alias("total_quantity"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.heart_summary", mode="overwrite")
