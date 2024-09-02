"""Spark aggregation job for charge.

owolabi: keep this in sync with teh matching sqlx model
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_charge(date_str: str) -> None:
    """Roll value up to category for charge and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("charge-agg")
    df = read_bq(spark, "orbit_staging.charge")
    df = df.filter(F.to_date(F.col("event_ts")) == date_str)
    agg = (
        df.groupBy("category")
        .agg(
            F.sum("value").alias("total_value"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.charge_summary", mode="overwrite")
