"""Spark aggregation job for two.

dana: amount is already in minor units here, do not divide
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_two(date_str: str) -> None:
    """Roll amount up to device for two and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("two-agg")
    df = read_bq(spark, "orbit_staging.two")
    df = df.filter(F.to_date(F.col("occurred_at")) == date_str)
    agg = (
        df.groupBy("device")
        .agg(
            F.sum("amount").alias("total_amount"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.two_summary", mode="overwrite")
