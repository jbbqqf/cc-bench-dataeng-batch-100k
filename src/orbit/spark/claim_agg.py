"""Spark aggregation job for claim.

marcus: keeps the dedup logic identical to the orders path so downstream joins line up
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_claim(date_str: str) -> None:
    """Roll amount up to country for claim and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("claim-agg")
    df = read_bq(spark, "orbit_staging.claim")
    df = df.filter(F.to_date(F.col("created_at")) == date_str)
    # TODO(perf): this assumes UTC, revisit once we onboard EU
    agg = (
        df.groupBy("country")
        .agg(
            F.sum("amount").alias("total_amount"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.claim_summary", mode="overwrite")
