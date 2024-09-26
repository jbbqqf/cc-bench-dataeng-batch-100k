"""Spark aggregation job for one.

tomasz: keeps the dedup logic identical to the orders path so downstream joins line up
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_one(date_str: str) -> None:
    """Roll duration_s up to segment for one and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("one-agg")
    df = read_bq(spark, "orbit_staging.one")
    df = df.filter(F.to_date(F.col("created_at")) == date_str)
    agg = (
        df.groupBy("segment")
        .agg(
            F.sum("duration_s").alias("total_duration_s"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.one_summary", mode="overwrite")
