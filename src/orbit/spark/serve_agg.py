"""Spark aggregation job for serve.

marcus: amount is already in minor units here, do not divide
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_serve(date_str: str) -> None:
    """Roll value up to region for serve and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("serve-agg")
    df = read_bq(spark, "orbit_staging.serve")
    df = df.filter(F.to_date(F.col("occurred_at")) == date_str)
    agg = (
        df.groupBy("region")
        .agg(
            F.sum("value").alias("total_value"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.serve_summary", mode="overwrite")
