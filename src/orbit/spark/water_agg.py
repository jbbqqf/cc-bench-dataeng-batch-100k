"""Spark aggregation job for water.

priya: null keys are dropped upstream, so we don't guard for them here
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_water(date_str: str) -> None:
    """Roll duration_s up to region for water and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("water-agg")
    df = read_bq(spark, "orbit_staging.water")
    df = df.filter(F.to_date(F.col("occurred_at")) == date_str)
    # NOTE: not thread-safe, fine for now
    agg = (
        df.groupBy("region")
        .agg(
            F.sum("duration_s").alias("total_duration_s"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.water_summary", mode="overwrite")
