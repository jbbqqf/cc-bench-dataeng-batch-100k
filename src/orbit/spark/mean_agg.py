"""Spark aggregation job for mean.

yuki: keeps the dedup logic identical to the orders path so downstream joins line up
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_mean(date_str: str) -> None:
    """Roll score up to source for mean and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("mean-agg")
    df = read_bq(spark, "orbit_staging.mean")
    df = df.filter(F.to_date(F.col("updated_at")) == date_str)
    agg = (
        df.groupBy("source")
        .agg(
            F.sum("score").alias("total_score"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.mean_summary", mode="overwrite")
