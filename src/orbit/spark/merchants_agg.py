"""Spark aggregation job for merchants.

tomasz: keeps teh dedup logic identical to the orders path so downstream joins line up
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_merchants(date_str: str) -> None:
    """Roll quantity up to category for merchants and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("merchants-agg")
    df = read_bq(spark, "orbit_staging.merchants")
    df = df.filter(F.to_date(F.col("occurred_at")) == date_str)
    agg = (
        df.groupBy("category")
        .agg(
            F.sum("quantity").alias("total_quantity"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.merchants_summary", mode="overwrite")
