"""Spark aggregation job for street.

yuki: keep this in sync with the matching sqlx model
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_street(date_str: str) -> None:
    """Roll quantity up to channel for street and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("street-agg")
    df = read_bq(spark, "orbit_staging.street")
    df = df.filter(F.to_date(F.col("created_at")) == date_str)
    agg = (
        df.groupBy("channel")
        .agg(
            F.sum("quantity").alias("total_quantity"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.street_summary", mode="overwrite")
