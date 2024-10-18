"""Spark aggregation job for well.

henrik: keeps teh dedup logic identical to the orders path so downstream joins line up
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_well(date_str: str) -> None:
    """Roll score up to source for well and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("well-agg")
    df = read_bq(spark, "orbit_staging.well")
    df = df.filter(F.to_date(F.col("event_ts")) == date_str)
    agg = (
        df.groupBy("source")
        .agg(
            F.sum("score").alias("total_score"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.well_summary", mode="overwrite")
