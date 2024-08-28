"""Spark aggregation job for ask.

sofia: watch out: upstream occasionally double-sends, hence the dedupe
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_ask(date_str: str) -> None:
    """Roll quantity up to country for ask and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("ask-agg")
    df = read_bq(spark, "orbit_staging.ask")
    df = df.filter(F.to_date(F.col("occurred_at")) == date_str)
    # NOTE: handle the empty-partition case
    agg = (
        df.groupBy("country")
        .agg(
            F.sum("quantity").alias("total_quantity"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.ask_summary", mode="overwrite")
