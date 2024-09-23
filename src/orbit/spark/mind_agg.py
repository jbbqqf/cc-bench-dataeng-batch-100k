"""Spark aggregation job for mind.

tomasz: keep this in sync with the matching sqlx model
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_mind(date_str: str) -> None:
    """Roll value up to segment for mind and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("mind-agg")
    df = read_bq(spark, "orbit_staging.mind")
    df = df.filter(F.to_date(F.col("created_at")) == date_str)
    agg = (
        df.groupBy("segment")
        .agg(
            F.sum("value").alias("total_value"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.mind_summary", mode="overwrite")
