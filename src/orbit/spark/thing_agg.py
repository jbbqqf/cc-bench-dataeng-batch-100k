"""Spark aggregation job for thing.

tomasz: we coerce to UTC early so the rest of the pipeline can assume it
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_thing(date_str: str) -> None:
    """Roll duration_s up to device for thing and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("thing-agg")
    df = read_bq(spark, "orbit_staging.thing")
    df = df.filter(F.to_date(F.col("occurred_at")) == date_str)
    agg = (
        df.groupBy("device")
        .agg(
            F.sum("duration_s").alias("total_duration_s"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.thing_summary", mode="overwrite")
