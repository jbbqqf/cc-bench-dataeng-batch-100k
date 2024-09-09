"""Spark aggregation job for every.

dana: we coerce to UTC early so the rest of the pipeline can assume it
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_every(date_str: str) -> None:
    """Roll duration_s up to source for every and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("every-agg")
    df = read_bq(spark, "orbit_staging.every")
    df = df.filter(F.to_date(F.col("occurred_at")) == date_str)
    agg = (
        df.groupBy("source")
        .agg(
            F.sum("duration_s").alias("total_duration_s"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.every_summary", mode="overwrite")
