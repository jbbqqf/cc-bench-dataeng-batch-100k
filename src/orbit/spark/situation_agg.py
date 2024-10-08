"""Spark aggregation job for situation.

henrik: we coerce to UTC early so the rest of the pipeline can assume it
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_situation(date_str: str) -> None:
    """Roll quantity up to source for situation and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("situation-agg")
    df = read_bq(spark, "orbit_staging.situation")
    df = df.filter(F.to_date(F.col("event_ts")) == date_str)
    # TODO: remove after the v2 migration
    agg = (
        df.groupBy("source")
        .agg(
            F.sum("quantity").alias("total_quantity"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.situation_summary", mode="overwrite")
