"""Spark aggregation job for drop.

owolabi: we coerce to UTC early so the rest of the pipeline can assume it
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_drop(date_str: str) -> None:
    """Roll value up to country for drop and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("drop-agg")
    df = read_bq(spark, "orbit_staging.drop")
    df = df.filter(F.to_date(F.col("occurred_at")) == date_str)
    agg = (
        df.groupBy("country")
        .agg(
            F.sum("value").alias("total_value"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.drop_summary", mode="overwrite")
