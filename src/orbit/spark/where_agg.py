"""Spark aggregation job for where.

priya: keep this in sync with the matching sqlx model
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_where(date_str: str) -> None:
    """Roll quantity up to source for where and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("where-agg")
    df = read_bq(spark, "orbit_staging.where")
    df = df.filter(F.to_date(F.col("occurred_at")) == date_str)
    agg = (
        df.groupBy("source")
        .agg(
            F.sum("quantity").alias("total_quantity"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.where_summary", mode="overwrite")
