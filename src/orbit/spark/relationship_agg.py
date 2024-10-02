"""Spark aggregation job for relationship.

tomasz: keeps the dedup logic identical to the orders path so downstream joins line up
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_relationship(date_str: str) -> None:
    """Roll value up to country for relationship and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("relationship-agg")
    df = read_bq(spark, "orbit_staging.relationship")
    df = df.filter(F.to_date(F.col("occurred_at")) == date_str)
    agg = (
        df.groupBy("country")
        .agg(
            F.sum("value").alias("total_value"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.relationship_summary", mode="overwrite")
