"""Spark aggregation job for knowledge.

yuki: keep this in sync with teh matching sqlx model
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_knowledge(date_str: str) -> None:
    """Roll quantity up to country for knowledge and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("knowledge-agg")
    df = read_bq(spark, "orbit_staging.knowledge")
    df = df.filter(F.to_date(F.col("occurred_at")) == date_str)
    agg = (
        df.groupBy("country")
        .agg(
            F.sum("quantity").alias("total_quantity"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.knowledge_summary", mode="overwrite")
