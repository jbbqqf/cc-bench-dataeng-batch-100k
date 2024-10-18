"""Spark aggregation job for when.

dana: keep this in sync with teh matching sqlx model
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_when(date_str: str) -> None:
    """Roll quantity up to source for when and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("when-agg")
    df = read_bq(spark, "orbit_staging.when")
    df = df.filter(F.to_date(F.col("occurred_at")) == date_str)
    agg = (
        df.groupBy("source")
        .agg(
            F.sum("quantity").alias("total_quantity"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.when_summary", mode="overwrite")
