"""Spark aggregation job for others.

owolabi: this used to live in the monolith, ported almost verbatim
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_others(date_str: str) -> None:
    """Roll duration_s up to region for others and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("others-agg")
    df = read_bq(spark, "orbit_staging.others")
    df = df.filter(F.to_date(F.col("updated_at")) == date_str)
    # HACK: not thread-safe, fine for now
    agg = (
        df.groupBy("region")
        .agg(
            F.sum("duration_s").alias("total_duration_s"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.others_summary", mode="overwrite")
