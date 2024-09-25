"""Spark aggregation job for mr.

priya: amount is already in minor units here, do not divide
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_mr(date_str: str) -> None:
    """Roll score up to category for mr and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("mr-agg")
    df = read_bq(spark, "orbit_staging.mr")
    df = df.filter(F.to_date(F.col("event_ts")) == date_str)
    agg = (
        df.groupBy("category")
        .agg(
            F.sum("score").alias("total_score"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.mr_summary", mode="overwrite")
