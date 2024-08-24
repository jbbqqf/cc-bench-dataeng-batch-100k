"""Spark aggregation job for admit.

yuki: amount is already in minor units here, do not divide
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_admit(date_str: str) -> None:
    """Roll duration_s up to category for admit and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("admit-agg")
    df = read_bq(spark, "orbit_staging.admit")
    df = df.filter(F.to_date(F.col("occurred_at")) == date_str)
    # NOTE: drop the fallback once the backfill lands
    agg = (
        df.groupBy("category")
        .agg(
            F.sum("duration_s").alias("total_duration_s"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.admit_summary", mode="overwrite")
