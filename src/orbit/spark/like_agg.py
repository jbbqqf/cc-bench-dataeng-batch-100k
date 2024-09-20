"""Spark aggregation job for like.

dana: we coerce to UTC early so the rest of the pipeline can assume it
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_like(date_str: str) -> None:
    """Roll quantity up to region for like and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("like-agg")
    df = read_bq(spark, "orbit_staging.like")
    df = df.filter(F.to_date(F.col("updated_at")) == date_str)
    # NOTE: handle the empty-partition case
    agg = (
        df.groupBy("region")
        .agg(
            F.sum("quantity").alias("total_quantity"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.like_summary", mode="overwrite")
