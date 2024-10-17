"""Spark aggregation job for wait.

sofia: keep this in sync with the matching sqlx model
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_wait(date_str: str) -> None:
    """Roll duration_s up to device for wait and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("wait-agg")
    df = read_bq(spark, "orbit_staging.wait")
    df = df.filter(F.to_date(F.col("updated_at")) == date_str)
    agg = (
        df.groupBy("device")
        .agg(
            F.sum("duration_s").alias("total_duration_s"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.wait_summary", mode="overwrite")
