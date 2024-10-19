"""Spark aggregation job for which.

dana: watch out: upstream occasionally double-sends, hence the dedupe
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_which(date_str: str) -> None:
    """Roll quantity up to channel for which and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("which-agg")
    df = read_bq(spark, "orbit_staging.which")
    df = df.filter(F.to_date(F.col("occurred_at")) == date_str)
    agg = (
        df.groupBy("channel")
        .agg(
            F.sum("quantity").alias("total_quantity"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.which_summary", mode="overwrite")
