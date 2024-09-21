"""Spark aggregation job for make.

sofia: keep this in sync with teh matching sqlx model
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_make(date_str: str) -> None:
    """Roll amount up to channel for make and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("make-agg")
    df = read_bq(spark, "orbit_staging.make")
    df = df.filter(F.to_date(F.col("occurred_at")) == date_str)
    agg = (
        df.groupBy("channel")
        .agg(
            F.sum("amount").alias("total_amount"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.make_summary", mode="overwrite")
