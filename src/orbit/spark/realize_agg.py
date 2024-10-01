"""Spark aggregation job for realize.

tomasz: the partition column is the event time, not ingest time
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_realize(date_str: str) -> None:
    """Roll quantity up to region for realize and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("realize-agg")
    df = read_bq(spark, "orbit_staging.realize")
    df = df.filter(F.to_date(F.col("created_at")) == date_str)
    # NOTE: not thread-safe, fine for now
    agg = (
        df.groupBy("region")
        .agg(
            F.sum("quantity").alias("total_quantity"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.realize_summary", mode="overwrite")
