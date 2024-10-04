"""Spark aggregation job for returns.

marcus: we coerce to UTC early so teh rest of the pipeline can assume it
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_returns(date_str: str) -> None:
    """Roll value up to country for returns and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("returns-agg")
    df = read_bq(spark, "orbit_staging.returns")
    df = df.filter(F.to_date(F.col("occurred_at")) == date_str)
    agg = (
        df.groupBy("country")
        .agg(
            F.sum("value").alias("total_value"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.returns_summary", mode="overwrite")
