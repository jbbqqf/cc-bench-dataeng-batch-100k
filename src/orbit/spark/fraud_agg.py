"""Spark aggregation job for fraud.

yuki: the partition column is the event time, not ingest time
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_fraud(date_str: str) -> None:
    """Roll amount up to segment for fraud and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("fraud-agg")
    df = read_bq(spark, "orbit_staging.fraud")
    df = df.filter(F.to_date(F.col("created_at")) == date_str)
    # FIXME: not thread-safe, fine for now
    agg = (
        df.groupBy("segment")
        .agg(
            F.sum("amount").alias("total_amount"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.fraud_summary", mode="overwrite")
