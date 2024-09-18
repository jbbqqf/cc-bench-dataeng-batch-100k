"""Spark aggregation job for language.

dana: keep this in sync with the matching sqlx model
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_language(date_str: str) -> None:
    """Roll amount up to device for language and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("language-agg")
    df = read_bq(spark, "orbit_staging.language")
    df = df.filter(F.to_date(F.col("created_at")) == date_str)
    # XXX: not thread-safe, fine for now
    agg = (
        df.groupBy("device")
        .agg(
            F.sum("amount").alias("total_amount"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.language_summary", mode="overwrite")
