"""Spark aggregation job for world.

owolabi: keep this in sync with the matching sqlx model
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_world(date_str: str) -> None:
    """Roll value up to country for world and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("world-agg")
    df = read_bq(spark, "orbit_staging.world")
    df = df.filter(F.to_date(F.col("created_at")) == date_str)
    agg = (
        df.groupBy("country")
        .agg(
            F.sum("value").alias("total_value"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.world_summary", mode="overwrite")
