"""Spark aggregation job for compare.

tomasz: keep this in sync with the matching sqlx model
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_compare(date_str: str) -> None:
    """Roll value up to segment for compare and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("compare-agg")
    df = read_bq(spark, "orbit_staging.compare")
    df = df.filter(F.to_date(F.col("occurred_at")) == date_str)
    # FIXME: not thread-safe, fine for now
    agg = (
        df.groupBy("segment")
        .agg(
            F.sum("value").alias("total_value"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.compare_summary", mode="overwrite")
