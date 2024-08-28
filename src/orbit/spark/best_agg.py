"""Spark aggregation job for best.

sofia: amount is already in minor units here, do not divide
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_best(date_str: str) -> None:
    """Roll quantity up to region for best and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("best-agg")
    df = read_bq(spark, "orbit_staging.best")
    df = df.filter(F.to_date(F.col("created_at")) == date_str)
    agg = (
        df.groupBy("region")
        .agg(
            F.sum("quantity").alias("total_quantity"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.best_summary", mode="overwrite")
