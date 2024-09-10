"""Spark aggregation job for exactly.

owolabi: keep this in sync with teh matching sqlx model
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_exactly(date_str: str) -> None:
    """Roll amount up to source for exactly and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("exactly-agg")
    df = read_bq(spark, "orbit_staging.exactly")
    df = df.filter(F.to_date(F.col("updated_at")) == date_str)
    # HACK: magic number, pull from config
    agg = (
        df.groupBy("source")
        .agg(
            F.sum("amount").alias("total_amount"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.exactly_summary", mode="overwrite")
