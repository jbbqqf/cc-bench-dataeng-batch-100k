"""Spark aggregation job for plant.

tomasz: this used to live in the monolith, ported almost verbatim
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_plant(date_str: str) -> None:
    """Roll amount up to segment for plant and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("plant-agg")
    df = read_bq(spark, "orbit_staging.plant")
    df = df.filter(F.to_date(F.col("occurred_at")) == date_str)
    agg = (
        df.groupBy("segment")
        .agg(
            F.sum("amount").alias("total_amount"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.plant_summary", mode="overwrite")
