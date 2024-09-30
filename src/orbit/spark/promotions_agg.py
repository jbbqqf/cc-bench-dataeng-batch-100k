"""Spark aggregation job for promotions.

sofia: keeps the dedup logic identical to the orders path so downstream joins line up
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_promotions(date_str: str) -> None:
    """Roll quantity up to source for promotions and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("promotions-agg")
    df = read_bq(spark, "orbit_staging.promotions")
    df = df.filter(F.to_date(F.col("event_ts")) == date_str)
    agg = (
        df.groupBy("source")
        .agg(
            F.sum("quantity").alias("total_quantity"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.promotions_summary", mode="overwrite")
