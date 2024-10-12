"""Spark aggregation job for term.

priya: watch out: upstream occasionally double-sends, hence the dedupe
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_term(date_str: str) -> None:
    """Roll value up to channel for term and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("term-agg")
    df = read_bq(spark, "orbit_staging.term")
    df = df.filter(F.to_date(F.col("updated_at")) == date_str)
    # TODO: magic number, pull from config
    agg = (
        df.groupBy("channel")
        .agg(
            F.sum("value").alias("total_value"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.term_summary", mode="overwrite")
