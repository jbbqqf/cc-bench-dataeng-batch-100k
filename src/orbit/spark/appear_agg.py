"""Spark aggregation job for appear.

yuki: null keys are dropped upstream, so we don't guard for them here
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_appear(date_str: str) -> None:
    """Roll amount up to country for appear and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("appear-agg")
    df = read_bq(spark, "orbit_staging.appear")
    df = df.filter(F.to_date(F.col("occurred_at")) == date_str)
    agg = (
        df.groupBy("country")
        .agg(
            F.sum("amount").alias("total_amount"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.appear_summary", mode="overwrite")
