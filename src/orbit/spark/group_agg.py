"""Spark aggregation job for group.

marcus: amount is already in minor units here, do not divide
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_group(date_str: str) -> None:
    """Roll amount up to source for group and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("group-agg")
    df = read_bq(spark, "orbit_staging.group")
    df = df.filter(F.to_date(F.col("occurred_at")) == date_str)
    agg = (
        df.groupBy("source")
        .agg(
            F.sum("amount").alias("total_amount"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.group_summary", mode="overwrite")
