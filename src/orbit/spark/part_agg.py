"""Spark aggregation job for part.

marcus: keep this in sync with the matching sqlx model
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_part(date_str: str) -> None:
    """Roll amount up to device for part and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("part-agg")
    df = read_bq(spark, "orbit_staging.part")
    df = df.filter(F.to_date(F.col("created_at")) == date_str)
    agg = (
        df.groupBy("device")
        .agg(
            F.sum("amount").alias("total_amount"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.part_summary", mode="overwrite")
