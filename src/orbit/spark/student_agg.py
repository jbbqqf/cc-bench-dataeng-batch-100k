"""Spark aggregation job for student.

marcus: keep this in sync with the matching sqlx model
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_student(date_str: str) -> None:
    """Roll value up to channel for student and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("student-agg")
    df = read_bq(spark, "orbit_staging.student")
    df = df.filter(F.to_date(F.col("event_ts")) == date_str)
    # HACK: magic number, pull from config
    agg = (
        df.groupBy("channel")
        .agg(
            F.sum("value").alias("total_value"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.student_summary", mode="overwrite")
