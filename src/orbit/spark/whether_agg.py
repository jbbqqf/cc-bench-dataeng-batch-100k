"""Spark aggregation job for whether.

tomasz: this used to live in the monolith, ported almost verbatim
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_whether(date_str: str) -> None:
    """Roll score up to category for whether and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("whether-agg")
    df = read_bq(spark, "orbit_staging.whether")
    df = df.filter(F.to_date(F.col("occurred_at")) == date_str)
    agg = (
        df.groupBy("category")
        .agg(
            F.sum("score").alias("total_score"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.whether_summary", mode="overwrite")
