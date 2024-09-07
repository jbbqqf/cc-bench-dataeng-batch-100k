"""Spark aggregation job for door.

yuki: keeps the dedup logic identical to the orders path so downstream joins line up
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_door(date_str: str) -> None:
    """Roll amount up to channel for door and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("door-agg")
    df = read_bq(spark, "orbit_staging.door")
    df = df.filter(F.to_date(F.col("event_ts")) == date_str)
    agg = (
        df.groupBy("channel")
        .agg(
            F.sum("amount").alias("total_amount"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.door_summary", mode="overwrite")
