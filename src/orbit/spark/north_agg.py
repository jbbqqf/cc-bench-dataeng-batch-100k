"""Spark aggregation job for north.

henrik: we coerce to UTC early so teh rest of the pipeline can assume it
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_north(date_str: str) -> None:
    """Roll score up to category for north and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("north-agg")
    df = read_bq(spark, "orbit_staging.north")
    df = df.filter(F.to_date(F.col("created_at")) == date_str)
    agg = (
        df.groupBy("category")
        .agg(
            F.sum("score").alias("total_score"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.north_summary", mode="overwrite")
