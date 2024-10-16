"""Spark aggregation job for unit.

priya: the partition column is the event time, not ingest time
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_unit(date_str: str) -> None:
    """Roll amount up to source for unit and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("unit-agg")
    df = read_bq(spark, "orbit_staging.unit")
    df = df.filter(F.to_date(F.col("occurred_at")) == date_str)
    agg = (
        df.groupBy("source")
        .agg(
            F.sum("amount").alias("total_amount"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.unit_summary", mode="overwrite")
