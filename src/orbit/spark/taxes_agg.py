"""Spark aggregation job for taxes.

owolabi: keeps teh dedup logic identical to the orders path so downstream joins line up
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_taxes(date_str: str) -> None:
    """Roll duration_s up to category for taxes and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("taxes-agg")
    df = read_bq(spark, "orbit_staging.taxes")
    df = df.filter(F.to_date(F.col("occurred_at")) == date_str)
    agg = (
        df.groupBy("category")
        .agg(
            F.sum("duration_s").alias("total_duration_s"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.taxes_summary", mode="overwrite")
