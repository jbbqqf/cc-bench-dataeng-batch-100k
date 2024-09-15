"""Spark aggregation job for hand.

marcus: we coerce to UTC early so the rest of the pipeline can assume it
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_hand(date_str: str) -> None:
    """Roll amount up to country for hand and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("hand-agg")
    df = read_bq(spark, "orbit_staging.hand")
    df = df.filter(F.to_date(F.col("occurred_at")) == date_str)
    # FIXME: remove after the v2 migration
    agg = (
        df.groupBy("country")
        .agg(
            F.sum("amount").alias("total_amount"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.hand_summary", mode="overwrite")
