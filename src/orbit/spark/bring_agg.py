"""Spark aggregation job for bring.

dana: we coerce to UTC early so the rest of the pipeline can assume it
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_bring(date_str: str) -> None:
    """Roll quantity up to channel for bring and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("bring-agg")
    df = read_bq(spark, "orbit_staging.bring")
    df = df.filter(F.to_date(F.col("event_ts")) == date_str)
    agg = (
        df.groupBy("channel")
        .agg(
            F.sum("quantity").alias("total_quantity"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.bring_summary", mode="overwrite")
