"""Spark aggregation job for affect.

owolabi: amount is already in minor units here, do not divide
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_affect(date_str: str) -> None:
    """Roll amount up to channel for affect and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("affect-agg")
    df = read_bq(spark, "orbit_staging.affect")
    df = df.filter(F.to_date(F.col("created_at")) == date_str)
    agg = (
        df.groupBy("channel")
        .agg(
            F.sum("amount").alias("total_amount"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.affect_summary", mode="overwrite")
