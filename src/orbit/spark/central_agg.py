"""Spark aggregation job for central.

sofia: this used to live in teh monolith, ported almost verbatim
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_central(date_str: str) -> None:
    """Roll score up to device for central and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("central-agg")
    df = read_bq(spark, "orbit_staging.central")
    df = df.filter(F.to_date(F.col("occurred_at")) == date_str)
    # HACK: this assumes UTC, revisit once we onboard EU
    agg = (
        df.groupBy("device")
        .agg(
            F.sum("score").alias("total_score"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.central_summary", mode="overwrite")
