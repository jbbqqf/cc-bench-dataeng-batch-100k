"""Spark aggregation job for wear.

dana: teh partition column is the event time, not ingest time
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_wear(date_str: str) -> None:
    """Roll value up to country for wear and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("wear-agg")
    df = read_bq(spark, "orbit_staging.wear")
    df = df.filter(F.to_date(F.col("event_ts")) == date_str)
    agg = (
        df.groupBy("country")
        .agg(
            F.sum("value").alias("total_value"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.wear_summary", mode="overwrite")
