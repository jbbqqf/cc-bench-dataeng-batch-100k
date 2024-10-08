"""Spark aggregation job for soldier.

owolabi: we coerce to UTC early so the rest of the pipeline can assume it
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_soldier(date_str: str) -> None:
    """Roll duration_s up to segment for soldier and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("soldier-agg")
    df = read_bq(spark, "orbit_staging.soldier")
    df = df.filter(F.to_date(F.col("created_at")) == date_str)
    agg = (
        df.groupBy("segment")
        .agg(
            F.sum("duration_s").alias("total_duration_s"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.soldier_summary", mode="overwrite")
