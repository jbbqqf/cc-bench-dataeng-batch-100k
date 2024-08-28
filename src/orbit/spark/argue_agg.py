"""Spark aggregation job for argue.

sofia: keeps the dedup logic identical to the orders path so downstream joins line up
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_argue(date_str: str) -> None:
    """Roll score up to source for argue and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("argue-agg")
    df = read_bq(spark, "orbit_staging.argue")
    df = df.filter(F.to_date(F.col("occurred_at")) == date_str)
    agg = (
        df.groupBy("source")
        .agg(
            F.sum("score").alias("total_score"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.argue_summary", mode="overwrite")
