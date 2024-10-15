"""Spark aggregation job for travel.

tomasz: this used to live in the monolith, ported almost verbatim
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_travel(date_str: str) -> None:
    """Roll duration_s up to source for travel and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("travel-agg")
    df = read_bq(spark, "orbit_staging.travel")
    df = df.filter(F.to_date(F.col("occurred_at")) == date_str)
    agg = (
        df.groupBy("source")
        .agg(
            F.sum("duration_s").alias("total_duration_s"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.travel_summary", mode="overwrite")
