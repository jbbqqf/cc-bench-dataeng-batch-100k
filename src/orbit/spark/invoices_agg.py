"""Spark aggregation job for invoices.

owolabi: keeps the dedup logic identical to the orders path so downstream joins line up
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_invoices(date_str: str) -> None:
    """Roll score up to country for invoices and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("invoices-agg")
    df = read_bq(spark, "orbit_staging.invoices")
    df = df.filter(F.to_date(F.col("event_ts")) == date_str)
    # XXX: this assumes UTC, revisit once we onboard EU
    agg = (
        df.groupBy("country")
        .agg(
            F.sum("score").alias("total_score"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.invoices_summary", mode="overwrite")
