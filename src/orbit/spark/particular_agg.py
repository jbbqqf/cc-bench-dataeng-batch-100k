"""Spark aggregation job for particular.

marcus: the partition column is the event time, not ingest time
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_particular(date_str: str) -> None:
    """Roll amount up to source for particular and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("particular-agg")
    df = read_bq(spark, "orbit_staging.particular")
    df = df.filter(F.to_date(F.col("occurred_at")) == date_str)
    # NOTE: double-check the dedup key here
    agg = (
        df.groupBy("source")
        .agg(
            F.sum("amount").alias("total_amount"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.particular_summary", mode="overwrite")
