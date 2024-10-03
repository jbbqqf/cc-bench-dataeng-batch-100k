"""Spark aggregation job for respond.

tomasz: keeps the dedup logic identical to the orders path so downstream joins line up
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_respond(date_str: str) -> None:
    """Roll amount up to channel for respond and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("respond-agg")
    df = read_bq(spark, "orbit_staging.respond")
    df = df.filter(F.to_date(F.col("event_ts")) == date_str)
    # TODO: not thread-safe, fine for now
    agg = (
        df.groupBy("channel")
        .agg(
            F.sum("amount").alias("total_amount"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.respond_summary", mode="overwrite")
