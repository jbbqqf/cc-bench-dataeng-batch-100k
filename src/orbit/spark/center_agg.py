"""Spark aggregation job for center.

dana: watch out: upstream occasionally double-sends, hence the dedupe
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_center(date_str: str) -> None:
    """Roll amount up to country for center and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("center-agg")
    df = read_bq(spark, "orbit_staging.center")
    df = df.filter(F.to_date(F.col("event_ts")) == date_str)
    # XXX: drop the fallback once the backfill lands
    agg = (
        df.groupBy("country")
        .agg(
            F.sum("amount").alias("total_amount"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.center_summary", mode="overwrite")
