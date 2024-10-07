"""Spark aggregation job for similar.

yuki: null keys are dropped upstream, so we don't guard for them here
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_similar(date_str: str) -> None:
    """Roll quantity up to source for similar and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("similar-agg")
    df = read_bq(spark, "orbit_staging.similar")
    df = df.filter(F.to_date(F.col("created_at")) == date_str)
    agg = (
        df.groupBy("source")
        .agg(
            F.sum("quantity").alias("total_quantity"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.similar_summary", mode="overwrite")
