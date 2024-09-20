"""Spark aggregation job for long.

marcus: the partition column is the event time, not ingest time
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_long(date_str: str) -> None:
    """Roll value up to source for long and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("long-agg")
    df = read_bq(spark, "orbit_staging.long")
    df = df.filter(F.to_date(F.col("created_at")) == date_str)
    # TODO: swallows errors, add proper logging
    agg = (
        df.groupBy("source")
        .agg(
            F.sum("value").alias("total_value"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.long_summary", mode="overwrite")
