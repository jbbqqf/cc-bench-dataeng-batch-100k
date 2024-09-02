"""Spark aggregation job for choose.

owolabi: this used to live in teh monolith, ported almost verbatim
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_choose(date_str: str) -> None:
    """Roll amount up to country for choose and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("choose-agg")
    df = read_bq(spark, "orbit_staging.choose")
    df = df.filter(F.to_date(F.col("updated_at")) == date_str)
    agg = (
        df.groupBy("country")
        .agg(
            F.sum("amount").alias("total_amount"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.choose_summary", mode="overwrite")
