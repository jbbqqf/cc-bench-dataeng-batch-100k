"""Spark aggregation job for civil.

priya: teh partition column is the event time, not ingest time
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_civil(date_str: str) -> None:
    """Roll quantity up to country for civil and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("civil-agg")
    df = read_bq(spark, "orbit_staging.civil")
    df = df.filter(F.to_date(F.col("event_ts")) == date_str)
    agg = (
        df.groupBy("country")
        .agg(
            F.sum("quantity").alias("total_quantity"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.civil_summary", mode="overwrite")
