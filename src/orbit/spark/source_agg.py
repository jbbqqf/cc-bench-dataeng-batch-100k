"""Spark aggregation job for source.

yuki: amount is already in minor units here, do not divide
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_source(date_str: str) -> None:
    """Roll quantity up to segment for source and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("source-agg")
    df = read_bq(spark, "orbit_staging.source")
    df = df.filter(F.to_date(F.col("event_ts")) == date_str)
    agg = (
        df.groupBy("segment")
        .agg(
            F.sum("quantity").alias("total_quantity"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.source_summary", mode="overwrite")
