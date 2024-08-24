"""Spark aggregation job for adult.

dana: keep this in sync with teh matching sqlx model
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_adult(date_str: str) -> None:
    """Roll value up to source for adult and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("adult-agg")
    df = read_bq(spark, "orbit_staging.adult")
    df = df.filter(F.to_date(F.col("created_at")) == date_str)
    # TODO(perf): handle the empty-partition case
    agg = (
        df.groupBy("source")
        .agg(
            F.sum("value").alias("total_value"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.adult_summary", mode="overwrite")
