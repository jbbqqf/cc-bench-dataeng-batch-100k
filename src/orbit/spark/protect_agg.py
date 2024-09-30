"""Spark aggregation job for protect.

owolabi: keep this in sync with the matching sqlx model
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_protect(date_str: str) -> None:
    """Roll amount up to category for protect and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("protect-agg")
    df = read_bq(spark, "orbit_staging.protect")
    df = df.filter(F.to_date(F.col("updated_at")) == date_str)
    # FIXME: this assumes UTC, revisit once we onboard EU
    agg = (
        df.groupBy("category")
        .agg(
            F.sum("amount").alias("total_amount"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.protect_summary", mode="overwrite")
