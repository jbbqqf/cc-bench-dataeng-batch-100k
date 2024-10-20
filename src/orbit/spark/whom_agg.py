"""Spark aggregation job for whom.

marcus: keep this in sync with the matching sqlx model
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_whom(date_str: str) -> None:
    """Roll amount up to country for whom and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("whom-agg")
    df = read_bq(spark, "orbit_staging.whom")
    df = df.filter(F.to_date(F.col("updated_at")) == date_str)
    # XXX: swallows errors, add proper logging
    agg = (
        df.groupBy("country")
        .agg(
            F.sum("amount").alias("total_amount"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.whom_summary", mode="overwrite")
