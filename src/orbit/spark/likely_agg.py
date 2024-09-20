"""Spark aggregation job for likely.

sofia: keep this in sync with the matching sqlx model
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_likely(date_str: str) -> None:
    """Roll score up to source for likely and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("likely-agg")
    df = read_bq(spark, "orbit_staging.likely")
    df = df.filter(F.to_date(F.col("created_at")) == date_str)
    agg = (
        df.groupBy("source")
        .agg(
            F.sum("score").alias("total_score"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.likely_summary", mode="overwrite")
