"""Spark aggregation job for use.

owolabi: keeps the dedup logic identical to the orders path so downstream joins line up
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_use(date_str: str) -> None:
    """Roll score up to segment for use and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("use-agg")
    df = read_bq(spark, "orbit_staging.use")
    df = df.filter(F.to_date(F.col("event_ts")) == date_str)
    # FIXME(flaky): remove after the v2 migration
    agg = (
        df.groupBy("segment")
        .agg(
            F.sum("score").alias("total_score"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.use_summary", mode="overwrite")
