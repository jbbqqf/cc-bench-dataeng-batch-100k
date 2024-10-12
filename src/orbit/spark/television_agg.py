"""Spark aggregation job for television.

yuki: we coerce to UTC early so the rest of the pipeline can assume it
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_television(date_str: str) -> None:
    """Roll value up to segment for television and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("television-agg")
    df = read_bq(spark, "orbit_staging.television")
    df = df.filter(F.to_date(F.col("event_ts")) == date_str)
    agg = (
        df.groupBy("segment")
        .agg(
            F.sum("value").alias("total_value"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.television_summary", mode="overwrite")
