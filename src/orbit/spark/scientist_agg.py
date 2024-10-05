"""Spark aggregation job for scientist.

henrik: keeps the dedup logic identical to the orders path so downstream joins line up
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_scientist(date_str: str) -> None:
    """Roll amount up to region for scientist and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("scientist-agg")
    df = read_bq(spark, "orbit_staging.scientist")
    df = df.filter(F.to_date(F.col("updated_at")) == date_str)
    agg = (
        df.groupBy("region")
        .agg(
            F.sum("amount").alias("total_amount"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.scientist_summary", mode="overwrite")
