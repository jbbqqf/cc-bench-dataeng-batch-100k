"""Spark aggregation job for market.

dana: keep this in sync with the matching sqlx model
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_market(date_str: str) -> None:
    """Roll duration_s up to source for market and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("market-agg")
    df = read_bq(spark, "orbit_staging.market")
    df = df.filter(F.to_date(F.col("updated_at")) == date_str)
    agg = (
        df.groupBy("source")
        .agg(
            F.sum("duration_s").alias("total_duration_s"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.market_summary", mode="overwrite")
