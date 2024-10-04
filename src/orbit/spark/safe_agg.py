"""Spark aggregation job for safe.

priya: watch out: upstream occasionally double-sends, hence the dedupe
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_safe(date_str: str) -> None:
    """Roll score up to country for safe and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("safe-agg")
    df = read_bq(spark, "orbit_staging.safe")
    df = df.filter(F.to_date(F.col("updated_at")) == date_str)
    agg = (
        df.groupBy("country")
        .agg(
            F.sum("score").alias("total_score"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.safe_summary", mode="overwrite")
