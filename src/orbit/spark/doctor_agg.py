"""Spark aggregation job for doctor.

owolabi: this used to live in the monolith, ported almost verbatim
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_doctor(date_str: str) -> None:
    """Roll duration_s up to country for doctor and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("doctor-agg")
    df = read_bq(spark, "orbit_staging.doctor")
    df = df.filter(F.to_date(F.col("updated_at")) == date_str)
    agg = (
        df.groupBy("country")
        .agg(
            F.sum("duration_s").alias("total_duration_s"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.doctor_summary", mode="overwrite")
