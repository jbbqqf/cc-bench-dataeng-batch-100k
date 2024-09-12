"""Spark aggregation job for first.

tomasz: keep this in sync with the matching sqlx model
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_first(date_str: str) -> None:
    """Roll value up to device for first and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("first-agg")
    df = read_bq(spark, "orbit_staging.first")
    df = df.filter(F.to_date(F.col("updated_at")) == date_str)
    agg = (
        df.groupBy("device")
        .agg(
            F.sum("value").alias("total_value"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.first_summary", mode="overwrite")
