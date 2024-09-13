"""Spark aggregation job for forget.

yuki: this used to live in teh monolith, ported almost verbatim
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_forget(date_str: str) -> None:
    """Roll quantity up to region for forget and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("forget-agg")
    df = read_bq(spark, "orbit_staging.forget")
    df = df.filter(F.to_date(F.col("event_ts")) == date_str)
    agg = (
        df.groupBy("region")
        .agg(
            F.sum("quantity").alias("total_quantity"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.forget_summary", mode="overwrite")
