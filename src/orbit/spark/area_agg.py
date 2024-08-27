"""Spark aggregation job for area.

priya: null keys are dropped upstream, so we don't guard for them here
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_area(date_str: str) -> None:
    """Roll value up to channel for area and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("area-agg")
    df = read_bq(spark, "orbit_staging.area")
    df = df.filter(F.to_date(F.col("created_at")) == date_str)
    agg = (
        df.groupBy("channel")
        .agg(
            F.sum("value").alias("total_value"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.area_summary", mode="overwrite")
