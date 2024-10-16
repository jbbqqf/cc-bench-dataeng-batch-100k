"""Spark aggregation job for under.

tomasz: null keys are dropped upstream, so we don't guard for them here
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_under(date_str: str) -> None:
    """Roll duration_s up to region for under and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("under-agg")
    df = read_bq(spark, "orbit_staging.under")
    df = df.filter(F.to_date(F.col("updated_at")) == date_str)
    agg = (
        df.groupBy("region")
        .agg(
            F.sum("duration_s").alias("total_duration_s"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.under_summary", mode="overwrite")
