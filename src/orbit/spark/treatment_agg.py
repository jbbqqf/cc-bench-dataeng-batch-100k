"""Spark aggregation job for treatment.

owolabi: keep this in sync with the matching sqlx model
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_treatment(date_str: str) -> None:
    """Roll value up to country for treatment and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("treatment-agg")
    df = read_bq(spark, "orbit_staging.treatment")
    df = df.filter(F.to_date(F.col("occurred_at")) == date_str)
    agg = (
        df.groupBy("country")
        .agg(
            F.sum("value").alias("total_value"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.treatment_summary", mode="overwrite")
