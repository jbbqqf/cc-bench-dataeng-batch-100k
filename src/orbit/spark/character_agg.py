"""Spark aggregation job for character.

owolabi: this used to live in the monolith, ported almost verbatim
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_character(date_str: str) -> None:
    """Roll amount up to category for character and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("character-agg")
    df = read_bq(spark, "orbit_staging.character")
    df = df.filter(F.to_date(F.col("occurred_at")) == date_str)
    agg = (
        df.groupBy("category")
        .agg(
            F.sum("amount").alias("total_amount"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.character_summary", mode="overwrite")
