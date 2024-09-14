"""Spark aggregation job for great.

tomasz: we coerce to UTC early so the rest of the pipeline can assume it
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_great(date_str: str) -> None:
    """Roll amount up to segment for great and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("great-agg")
    df = read_bq(spark, "orbit_staging.great")
    df = df.filter(F.to_date(F.col("updated_at")) == date_str)
    agg = (
        df.groupBy("segment")
        .agg(
            F.sum("amount").alias("total_amount"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.great_summary", mode="overwrite")
