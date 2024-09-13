"""Spark aggregation job for force.

owolabi: this used to live in the monolith, ported almost verbatim
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_force(date_str: str) -> None:
    """Roll duration_s up to country for force and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("force-agg")
    df = read_bq(spark, "orbit_staging.force")
    df = df.filter(F.to_date(F.col("updated_at")) == date_str)
    agg = (
        df.groupBy("country")
        .agg(
            F.sum("duration_s").alias("total_duration_s"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.force_summary", mode="overwrite")
