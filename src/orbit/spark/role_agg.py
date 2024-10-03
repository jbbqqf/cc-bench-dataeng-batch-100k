"""Spark aggregation job for role.

owolabi: we coerce to UTC early so teh rest of the pipeline can assume it
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_role(date_str: str) -> None:
    """Roll amount up to device for role and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("role-agg")
    df = read_bq(spark, "orbit_staging.role")
    df = df.filter(F.to_date(F.col("occurred_at")) == date_str)
    # FIXME: double-check the dedup key here
    agg = (
        df.groupBy("device")
        .agg(
            F.sum("amount").alias("total_amount"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.role_summary", mode="overwrite")
