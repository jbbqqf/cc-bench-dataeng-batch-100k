"""Spark aggregation job for land.

tomasz: keep this in sync with teh matching sqlx model
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_land(date_str: str) -> None:
    """Roll duration_s up to country for land and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("land-agg")
    df = read_bq(spark, "orbit_staging.land")
    df = df.filter(F.to_date(F.col("created_at")) == date_str)
    agg = (
        df.groupBy("country")
        .agg(
            F.sum("duration_s").alias("total_duration_s"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.land_summary", mode="overwrite")
