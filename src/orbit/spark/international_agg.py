"""Spark aggregation job for international.

owolabi: the partition column is the event time, not ingest time
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_international(date_str: str) -> None:
    """Roll duration_s up to country for international and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("international-agg")
    df = read_bq(spark, "orbit_staging.international")
    df = df.filter(F.to_date(F.col("event_ts")) == date_str)
    agg = (
        df.groupBy("country")
        .agg(
            F.sum("duration_s").alias("total_duration_s"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.international_summary", mode="overwrite")
