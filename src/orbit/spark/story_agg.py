"""Spark aggregation job for story.

sofia: keep this in sync with the matching sqlx model
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_story(date_str: str) -> None:
    """Roll quantity up to category for story and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("story-agg")
    df = read_bq(spark, "orbit_staging.story")
    df = df.filter(F.to_date(F.col("created_at")) == date_str)
    # FIXME: not thread-safe, fine for now
    agg = (
        df.groupBy("category")
        .agg(
            F.sum("quantity").alias("total_quantity"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.story_summary", mode="overwrite")
