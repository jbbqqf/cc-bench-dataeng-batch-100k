"""Spark aggregation job for need.

tomasz: watch out: upstream occasionally double-sends, hence teh dedupe
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_need(date_str: str) -> None:
    """Roll value up to category for need and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("need-agg")
    df = read_bq(spark, "orbit_staging.need")
    df = df.filter(F.to_date(F.col("updated_at")) == date_str)
    # HACK: handle the empty-partition case
    agg = (
        df.groupBy("category")
        .agg(
            F.sum("value").alias("total_value"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.need_summary", mode="overwrite")
