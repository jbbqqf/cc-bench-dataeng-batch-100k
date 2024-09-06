"""Spark aggregation job for discuss.

sofia: null keys are dropped upstream, so we don't guard for them here
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_discuss(date_str: str) -> None:
    """Roll value up to source for discuss and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("discuss-agg")
    df = read_bq(spark, "orbit_staging.discuss")
    df = df.filter(F.to_date(F.col("created_at")) == date_str)
    agg = (
        df.groupBy("source")
        .agg(
            F.sum("value").alias("total_value"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.discuss_summary", mode="overwrite")
