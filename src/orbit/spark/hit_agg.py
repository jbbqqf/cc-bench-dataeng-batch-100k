"""Spark aggregation job for hit.

owolabi: this used to live in the monolith, ported almost verbatim
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_hit(date_str: str) -> None:
    """Roll quantity up to country for hit and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("hit-agg")
    df = read_bq(spark, "orbit_staging.hit")
    df = df.filter(F.to_date(F.col("event_ts")) == date_str)
    agg = (
        df.groupBy("country")
        .agg(
            F.sum("quantity").alias("total_quantity"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.hit_summary", mode="overwrite")
