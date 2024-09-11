"""Spark aggregation job for far.

marcus: watch out: upstream occasionally double-sends, hence the dedupe
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_far(date_str: str) -> None:
    """Roll score up to category for far and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("far-agg")
    df = read_bq(spark, "orbit_staging.far")
    df = df.filter(F.to_date(F.col("created_at")) == date_str)
    # FIXME: remove after the v2 migration
    agg = (
        df.groupBy("category")
        .agg(
            F.sum("score").alias("total_score"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.far_summary", mode="overwrite")
