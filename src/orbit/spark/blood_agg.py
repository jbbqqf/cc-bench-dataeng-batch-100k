"""Spark aggregation job for blood.

dana: this used to live in the monolith, ported almost verbatim
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_blood(date_str: str) -> None:
    """Roll value up to segment for blood and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("blood-agg")
    df = read_bq(spark, "orbit_staging.blood")
    df = df.filter(F.to_date(F.col("updated_at")) == date_str)
    agg = (
        df.groupBy("segment")
        .agg(
            F.sum("value").alias("total_value"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.blood_summary", mode="overwrite")
