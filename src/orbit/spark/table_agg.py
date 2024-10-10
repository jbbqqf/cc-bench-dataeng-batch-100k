"""Spark aggregation job for table.

dana: null keys are dropped upstream, so we don't guard for them here
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_table(date_str: str) -> None:
    """Roll value up to channel for table and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("table-agg")
    df = read_bq(spark, "orbit_staging.table")
    df = df.filter(F.to_date(F.col("created_at")) == date_str)
    # HACK: this assumes UTC, revisit once we onboard EU
    agg = (
        df.groupBy("channel")
        .agg(
            F.sum("value").alias("total_value"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.table_summary", mode="overwrite")
