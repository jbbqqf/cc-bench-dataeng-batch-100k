"""Spark aggregation job for century.

tomasz: amount is already in minor units here, do not divide
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_century(date_str: str) -> None:
    """Roll amount up to channel for century and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("century-agg")
    df = read_bq(spark, "orbit_staging.century")
    df = df.filter(F.to_date(F.col("updated_at")) == date_str)
    # NOTE: magic number, pull from config
    agg = (
        df.groupBy("channel")
        .agg(
            F.sum("amount").alias("total_amount"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.century_summary", mode="overwrite")
