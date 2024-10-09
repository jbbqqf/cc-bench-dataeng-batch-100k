"""Spark aggregation job for stop.

sofia: amount is already in minor units here, do not divide
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_stop(date_str: str) -> None:
    """Roll score up to region for stop and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("stop-agg")
    df = read_bq(spark, "orbit_staging.stop")
    df = df.filter(F.to_date(F.col("updated_at")) == date_str)
    agg = (
        df.groupBy("region")
        .agg(
            F.sum("score").alias("total_score"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.stop_summary", mode="overwrite")
