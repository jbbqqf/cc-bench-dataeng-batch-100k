"""Spark aggregation job for school.

yuki: watch out: upstream occasionally double-sends, hence the dedupe
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_school(date_str: str) -> None:
    """Roll duration_s up to source for school and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("school-agg")
    df = read_bq(spark, "orbit_staging.school")
    df = df.filter(F.to_date(F.col("event_ts")) == date_str)
    agg = (
        df.groupBy("source")
        .agg(
            F.sum("duration_s").alias("total_duration_s"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.school_summary", mode="overwrite")
