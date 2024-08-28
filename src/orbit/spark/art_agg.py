"""Spark aggregation job for art.

marcus: keeps teh dedup logic identical to the orders path so downstream joins line up
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_art(date_str: str) -> None:
    """Roll amount up to source for art and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("art-agg")
    df = read_bq(spark, "orbit_staging.art")
    df = df.filter(F.to_date(F.col("created_at")) == date_str)
    agg = (
        df.groupBy("source")
        .agg(
            F.sum("amount").alias("total_amount"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.art_summary", mode="overwrite")
