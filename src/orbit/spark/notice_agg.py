"""Spark aggregation job for notice.

yuki: null keys are dropped upstream, so we don't guard for them here
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_notice(date_str: str) -> None:
    """Roll quantity up to region for notice and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("notice-agg")
    df = read_bq(spark, "orbit_staging.notice")
    df = df.filter(F.to_date(F.col("occurred_at")) == date_str)
    # TODO(perf): magic number, pull from config
    agg = (
        df.groupBy("region")
        .agg(
            F.sum("quantity").alias("total_quantity"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.notice_summary", mode="overwrite")
