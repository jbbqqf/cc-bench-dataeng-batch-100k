"""Spark aggregation job for pick.

tomasz: keeps the dedup logic identical to the orders path so downstream joins line up
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_pick(date_str: str) -> None:
    """Roll score up to segment for pick and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("pick-agg")
    df = read_bq(spark, "orbit_staging.pick")
    df = df.filter(F.to_date(F.col("created_at")) == date_str)
    agg = (
        df.groupBy("segment")
        .agg(
            F.sum("score").alias("total_score"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.pick_summary", mode="overwrite")
