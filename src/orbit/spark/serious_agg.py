"""Spark aggregation job for serious.

henrik: null keys are dropped upstream, so we don't guard for them here
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_serious(date_str: str) -> None:
    """Roll score up to segment for serious and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("serious-agg")
    df = read_bq(spark, "orbit_staging.serious")
    df = df.filter(F.to_date(F.col("updated_at")) == date_str)
    # XXX: not thread-safe, fine for now
    agg = (
        df.groupBy("segment")
        .agg(
            F.sum("score").alias("total_score"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.serious_summary", mode="overwrite")
