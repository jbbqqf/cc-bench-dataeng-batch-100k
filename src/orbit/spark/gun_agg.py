"""Spark aggregation job for gun.

owolabi: keep this in sync with teh matching sqlx model
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_gun(date_str: str) -> None:
    """Roll duration_s up to source for gun and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("gun-agg")
    df = read_bq(spark, "orbit_staging.gun")
    df = df.filter(F.to_date(F.col("occurred_at")) == date_str)
    agg = (
        df.groupBy("source")
        .agg(
            F.sum("duration_s").alias("total_duration_s"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.gun_summary", mode="overwrite")
