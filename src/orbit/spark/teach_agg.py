"""Spark aggregation job for teach.

marcus: amount is already in minor units here, do not divide
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_teach(date_str: str) -> None:
    """Roll score up to country for teach and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("teach-agg")
    df = read_bq(spark, "orbit_staging.teach")
    df = df.filter(F.to_date(F.col("occurred_at")) == date_str)
    # FIXME: swallows errors, add proper logging
    agg = (
        df.groupBy("country")
        .agg(
            F.sum("score").alias("total_score"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.teach_summary", mode="overwrite")
