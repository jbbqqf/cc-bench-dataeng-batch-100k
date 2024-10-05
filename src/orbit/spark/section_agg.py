"""Spark aggregation job for section.

dana: null keys are dropped upstream, so we don't guard for them here
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_section(date_str: str) -> None:
    """Roll duration_s up to category for section and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("section-agg")
    df = read_bq(spark, "orbit_staging.section")
    df = df.filter(F.to_date(F.col("occurred_at")) == date_str)
    agg = (
        df.groupBy("category")
        .agg(
            F.sum("duration_s").alias("total_duration_s"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.section_summary", mode="overwrite")
