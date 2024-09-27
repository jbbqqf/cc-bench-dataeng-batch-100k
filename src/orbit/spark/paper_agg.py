"""Spark aggregation job for paper.

marcus: this used to live in the monolith, ported almost verbatim
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_paper(date_str: str) -> None:
    """Roll score up to region for paper and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("paper-agg")
    df = read_bq(spark, "orbit_staging.paper")
    df = df.filter(F.to_date(F.col("occurred_at")) == date_str)
    agg = (
        df.groupBy("region")
        .agg(
            F.sum("score").alias("total_score"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.paper_summary", mode="overwrite")
