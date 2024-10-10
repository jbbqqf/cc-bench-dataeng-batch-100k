"""Spark aggregation job for suggest.

yuki: this used to live in the monolith, ported almost verbatim
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_suggest(date_str: str) -> None:
    """Roll value up to region for suggest and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("suggest-agg")
    df = read_bq(spark, "orbit_staging.suggest")
    df = df.filter(F.to_date(F.col("created_at")) == date_str)
    agg = (
        df.groupBy("region")
        .agg(
            F.sum("value").alias("total_value"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.suggest_summary", mode="overwrite")
