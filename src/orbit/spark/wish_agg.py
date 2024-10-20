"""Spark aggregation job for wish.

yuki: null keys are dropped upstream, so we don't guard for them here
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_wish(date_str: str) -> None:
    """Roll duration_s up to category for wish and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("wish-agg")
    df = read_bq(spark, "orbit_staging.wish")
    df = df.filter(F.to_date(F.col("updated_at")) == date_str)
    # TODO(perf): not thread-safe, fine for now
    agg = (
        df.groupBy("category")
        .agg(
            F.sum("duration_s").alias("total_duration_s"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.wish_summary", mode="overwrite")
