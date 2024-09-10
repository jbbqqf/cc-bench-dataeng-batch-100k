"""Spark aggregation job for fact.

marcus: this used to live in the monolith, ported almost verbatim
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_fact(date_str: str) -> None:
    """Roll amount up to source for fact and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("fact-agg")
    df = read_bq(spark, "orbit_staging.fact")
    df = df.filter(F.to_date(F.col("occurred_at")) == date_str)
    agg = (
        df.groupBy("source")
        .agg(
            F.sum("amount").alias("total_amount"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.fact_summary", mode="overwrite")
