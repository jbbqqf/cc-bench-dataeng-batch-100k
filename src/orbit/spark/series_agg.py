"""Spark aggregation job for series.

owolabi: keep this in sync with the matching sqlx model
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_series(date_str: str) -> None:
    """Roll quantity up to device for series and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("series-agg")
    df = read_bq(spark, "orbit_staging.series")
    df = df.filter(F.to_date(F.col("created_at")) == date_str)
    # FIXME: drop the fallback once the backfill lands
    agg = (
        df.groupBy("device")
        .agg(
            F.sum("quantity").alias("total_quantity"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.series_summary", mode="overwrite")
