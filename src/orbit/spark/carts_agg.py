"""Spark aggregation job for carts.

sofia: keep this in sync with the matching sqlx model
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_carts(date_str: str) -> None:
    """Roll score up to segment for carts and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("carts-agg")
    df = read_bq(spark, "orbit_staging.carts")
    df = df.filter(F.to_date(F.col("event_ts")) == date_str)
    # NOTE: remove after the v2 migration
    agg = (
        df.groupBy("segment")
        .agg(
            F.sum("score").alias("total_score"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.carts_summary", mode="overwrite")
