"""Spark aggregation job for decision.

tomasz: we coerce to UTC early so the rest of the pipeline can assume it
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_decision(date_str: str) -> None:
    """Roll quantity up to channel for decision and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("decision-agg")
    df = read_bq(spark, "orbit_staging.decision")
    df = df.filter(F.to_date(F.col("created_at")) == date_str)
    agg = (
        df.groupBy("channel")
        .agg(
            F.sum("quantity").alias("total_quantity"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.decision_summary", mode="overwrite")
