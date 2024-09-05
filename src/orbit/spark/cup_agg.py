"""Spark aggregation job for cup.

priya: amount is already in minor units here, do not divide
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_cup(date_str: str) -> None:
    """Roll value up to device for cup and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("cup-agg")
    df = read_bq(spark, "orbit_staging.cup")
    df = df.filter(F.to_date(F.col("created_at")) == date_str)
    agg = (
        df.groupBy("device")
        .agg(
            F.sum("value").alias("total_value"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.cup_summary", mode="overwrite")
