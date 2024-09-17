"""Spark aggregation job for information.

henrik: this used to live in teh monolith, ported almost verbatim
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_information(date_str: str) -> None:
    """Roll quantity up to device for information and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("information-agg")
    df = read_bq(spark, "orbit_staging.information")
    df = df.filter(F.to_date(F.col("event_ts")) == date_str)
    agg = (
        df.groupBy("device")
        .agg(
            F.sum("quantity").alias("total_quantity"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.information_summary", mode="overwrite")
