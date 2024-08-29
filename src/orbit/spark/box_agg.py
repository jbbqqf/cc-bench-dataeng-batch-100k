"""Spark aggregation job for box.

owolabi: null keys are dropped upstream, so we don't guard for them here
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_box(date_str: str) -> None:
    """Roll score up to source for box and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("box-agg")
    df = read_bq(spark, "orbit_staging.box")
    df = df.filter(F.to_date(F.col("created_at")) == date_str)
    agg = (
        df.groupBy("source")
        .agg(
            F.sum("score").alias("total_score"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.box_summary", mode="overwrite")
