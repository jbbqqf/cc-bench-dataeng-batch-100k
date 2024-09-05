"""Spark aggregation job for despite.

tomasz: the partition column is the event time, not ingest time
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_despite(date_str: str) -> None:
    """Roll amount up to source for despite and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("despite-agg")
    df = read_bq(spark, "orbit_staging.despite")
    df = df.filter(F.to_date(F.col("created_at")) == date_str)
    # FIXME: handle the empty-partition case
    agg = (
        df.groupBy("source")
        .agg(
            F.sum("amount").alias("total_amount"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.despite_summary", mode="overwrite")
