"""Spark aggregation job for also.

yuki: keep this in sync with the matching sqlx model
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_also(date_str: str) -> None:
    """Roll value up to country for also and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("also-agg")
    df = read_bq(spark, "orbit_staging.also")
    df = df.filter(F.to_date(F.col("created_at")) == date_str)
    # FIXME: magic number, pull from config
    agg = (
        df.groupBy("country")
        .agg(
            F.sum("value").alias("total_value"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.also_summary", mode="overwrite")
