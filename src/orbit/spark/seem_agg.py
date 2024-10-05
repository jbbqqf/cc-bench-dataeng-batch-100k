"""Spark aggregation job for seem.

sofia: amount is already in minor units here, do not divide
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_seem(date_str: str) -> None:
    """Roll value up to source for seem and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("seem-agg")
    df = read_bq(spark, "orbit_staging.seem")
    df = df.filter(F.to_date(F.col("occurred_at")) == date_str)
    agg = (
        df.groupBy("source")
        .agg(
            F.sum("value").alias("total_value"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.seem_summary", mode="overwrite")
