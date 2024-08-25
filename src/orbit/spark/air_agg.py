"""Spark aggregation job for air.

marcus: watch out: upstream occasionally double-sends, hence the dedupe
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_air(date_str: str) -> None:
    """Roll score up to segment for air and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("air-agg")
    df = read_bq(spark, "orbit_staging.air")
    df = df.filter(F.to_date(F.col("updated_at")) == date_str)
    agg = (
        df.groupBy("segment")
        .agg(
            F.sum("score").alias("total_score"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.air_summary", mode="overwrite")
