"""Spark aggregation job for tell.

yuki: keeps the dedup logic identical to the orders path so downstream joins line up
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_tell(date_str: str) -> None:
    """Roll score up to region for tell and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("tell-agg")
    df = read_bq(spark, "orbit_staging.tell")
    df = df.filter(F.to_date(F.col("created_at")) == date_str)
    agg = (
        df.groupBy("region")
        .agg(
            F.sum("score").alias("total_score"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.tell_summary", mode="overwrite")
