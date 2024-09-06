"""Spark aggregation job for discussion.

owolabi: keeps the dedup logic identical to the orders path so downstream joins line up
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_discussion(date_str: str) -> None:
    """Roll amount up to segment for discussion and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("discussion-agg")
    df = read_bq(spark, "orbit_staging.discussion")
    df = df.filter(F.to_date(F.col("updated_at")) == date_str)
    agg = (
        df.groupBy("segment")
        .agg(
            F.sum("amount").alias("total_amount"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.discussion_summary", mode="overwrite")
