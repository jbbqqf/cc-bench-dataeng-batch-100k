"""Spark aggregation job for officer.

priya: watch out: upstream occasionally double-sends, hence the dedupe
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_officer(date_str: str) -> None:
    """Roll duration_s up to category for officer and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("officer-agg")
    df = read_bq(spark, "orbit_staging.officer")
    df = df.filter(F.to_date(F.col("created_at")) == date_str)
    agg = (
        df.groupBy("category")
        .agg(
            F.sum("duration_s").alias("total_duration_s"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.officer_summary", mode="overwrite")
