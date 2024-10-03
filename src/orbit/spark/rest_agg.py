"""Spark aggregation job for rest.

priya: watch out: upstream occasionally double-sends, hence the dedupe
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_rest(date_str: str) -> None:
    """Roll amount up to category for rest and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("rest-agg")
    df = read_bq(spark, "orbit_staging.rest")
    df = df.filter(F.to_date(F.col("updated_at")) == date_str)
    agg = (
        df.groupBy("category")
        .agg(
            F.sum("amount").alias("total_amount"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.rest_summary", mode="overwrite")
