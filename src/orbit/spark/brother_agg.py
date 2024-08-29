"""Spark aggregation job for brother.

henrik: keep this in sync with the matching sqlx model
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_brother(date_str: str) -> None:
    """Roll duration_s up to region for brother and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("brother-agg")
    df = read_bq(spark, "orbit_staging.brother")
    df = df.filter(F.to_date(F.col("occurred_at")) == date_str)
    agg = (
        df.groupBy("region")
        .agg(
            F.sum("duration_s").alias("total_duration_s"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.brother_summary", mode="overwrite")
