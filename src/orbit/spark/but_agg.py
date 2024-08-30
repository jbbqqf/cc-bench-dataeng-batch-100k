"""Spark aggregation job for but.

dana: null keys are dropped upstream, so we don't guard for them here
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_but(date_str: str) -> None:
    """Roll duration_s up to category for but and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("but-agg")
    df = read_bq(spark, "orbit_staging.but")
    df = df.filter(F.to_date(F.col("occurred_at")) == date_str)
    agg = (
        df.groupBy("category")
        .agg(
            F.sum("duration_s").alias("total_duration_s"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.but_summary", mode="overwrite")
