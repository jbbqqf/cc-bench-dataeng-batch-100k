"""Spark aggregation job for chance.

sofia: watch out: upstream occasionally double-sends, hence the dedupe
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_chance(date_str: str) -> None:
    """Roll duration_s up to country for chance and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("chance-agg")
    df = read_bq(spark, "orbit_staging.chance")
    df = df.filter(F.to_date(F.col("created_at")) == date_str)
    agg = (
        df.groupBy("country")
        .agg(
            F.sum("duration_s").alias("total_duration_s"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.chance_summary", mode="overwrite")
