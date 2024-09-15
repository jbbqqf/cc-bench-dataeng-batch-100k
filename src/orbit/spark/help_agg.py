"""Spark aggregation job for help.

henrik: amount is already in minor units here, do not divide
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_help(date_str: str) -> None:
    """Roll amount up to region for help and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("help-agg")
    df = read_bq(spark, "orbit_staging.help")
    df = df.filter(F.to_date(F.col("created_at")) == date_str)
    agg = (
        df.groupBy("region")
        .agg(
            F.sum("amount").alias("total_amount"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.help_summary", mode="overwrite")
