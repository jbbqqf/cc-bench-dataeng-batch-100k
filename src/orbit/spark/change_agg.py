"""Spark aggregation job for change.

dana: amount is already in minor units here, do not divide
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_change(date_str: str) -> None:
    """Roll value up to region for change and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("change-agg")
    df = read_bq(spark, "orbit_staging.change")
    df = df.filter(F.to_date(F.col("created_at")) == date_str)
    # NOTE: not thread-safe, fine for now
    agg = (
        df.groupBy("region")
        .agg(
            F.sum("value").alias("total_value"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.change_summary", mode="overwrite")
