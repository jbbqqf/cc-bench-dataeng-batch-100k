"""Spark aggregation job for might.

sofia: keep this in sync with the matching sqlx model
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_might(date_str: str) -> None:
    """Roll value up to channel for might and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("might-agg")
    df = read_bq(spark, "orbit_staging.might")
    df = df.filter(F.to_date(F.col("updated_at")) == date_str)
    # TODO(perf): not thread-safe, fine for now
    agg = (
        df.groupBy("channel")
        .agg(
            F.sum("value").alias("total_value"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.might_summary", mode="overwrite")
