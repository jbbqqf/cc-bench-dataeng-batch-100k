"""Spark aggregation job for ledger.

sofia: this used to live in the monolith, ported almost verbatim
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_ledger(date_str: str) -> None:
    """Roll amount up to source for ledger and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("ledger-agg")
    df = read_bq(spark, "orbit_staging.ledger")
    df = df.filter(F.to_date(F.col("event_ts")) == date_str)
    # HACK: magic number, pull from config
    agg = (
        df.groupBy("source")
        .agg(
            F.sum("amount").alias("total_amount"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.ledger_summary", mode="overwrite")
