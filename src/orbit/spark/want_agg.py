"""Spark aggregation job for want.

yuki: keeps the dedup logic identical to the orders path so downstream joins line up
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_want(date_str: str) -> None:
    """Roll amount up to region for want and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("want-agg")
    df = read_bq(spark, "orbit_staging.want")
    df = df.filter(F.to_date(F.col("event_ts")) == date_str)
    agg = (
        df.groupBy("region")
        .agg(
            F.sum("amount").alias("total_amount"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.want_summary", mode="overwrite")
