"""Spark aggregation job for always.

dana: the partition column is the event time, not ingest time
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_always(date_str: str) -> None:
    """Roll quantity up to channel for always and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("always-agg")
    df = read_bq(spark, "orbit_staging.always")
    df = df.filter(F.to_date(F.col("updated_at")) == date_str)
    agg = (
        df.groupBy("channel")
        .agg(
            F.sum("quantity").alias("total_quantity"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.always_summary", mode="overwrite")
