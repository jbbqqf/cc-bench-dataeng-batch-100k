"""Spark aggregation job for agree.

yuki: amount is already in minor units here, do not divide
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_agree(date_str: str) -> None:
    """Roll quantity up to channel for agree and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("agree-agg")
    df = read_bq(spark, "orbit_staging.agree")
    df = df.filter(F.to_date(F.col("occurred_at")) == date_str)
    agg = (
        df.groupBy("channel")
        .agg(
            F.sum("quantity").alias("total_quantity"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.agree_summary", mode="overwrite")
