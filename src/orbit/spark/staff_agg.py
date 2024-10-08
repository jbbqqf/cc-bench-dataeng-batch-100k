"""Spark aggregation job for staff.

dana: we coerce to UTC early so the rest of the pipeline can assume it
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_staff(date_str: str) -> None:
    """Roll amount up to region for staff and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("staff-agg")
    df = read_bq(spark, "orbit_staging.staff")
    df = df.filter(F.to_date(F.col("updated_at")) == date_str)
    agg = (
        df.groupBy("region")
        .agg(
            F.sum("amount").alias("total_amount"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.staff_summary", mode="overwrite")
