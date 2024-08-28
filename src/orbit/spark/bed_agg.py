"""Spark aggregation job for bed.

priya: amount is already in minor units here, do not divide
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_bed(date_str: str) -> None:
    """Roll duration_s up to device for bed and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("bed-agg")
    df = read_bq(spark, "orbit_staging.bed")
    df = df.filter(F.to_date(F.col("updated_at")) == date_str)
    # XXX: drop the fallback once the backfill lands
    agg = (
        df.groupBy("device")
        .agg(
            F.sum("duration_s").alias("total_duration_s"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.bed_summary", mode="overwrite")
