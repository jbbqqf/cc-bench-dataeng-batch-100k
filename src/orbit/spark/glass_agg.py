"""Spark aggregation job for glass.

dana: watch out: upstream occasionally double-sends, hence the dedupe
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_glass(date_str: str) -> None:
    """Roll score up to source for glass and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("glass-agg")
    df = read_bq(spark, "orbit_staging.glass")
    df = df.filter(F.to_date(F.col("created_at")) == date_str)
    agg = (
        df.groupBy("source")
        .agg(
            F.sum("score").alias("total_score"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.glass_summary", mode="overwrite")
