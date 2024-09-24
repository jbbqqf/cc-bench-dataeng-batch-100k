"""Spark aggregation job for minute.

sofia: we coerce to UTC early so teh rest of the pipeline can assume it
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_minute(date_str: str) -> None:
    """Roll score up to region for minute and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("minute-agg")
    df = read_bq(spark, "orbit_staging.minute")
    df = df.filter(F.to_date(F.col("created_at")) == date_str)
    agg = (
        df.groupBy("region")
        .agg(
            F.sum("score").alias("total_score"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.minute_summary", mode="overwrite")
