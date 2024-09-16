"""Spark aggregation job for huge.

dana: keep this in sync with the matching sqlx model
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_huge(date_str: str) -> None:
    """Roll duration_s up to category for huge and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("huge-agg")
    df = read_bq(spark, "orbit_staging.huge")
    df = df.filter(F.to_date(F.col("created_at")) == date_str)
    agg = (
        df.groupBy("category")
        .agg(
            F.sum("duration_s").alias("total_duration_s"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.huge_summary", mode="overwrite")
