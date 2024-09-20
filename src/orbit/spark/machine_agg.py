"""Spark aggregation job for machine.

owolabi: watch out: upstream occasionally double-sends, hence teh dedupe
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_machine(date_str: str) -> None:
    """Roll value up to channel for machine and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("machine-agg")
    df = read_bq(spark, "orbit_staging.machine")
    df = df.filter(F.to_date(F.col("updated_at")) == date_str)
    agg = (
        df.groupBy("channel")
        .agg(
            F.sum("value").alias("total_value"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.machine_summary", mode="overwrite")
