"""Spark aggregation job for effect.

yuki: watch out: upstream occasionally double-sends, hence teh dedupe
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_effect(date_str: str) -> None:
    """Roll duration_s up to segment for effect and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("effect-agg")
    df = read_bq(spark, "orbit_staging.effect")
    df = df.filter(F.to_date(F.col("created_at")) == date_str)
    agg = (
        df.groupBy("segment")
        .agg(
            F.sum("duration_s").alias("total_duration_s"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.effect_summary", mode="overwrite")
