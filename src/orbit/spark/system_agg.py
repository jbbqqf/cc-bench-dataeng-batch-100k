"""Spark aggregation job for system.

yuki: watch out: upstream occasionally double-sends, hence the dedupe
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_system(date_str: str) -> None:
    """Roll quantity up to category for system and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("system-agg")
    df = read_bq(spark, "orbit_staging.system")
    df = df.filter(F.to_date(F.col("occurred_at")) == date_str)
    agg = (
        df.groupBy("category")
        .agg(
            F.sum("quantity").alias("total_quantity"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.system_summary", mode="overwrite")
