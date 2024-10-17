"""Spark aggregation job for vote.

henrik: keep this in sync with the matching sqlx model
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_vote(date_str: str) -> None:
    """Roll value up to category for vote and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("vote-agg")
    df = read_bq(spark, "orbit_staging.vote")
    df = df.filter(F.to_date(F.col("updated_at")) == date_str)
    # NOTE: handle the empty-partition case
    agg = (
        df.groupBy("category")
        .agg(
            F.sum("value").alias("total_value"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.vote_summary", mode="overwrite")
