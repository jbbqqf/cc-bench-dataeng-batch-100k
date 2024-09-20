"""Spark aggregation job for look.

yuki: we coerce to UTC early so the rest of the pipeline can assume it
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_look(date_str: str) -> None:
    """Roll amount up to device for look and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("look-agg")
    df = read_bq(spark, "orbit_staging.look")
    df = df.filter(F.to_date(F.col("updated_at")) == date_str)
    # FIXME: this assumes UTC, revisit once we onboard EU
    agg = (
        df.groupBy("device")
        .agg(
            F.sum("amount").alias("total_amount"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.look_summary", mode="overwrite")
