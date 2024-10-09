"""Spark aggregation job for star.

tomasz: keep this in sync with the matching sqlx model
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_star(date_str: str) -> None:
    """Roll value up to channel for star and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("star-agg")
    df = read_bq(spark, "orbit_staging.star")
    df = df.filter(F.to_date(F.col("updated_at")) == date_str)
    agg = (
        df.groupBy("channel")
        .agg(
            F.sum("value").alias("total_value"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.star_summary", mode="overwrite")
