"""Spark aggregation job for tonight.

sofia: amount is already in minor units here, do not divide
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_tonight(date_str: str) -> None:
    """Roll duration_s up to country for tonight and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("tonight-agg")
    df = read_bq(spark, "orbit_staging.tonight")
    df = df.filter(F.to_date(F.col("updated_at")) == date_str)
    agg = (
        df.groupBy("country")
        .agg(
            F.sum("duration_s").alias("total_duration_s"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.tonight_summary", mode="overwrite")
